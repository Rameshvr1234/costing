#!/usr/bin/env python3
"""
Print Costing API Server
REST API for print cost calculations
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from print_costing_agent import (
    PrintCostingAgent, PricingConfig, JobSpecification,
    Material, PrintType, FinishingType
)
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for web integration

# Initialize agent
config = PricingConfig()
agent = PrintCostingAgent(config)

# Load materials at startup
try:
    agent.load_materials_from_csv('GS_Final_Printing_Costing_System.csv')
    print(f"✓ Loaded {len(agent.materials)} materials")
except Exception as e:
    print(f"⚠ Warning: Could not load materials: {e}")


@app.route('/api/materials', methods=['GET'])
def get_materials():
    """Get list of available materials"""
    materials_list = []
    for name, mat in agent.materials.items():
        materials_list.append({
            'name': name,
            'category': mat.category,
            'width': mat.width,
            'height': mat.height,
            'gsm': mat.gsm,
            'area_sq_inches': mat.area_sq_inches
        })

    return jsonify({
        'success': True,
        'materials': materials_list
    })


@app.route('/api/pricing-config', methods=['GET'])
def get_pricing_config():
    """Get current pricing configuration"""
    return jsonify({
        'success': True,
        'config': {
            'board_rate_per_kg': config.board_rate_per_kg,
            'lamination_rate_per_100_sqin': config.lamination_rate_per_100_sqin,
            'printing_first_1000': config.printing_first_1000,
            'printing_extra_1000': config.printing_extra_1000,
            'die_making_per_die': config.die_making_per_die,
            'die_cutting_per_1000': config.die_cutting_per_1000,
            'gst_percent': config.gst_percent,
            'min_printing_charge': config.min_printing_charge,
            'setup_charge': config.setup_charge
        }
    })


@app.route('/api/calculate', methods=['POST'])
def calculate_cost():
    """
    Calculate print job cost

    Request JSON:
    {
        "job_name": "My Print Job",
        "print_type": "packaging",
        "finished_width": 8.0,
        "finished_height": 10.0,
        "quantity": 5000,
        "material_name": "170 GSM Art / Maplitho - 25x36",
        "colors_front": 4,
        "colors_back": 4,
        "die_required": true,
        "lamination_sides": 1,
        "finishing": ["lamination"],
        "wastage_percent": 8.0,
        "setup_sheets": 100
    }
    """
    try:
        data = request.json

        # Validate required fields
        required_fields = ['job_name', 'finished_width', 'finished_height', 'quantity']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400

        # Get material
        material_name = data.get('material_name')
        if material_name and material_name in agent.materials:
            material = agent.materials[material_name]
        else:
            # Use first material as default
            material = list(agent.materials.values())[0]

        # Parse print type
        print_type_str = data.get('print_type', 'packaging')
        try:
            print_type = PrintType(print_type_str)
        except ValueError:
            print_type = PrintType.PACKAGING

        # Parse finishing
        finishing_list = []
        for finish_str in data.get('finishing', []):
            try:
                finishing_list.append(FinishingType(finish_str))
            except ValueError:
                pass

        # Create job specification
        job = JobSpecification(
            job_name=data['job_name'],
            print_type=print_type,
            finished_width=float(data['finished_width']),
            finished_height=float(data['finished_height']),
            quantity=int(data['quantity']),
            material=material,
            colors_front=int(data.get('colors_front', 4)),
            colors_back=int(data.get('colors_back', 0)),
            die_required=bool(data.get('die_required', False)),
            lamination_sides=int(data.get('lamination_sides', 0)),
            finishing=finishing_list,
            wastage_percent=float(data.get('wastage_percent', 8.0)),
            setup_sheets=int(data.get('setup_sheets', 100))
        )

        # Calculate cost
        breakdown = agent.calculate_total_cost(job)

        # Convert breakdown to JSON-serializable format
        result = {
            'job_name': breakdown['job_name'],
            'quantity': breakdown['quantity'],
            'material': breakdown['material'],
            'sheets': breakdown['sheets'],
            'material_cost': breakdown['material_cost'],
            'printing_cost': breakdown['printing_cost'],
            'lamination_cost': breakdown['lamination_cost'],
            'die_cost': breakdown['die_cost'],
            'finishing_extras': breakdown['finishing_extras'],
            'setup_charge': breakdown['setup_charge'],
            'subtotal': breakdown['subtotal'],
            'gst': breakdown['gst'],
            'grand_total': breakdown['grand_total'],
            'cost_per_unit': breakdown['cost_per_unit']
        }

        return jsonify({
            'success': True,
            'result': result
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/quick-quote', methods=['POST'])
def quick_quote():
    """
    Quick quote endpoint with minimal parameters

    Request JSON:
    {
        "width": 8.0,
        "height": 10.0,
        "quantity": 5000,
        "double_sided": true,
        "lamination": 1,
        "die_cutting": true
    }
    """
    try:
        data = request.json

        # Get first material as default
        material = list(agent.materials.values())[0]

        job = JobSpecification(
            job_name=data.get('job_name', 'Quick Quote'),
            print_type=PrintType.PACKAGING,
            finished_width=float(data['width']),
            finished_height=float(data['height']),
            quantity=int(data['quantity']),
            material=material,
            colors_front=4,
            colors_back=4 if data.get('double_sided', False) else 0,
            die_required=bool(data.get('die_cutting', False)),
            lamination_sides=int(data.get('lamination', 0)),
            finishing=[FinishingType.LAMINATION] if data.get('lamination', 0) > 0 else []
        )

        breakdown = agent.calculate_total_cost(job)

        return jsonify({
            'success': True,
            'grand_total': breakdown['grand_total'],
            'cost_per_unit': breakdown['cost_per_unit'],
            'quantity': breakdown['quantity'],
            'material': breakdown['material']
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/ups-calculator', methods=['POST'])
def ups_calculator():
    """
    Calculate Units Per Sheet

    Request JSON:
    {
        "sheet_width": 25,
        "sheet_height": 36,
        "item_width": 8,
        "item_height": 10
    }
    """
    try:
        data = request.json

        ups, layout = agent.calculate_ups(
            float(data['sheet_width']),
            float(data['sheet_height']),
            float(data['item_width']),
            float(data['item_height'])
        )

        return jsonify({
            'success': True,
            'ups': ups,
            'layout': layout
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'materials_loaded': len(agent.materials)
    })


@app.route('/', methods=['GET'])
def index():
    """API documentation"""
    return jsonify({
        'name': 'Print Costing API',
        'version': '1.0',
        'endpoints': {
            'GET /api/materials': 'Get list of available materials',
            'GET /api/pricing-config': 'Get pricing configuration',
            'POST /api/calculate': 'Calculate detailed print job cost',
            'POST /api/quick-quote': 'Get quick quote with minimal parameters',
            'POST /api/ups-calculator': 'Calculate units per sheet',
            'GET /health': 'Health check'
        }
    })


if __name__ == '__main__':
    print("="*80)
    print("Print Costing API Server")
    print("="*80)
    print("\nAPI Endpoints:")
    print("  GET  /api/materials       - List materials")
    print("  GET  /api/pricing-config  - Get pricing config")
    print("  POST /api/calculate       - Calculate full cost")
    print("  POST /api/quick-quote     - Quick quote")
    print("  POST /api/ups-calculator  - Calculate UPS")
    print("  GET  /health              - Health check")
    print("\nStarting server on http://localhost:5000")
    print("="*80 + "\n")

    app.run(host='0.0.0.0', port=5000, debug=True)
