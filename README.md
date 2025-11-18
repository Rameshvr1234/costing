# Print Costing Logic Agent

A comprehensive print estimation system that works like an expert print industry estimator. This system calculates accurate costs for various print jobs including packaging, business cards, books, stickers, and more.

## Features

### 🎯 Expert Print Costing Logic

- **Material Calculations**: Accurate weight and cost calculations based on GSM and sheet size
- **UPS Optimization**: Calculates Units Per Sheet with orientation optimization
- **Slab-based Pricing**: Industry-standard tiered pricing for print runs
- **Wastage Management**: Configurable wastage percentages and setup sheets
- **Multi-sided Printing**: Separate cost calculations for front and back printing
- **Finishing Options**: Lamination, die cutting, embossing, spot UV, foil stamping

### 📊 Cost Breakdown

Detailed breakdown includes:
- Material costs (board/paper weight × rate)
- Printing costs (slab-based per 1000 impressions)
- Die making and cutting costs
- Lamination costs (per 100 sq.in)
- Finishing extras
- Setup charges
- GST calculation
- Per-unit cost

### 🛠️ Multiple Interfaces

1. **Python Library**: Use as a module in your applications
2. **CLI Tool**: Interactive command-line calculator
3. **REST API**: Web service for integration
4. **Preset Examples**: Quick calculations for common jobs

## Installation

```bash
# Clone or download the repository
cd /home/user/costing

# Install dependencies
pip install -r requirements.txt
```

## Usage

### 1. Basic Demo (Sample Calculations)

```bash
python3 print_costing_agent.py
```

This runs sample calculations for:
- Luxury packaging box (5000 units)
- Premium business cards (1000 units)

### 2. Interactive Calculator

```bash
python3 custom_calculator.py --interactive
```

Step-by-step interactive mode where you input:
- Job specifications
- Material selection
- Quantity and dimensions
- Printing and finishing options

### 3. Preset Examples

```bash
python3 custom_calculator.py --examples
```

Choose from common print jobs:
1. Business Cards (1000 pcs)
2. A4 Flyers (5000 pcs)
3. Packaging Box 8x10 (3000 pcs)
4. Stickers 4x4 (10000 pcs)
5. Wedding Invitations 5x7 (500 pcs)

### 4. REST API Server

```bash
python3 api_server.py
```

Starts a Flask server on `http://localhost:5000`

#### API Endpoints

**GET /api/materials**
```bash
curl http://localhost:5000/api/materials
```

**POST /api/calculate** - Full cost calculation
```bash
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{
    "job_name": "My Print Job",
    "finished_width": 8.0,
    "finished_height": 10.0,
    "quantity": 5000,
    "colors_front": 4,
    "colors_back": 4,
    "die_required": true,
    "lamination_sides": 1
  }'
```

**POST /api/quick-quote** - Quick quote
```bash
curl -X POST http://localhost:5000/api/quick-quote \
  -H "Content-Type: application/json" \
  -d '{
    "width": 8.0,
    "height": 10.0,
    "quantity": 5000,
    "double_sided": true,
    "lamination": 1,
    "die_cutting": true
  }'
```

**POST /api/ups-calculator** - Calculate units per sheet
```bash
curl -X POST http://localhost:5000/api/ups-calculator \
  -H "Content-Type: application/json" \
  -d '{
    "sheet_width": 25,
    "sheet_height": 36,
    "item_width": 8,
    "item_height": 10
  }'
```

### 5. Python Library Usage

```python
from print_costing_agent import (
    PrintCostingAgent, PricingConfig, JobSpecification,
    Material, PrintType, FinishingType
)

# Initialize
config = PricingConfig()
agent = PrintCostingAgent(config)
agent.load_materials_from_csv('GS_Final_Printing_Costing_System.csv')

# Get a material
material = agent.materials['170 GSM Art / Maplitho - 25x36']

# Create job specification
job = JobSpecification(
    job_name="My Custom Job",
    print_type=PrintType.PACKAGING,
    finished_width=8.0,
    finished_height=10.0,
    quantity=5000,
    material=material,
    colors_front=4,
    colors_back=4,
    die_required=True,
    lamination_sides=1,
    finishing=[FinishingType.LAMINATION]
)

# Calculate cost
breakdown = agent.calculate_total_cost(job)

# Print quotation
agent.print_detailed_quotation(breakdown)

# Access specific values
print(f"Grand Total: ₹{breakdown['grand_total']:,.2f}")
print(f"Per Unit: ₹{breakdown['cost_per_unit']:.2f}")
```

## Pricing Configuration

Default pricing (from CSV):

| Parameter | Value | Description |
|-----------|-------|-------------|
| Board Rate | ₹78/kg | Price per kg of board/paper |
| Lamination | ₹0.70/100 sq.in | Lamination cost per 100 sq.in |
| Printing (First 1000) | ₹2500 | First 1000 impressions per form |
| Printing (Extra 1000) | ₹500 | Each additional 1000 impressions |
| Die Making | ₹2500 | Per die |
| Die Cutting | ₹500/1000 | Per 1000 copies |
| GST | 18% | Tax percentage |
| Setup Charge | ₹500 | Job setup fee |

### Customizing Pricing

```python
config = PricingConfig(
    board_rate_per_kg=80.0,
    lamination_rate_per_100_sqin=0.75,
    printing_first_1000=2800.0,
    printing_extra_1000=550.0,
    gst_percent=18.0
)
```

## Available Materials

Loaded from CSV:

1. **170 GSM Art / Maplitho** - 25×36 inches
2. **350 GSM Art Board** - Demy 23×36 inches
3. **300 GSM Art Board** - Demy 23×36 inches
4. **400 GSM Art Board** - Double Demy 28×40 inches
5. **300 GSM SBS Board** - Demy 23×36 inches
6. **350 GSM Duplex Grey Back** - 23×36 inches

## Print Types Supported

- Packaging
- Book Cover
- Book Inside Pages
- Posters
- Stickers
- Labels
- Business Cards
- Brochures

## Finishing Options

- **Lamination**: Single or double-sided
- **Die Cutting**: Custom shapes
- **Embossing**: Raised designs
- **Spot UV**: Selective UV coating
- **Foil Stamping**: Metallic foil application

## How It Works

### 1. Material Calculation
```
Sheet Weight = (Width × Height in sq.in / 1550) × GSM / 1000 kg
Total Material Cost = Total Sheets × Weight per Sheet × Rate per kg
```

### 2. UPS (Units Per Sheet) Calculation
```
The system calculates both orientations:
- Normal: (sheet_width / item_width) × (sheet_height / item_height)
- Rotated: (sheet_width / item_height) × (sheet_height / item_width)
Uses the orientation that yields more units
```

### 3. Sheet Calculation
```
Sheets for Quantity = CEILING(Quantity / UPS)
Wastage Sheets = Sheets × (Wastage % / 100)
Total Sheets = Sheets + Wastage + Setup Sheets
```

### 4. Printing Cost (Slab-based)
```
If sheets ≤ 1000:
    Cost = ₹2500 per form

If sheets > 1000:
    Cost = ₹2500 + CEILING((sheets - 1000) / 1000) × ₹500

Double-sided = 2 forms
```

### 5. Lamination Cost
```
Total Area = Quantity × Item Area × Sides
Cost = (Total Area / 100) × Rate per 100 sq.in
```

### 6. Die Cutting Cost
```
Die Making = ₹2500 (one-time)
Die Cutting = CEILING(Quantity / 1000) × ₹500
```

## Sample Output

```
================================================================================
PRINT JOB QUOTATION: Luxury Packaging Box
================================================================================

Quantity: 5,000 units
Material: 170 GSM Art / Maplitho - 25x36

----------------------------------SHEET LAYOUT----------------------------------
  Units per Sheet (UPS): 9 - 3 across × 3 down
  Sheet Efficiency: 80.0%
  Sheets Required: 556
  Wastage Sheets: 45
  Setup Sheets: 100
  Total Sheets: 701

---------------------------------MATERIAL COST----------------------------------
  Weight per Sheet: 0.0987 kg
  Total Weight: 69.20 kg
  Rate: ₹78.00/kg
  Total: ₹5,397.24

---------------------------------PRINTING COST----------------------------------
  Printing Forms: 2
  Total Sheets: 701
  Cost per Form: ₹2,500.00
  Total: ₹5,000.00

--------------------------------LAMINATION COST---------------------------------
  Sides: 1
  Total Area: 400,000 sq.in
  Rate: ₹0.70/100 sq.in
  Total: ₹2,800.00

--------------------------------DIE CUTTING COST--------------------------------
  Die Making: ₹2,500.00
  Die Cutting: ₹2,500.00
  Total: ₹5,000.00

----------------------------------COST SUMMARY----------------------------------
  Subtotal: ₹18,697.24
  GST (18.0%): ₹3,365.50
           GRAND TOTAL: ₹22,062.74
         Cost per Unit: ₹4.41
```

## Architecture

```
print_costing_agent.py      # Core logic engine
├── Material                 # Material specifications
├── JobSpecification         # Job parameters
├── PricingConfig            # Pricing rules
└── PrintCostingAgent        # Main calculation engine
    ├── calculate_ups()
    ├── calculate_sheets_required()
    ├── calculate_material_cost()
    ├── calculate_printing_cost()
    ├── calculate_lamination_cost()
    ├── calculate_die_cutting_cost()
    └── calculate_total_cost()

custom_calculator.py         # Interactive CLI
api_server.py               # REST API server
GS_Final_Printing_Costing_System.csv  # Configuration data
```

## Advanced Features

### Rush Job Pricing
```python
config = PricingConfig(rush_job_multiplier=1.5)
# All costs will be multiplied by 1.5
```

### Custom Wastage
```python
job = JobSpecification(
    # ... other params ...
    wastage_percent=10.0,  # 10% wastage
    setup_sheets=150       # 150 setup sheets
)
```

### Book Printing
```python
job = JobSpecification(
    print_type=PrintType.BOOK_INSIDE,
    signatures=8,  # 8 signatures
    pages=32       # 32 pages
)
```

## Files

- `print_costing_agent.py` - Main agent with all costing logic
- `custom_calculator.py` - Interactive calculator and examples
- `api_server.py` - REST API server
- `GS_Final_Printing_Costing_System.csv` - Pricing and materials data
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Extending the System

### Adding New Materials

Edit `GS_Final_Printing_Costing_System.csv`:
```csv
Material Name,Category,Width (inch),Height (inch),GSM
My New Board,Custom,24,36,250
```

### Adding New Finishing Types

In `print_costing_agent.py`:
```python
class FinishingType(Enum):
    LAMINATION = "lamination"
    # Add your new type
    MY_FINISH = "my_finish"

# Then add calculation in calculate_finishing_extras()
```

### Customizing Calculations

Override the agent methods:
```python
class MyPrintAgent(PrintCostingAgent):
    def calculate_printing_cost(self, job, sheets_data):
        # Your custom logic
        return custom_cost
```

## Troubleshooting

**Issue**: Materials not loading
```bash
# Check CSV format
head -20 GS_Final_Printing_Costing_System.csv

# Verify materials section starts at line 12
```

**Issue**: Item too large for sheet
```
Solution: Choose a larger material sheet or reduce finished size
```

**Issue**: API not starting
```bash
# Install Flask
pip install flask flask-cors

# Check port 5000 availability
lsof -i :5000
```

## License

This is a custom print costing system. Modify and use as needed.

## Support

For issues or questions, consult the code documentation or modify the pricing configuration in the CSV file.

---

**Expert Print Costing Made Simple** 🖨️
