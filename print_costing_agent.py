#!/usr/bin/env python3
"""
Print Costing Logic Agent
A comprehensive print estimation system that works like a print industry expert.
"""

import csv
import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum


class PrintType(Enum):
    """Types of print jobs"""
    PACKAGING = "packaging"
    BOOK_COVER = "book_cover"
    BOOK_INSIDE = "book_inside"
    POSTER = "poster"
    STICKER = "sticker"
    LABEL = "label"
    BUSINESS_CARD = "business_card"
    BROCHURE = "brochure"


class FinishingType(Enum):
    """Types of finishing options"""
    LAMINATION = "lamination"
    DIE_CUTTING = "die_cutting"
    EMBOSSING = "embossing"
    SPOT_UV = "spot_uv"
    FOIL_STAMPING = "foil_stamping"
    BINDING = "binding"


@dataclass
class Material:
    """Material specification"""
    name: str
    category: str
    width: float  # inches
    height: float  # inches
    gsm: int

    @property
    def area_sq_inches(self) -> float:
        """Calculate sheet area in square inches"""
        return self.width * self.height

    @property
    def area_sq_feet(self) -> float:
        """Calculate sheet area in square feet"""
        return self.area_sq_inches / 144

    def weight_per_sheet_kg(self) -> float:
        """Calculate weight of one sheet in kg"""
        # GSM = grams per square meter
        # Convert sheet area to square meters and multiply by GSM
        area_sq_meters = (self.width * self.height) / 1550.0031  # 1 sq.m = 1550 sq.in
        weight_grams = area_sq_meters * self.gsm
        return weight_grams / 1000  # convert to kg


@dataclass
class JobSpecification:
    """Print job specifications"""
    job_name: str
    print_type: PrintType

    # Finished size
    finished_width: float  # inches
    finished_height: float  # inches

    # Quantity
    quantity: int

    # Material
    material: Material

    # Printing details
    colors_front: int = 4  # CMYK
    colors_back: int = 0

    # Finishing
    finishing: List[FinishingType] = field(default_factory=list)
    die_required: bool = False
    lamination_sides: int = 0  # 0, 1, or 2

    # Book specific
    pages: Optional[int] = None
    signatures: Optional[int] = None

    # Additional parameters
    wastage_percent: float = 8.0  # Industry standard wastage
    setup_sheets: int = 100  # Sheets wasted in setup

    @property
    def finished_area_sq_inches(self) -> float:
        """Calculate finished product area"""
        return self.finished_width * self.finished_height

    @property
    def is_double_sided(self) -> bool:
        """Check if job is printed on both sides"""
        return self.colors_back > 0


@dataclass
class PricingConfig:
    """Pricing configuration from CSV"""
    board_rate_per_kg: float = 78.0
    lamination_rate_per_100_sqin: float = 0.7
    printing_first_1000: float = 2500.0
    printing_extra_1000: float = 500.0
    die_making_per_die: float = 2500.0
    die_cutting_per_1000: float = 500.0
    gst_percent: float = 18.0
    book_inside_rate_per_signature: float = 2500.0
    book_cover_rate: float = 2500.0

    # Expert adjustments
    min_printing_charge: float = 2000.0
    setup_charge: float = 500.0
    design_charge_per_hour: float = 500.0
    rush_job_multiplier: float = 1.5


class PrintCostingAgent:
    """
    Expert print costing agent that calculates accurate print job costs
    """

    def __init__(self, config: PricingConfig):
        self.config = config
        self.materials: Dict[str, Material] = {}

    def load_materials_from_csv(self, csv_path: str):
        """Load material specifications from CSV"""
        with open(csv_path, 'r') as f:
            lines = f.readlines()

            # Find the materials header (starts at line 12 in the CSV)
            material_section_started = False
            for i, line in enumerate(lines):
                if 'Material Name,Category,Width' in line:
                    # Found the materials header
                    material_lines = lines[i:]
                    reader = csv.DictReader(material_lines)
                    for row in reader:
                        if row.get('Material Name') and row.get('GSM'):
                            try:
                                gsm_val = row['GSM'].strip()
                                if not gsm_val:
                                    continue
                                material = Material(
                                    name=row['Material Name'].strip(),
                                    category=row['Category'].strip(),
                                    width=float(row['Width (inch)'].strip()),
                                    height=float(row['Height (inch)'].strip()),
                                    gsm=int(gsm_val)
                                )
                                self.materials[material.name] = material
                            except (ValueError, KeyError) as e:
                                continue
                    break

    def calculate_ups(self, sheet_width: float, sheet_height: float,
                      item_width: float, item_height: float) -> Tuple[int, str]:
        """
        Calculate UPS (Units Per Sheet) - how many finished pieces fit on one sheet
        This is critical print industry logic
        """
        # Try both orientations
        # Orientation 1: items aligned with sheet
        ups_1_across = int(sheet_width / item_width)
        ups_1_down = int(sheet_height / item_height)
        ups_orientation_1 = ups_1_across * ups_1_down

        # Orientation 2: items rotated 90 degrees
        ups_2_across = int(sheet_width / item_height)
        ups_2_down = int(sheet_height / item_width)
        ups_orientation_2 = ups_2_across * ups_2_down

        if ups_orientation_1 >= ups_orientation_2:
            return ups_orientation_1, f"{ups_1_across} across × {ups_1_down} down"
        else:
            return ups_orientation_2, f"{ups_2_across} across × {ups_2_down} down (rotated)"

    def calculate_sheets_required(self, job: JobSpecification) -> Dict:
        """Calculate number of sheets needed including wastage"""
        # Calculate UPS
        ups, layout = self.calculate_ups(
            job.material.width,
            job.material.height,
            job.finished_width,
            job.finished_height
        )

        if ups == 0:
            raise ValueError(f"Item too large for sheet! Item: {job.finished_width}×{job.finished_height}, "
                           f"Sheet: {job.material.width}×{job.material.height}")

        # Calculate sheets needed for quantity
        sheets_for_quantity = math.ceil(job.quantity / ups)

        # Add wastage
        wastage_sheets = math.ceil(sheets_for_quantity * (job.wastage_percent / 100))
        setup_sheets = job.setup_sheets

        total_sheets = sheets_for_quantity + wastage_sheets + setup_sheets

        return {
            'ups': ups,
            'layout': layout,
            'sheets_for_quantity': sheets_for_quantity,
            'wastage_sheets': wastage_sheets,
            'setup_sheets': setup_sheets,
            'total_sheets': total_sheets,
            'efficiency': (ups * job.finished_area_sq_inches / job.material.area_sq_inches) * 100
        }

    def calculate_material_cost(self, job: JobSpecification, sheets_data: Dict) -> Dict:
        """Calculate material (board/paper) cost"""
        total_sheets = sheets_data['total_sheets']
        weight_per_sheet = job.material.weight_per_sheet_kg()
        total_weight_kg = total_sheets * weight_per_sheet
        material_cost = total_weight_kg * self.config.board_rate_per_kg

        return {
            'weight_per_sheet_kg': weight_per_sheet,
            'total_weight_kg': total_weight_kg,
            'rate_per_kg': self.config.board_rate_per_kg,
            'total_cost': material_cost
        }

    def calculate_printing_cost(self, job: JobSpecification, sheets_data: Dict) -> Dict:
        """Calculate printing cost using slab-based pricing"""
        total_sheets = sheets_data['total_sheets']

        # Calculate number of printing forms needed
        forms = 1
        if job.is_double_sided:
            forms = 2

        # Slab-based pricing per form
        cost_per_form = 0
        if total_sheets <= 1000:
            cost_per_form = self.config.printing_first_1000
        else:
            cost_per_form = self.config.printing_first_1000
            extra_sheets = total_sheets - 1000
            extra_1000s = math.ceil(extra_sheets / 1000)
            cost_per_form += extra_1000s * self.config.printing_extra_1000

        total_printing_cost = cost_per_form * forms

        # Apply minimum charge
        if total_printing_cost < self.config.min_printing_charge:
            total_printing_cost = self.config.min_printing_charge

        return {
            'forms': forms,
            'sheets': total_sheets,
            'cost_per_form': cost_per_form,
            'total_cost': total_printing_cost,
            'cost_per_unit': total_printing_cost / job.quantity
        }

    def calculate_lamination_cost(self, job: JobSpecification) -> Dict:
        """Calculate lamination cost"""
        if job.lamination_sides == 0:
            return {'total_cost': 0, 'sides': 0}

        area_per_unit = job.finished_area_sq_inches
        total_area = area_per_unit * job.quantity * job.lamination_sides

        # Rate is per 100 sq.in
        cost = (total_area / 100) * self.config.lamination_rate_per_100_sqin

        return {
            'sides': job.lamination_sides,
            'area_per_unit_sqin': area_per_unit,
            'total_area_sqin': total_area,
            'rate_per_100_sqin': self.config.lamination_rate_per_100_sqin,
            'total_cost': cost
        }

    def calculate_die_cutting_cost(self, job: JobSpecification) -> Dict:
        """Calculate die making and cutting cost"""
        if not job.die_required:
            return {'die_making': 0, 'die_cutting': 0, 'total_cost': 0}

        die_making_cost = self.config.die_making_per_die

        # Die cutting cost based on quantity
        cutting_1000s = math.ceil(job.quantity / 1000)
        die_cutting_cost = cutting_1000s * self.config.die_cutting_per_1000

        total_cost = die_making_cost + die_cutting_cost

        return {
            'die_making': die_making_cost,
            'die_cutting': die_cutting_cost,
            'cutting_1000s': cutting_1000s,
            'total_cost': total_cost
        }

    def calculate_book_printing_cost(self, job: JobSpecification) -> Dict:
        """Special calculation for book printing"""
        if job.print_type not in [PrintType.BOOK_COVER, PrintType.BOOK_INSIDE]:
            return {'total_cost': 0}

        cost = 0
        details = {}

        if job.print_type == PrintType.BOOK_COVER:
            cost = self.config.book_cover_rate
            details['type'] = 'cover'
            details['rate'] = self.config.book_cover_rate

        elif job.print_type == PrintType.BOOK_INSIDE:
            if job.signatures:
                cost = job.signatures * self.config.book_inside_rate_per_signature
                details['type'] = 'inside'
                details['signatures'] = job.signatures
                details['rate_per_signature'] = self.config.book_inside_rate_per_signature

        return {
            'total_cost': cost * job.quantity,
            'cost_per_unit': cost,
            'details': details
        }

    def calculate_finishing_extras(self, job: JobSpecification) -> Dict:
        """Calculate additional finishing costs"""
        extras = {}
        total = 0

        # Embossing
        if FinishingType.EMBOSSING in job.finishing:
            embossing_cost = 3000 + (job.quantity / 1000) * 800
            extras['embossing'] = embossing_cost
            total += embossing_cost

        # Spot UV
        if FinishingType.SPOT_UV in job.finishing:
            spot_uv_cost = 2000 + (job.quantity / 1000) * 600
            extras['spot_uv'] = spot_uv_cost
            total += spot_uv_cost

        # Foil stamping
        if FinishingType.FOIL_STAMPING in job.finishing:
            foil_cost = 3500 + (job.quantity / 1000) * 1000
            extras['foil_stamping'] = foil_cost
            total += foil_cost

        return {
            'items': extras,
            'total_cost': total
        }

    def calculate_total_cost(self, job: JobSpecification) -> Dict:
        """
        Master calculation method - calculates complete job cost
        """
        breakdown = {
            'job_name': job.job_name,
            'quantity': job.quantity,
            'material': job.material.name
        }

        # Sheets calculation
        sheets_data = self.calculate_sheets_required(job)
        breakdown['sheets'] = sheets_data

        # Material cost
        material_cost_data = self.calculate_material_cost(job, sheets_data)
        breakdown['material_cost'] = material_cost_data

        # Printing cost
        if job.print_type in [PrintType.BOOK_COVER, PrintType.BOOK_INSIDE]:
            printing_cost_data = self.calculate_book_printing_cost(job)
        else:
            printing_cost_data = self.calculate_printing_cost(job, sheets_data)
        breakdown['printing_cost'] = printing_cost_data

        # Lamination
        lamination_cost_data = self.calculate_lamination_cost(job)
        breakdown['lamination_cost'] = lamination_cost_data

        # Die cutting
        die_cost_data = self.calculate_die_cutting_cost(job)
        breakdown['die_cost'] = die_cost_data

        # Finishing extras
        finishing_cost_data = self.calculate_finishing_extras(job)
        breakdown['finishing_extras'] = finishing_cost_data

        # Setup charge
        setup_cost = self.config.setup_charge
        breakdown['setup_charge'] = setup_cost

        # Subtotal
        subtotal = (
            material_cost_data['total_cost'] +
            printing_cost_data['total_cost'] +
            lamination_cost_data['total_cost'] +
            die_cost_data['total_cost'] +
            finishing_cost_data['total_cost'] +
            setup_cost
        )
        breakdown['subtotal'] = subtotal

        # GST
        gst_amount = subtotal * (self.config.gst_percent / 100)
        breakdown['gst'] = {
            'rate': self.config.gst_percent,
            'amount': gst_amount
        }

        # Grand total
        grand_total = subtotal + gst_amount
        breakdown['grand_total'] = grand_total

        # Per unit cost
        breakdown['cost_per_unit'] = grand_total / job.quantity

        return breakdown

    def print_detailed_quotation(self, breakdown: Dict):
        """Print a detailed, professional quotation"""
        print("\n" + "="*80)
        print(f"PRINT JOB QUOTATION: {breakdown['job_name']}")
        print("="*80)

        print(f"\nQuantity: {breakdown['quantity']:,} units")
        print(f"Material: {breakdown['material']}")

        # Sheets info
        sheets = breakdown['sheets']
        print(f"\n{'SHEET LAYOUT':-^80}")
        print(f"  Units per Sheet (UPS): {sheets['ups']} - {sheets['layout']}")
        print(f"  Sheet Efficiency: {sheets['efficiency']:.1f}%")
        print(f"  Sheets Required: {sheets['sheets_for_quantity']:,}")
        print(f"  Wastage Sheets: {sheets['wastage_sheets']:,}")
        print(f"  Setup Sheets: {sheets['setup_sheets']:,}")
        print(f"  Total Sheets: {sheets['total_sheets']:,}")

        # Material cost
        material = breakdown['material_cost']
        print(f"\n{'MATERIAL COST':-^80}")
        print(f"  Weight per Sheet: {material['weight_per_sheet_kg']:.4f} kg")
        print(f"  Total Weight: {material['total_weight_kg']:.2f} kg")
        print(f"  Rate: ₹{material['rate_per_kg']:.2f}/kg")
        print(f"  Total: ₹{material['total_cost']:,.2f}")

        # Printing cost
        printing = breakdown['printing_cost']
        print(f"\n{'PRINTING COST':-^80}")
        print(f"  Printing Forms: {printing.get('forms', 1)}")
        print(f"  Total Sheets: {printing.get('sheets', 0):,}")
        if 'cost_per_form' in printing:
            print(f"  Cost per Form: ₹{printing['cost_per_form']:,.2f}")
        print(f"  Total: ₹{printing['total_cost']:,.2f}")

        # Lamination
        lamination = breakdown['lamination_cost']
        if lamination['total_cost'] > 0:
            print(f"\n{'LAMINATION COST':-^80}")
            print(f"  Sides: {lamination['sides']}")
            print(f"  Total Area: {lamination['total_area_sqin']:,.0f} sq.in")
            print(f"  Rate: ₹{lamination['rate_per_100_sqin']:.2f}/100 sq.in")
            print(f"  Total: ₹{lamination['total_cost']:,.2f}")

        # Die cutting
        die = breakdown['die_cost']
        if die['total_cost'] > 0:
            print(f"\n{'DIE CUTTING COST':-^80}")
            print(f"  Die Making: ₹{die['die_making']:,.2f}")
            print(f"  Die Cutting: ₹{die['die_cutting']:,.2f}")
            print(f"  Total: ₹{die['total_cost']:,.2f}")

        # Finishing extras
        extras = breakdown['finishing_extras']
        if extras['total_cost'] > 0:
            print(f"\n{'FINISHING EXTRAS':-^80}")
            for item, cost in extras['items'].items():
                print(f"  {item.replace('_', ' ').title()}: ₹{cost:,.2f}")
            print(f"  Total: ₹{extras['total_cost']:,.2f}")

        # Setup
        print(f"\n{'OTHER CHARGES':-^80}")
        print(f"  Setup Charge: ₹{breakdown['setup_charge']:,.2f}")

        # Totals
        print(f"\n{'COST SUMMARY':-^80}")
        print(f"  Subtotal: ₹{breakdown['subtotal']:,.2f}")
        print(f"  GST ({breakdown['gst']['rate']}%): ₹{breakdown['gst']['amount']:,.2f}")
        print(f"  {'GRAND TOTAL':>20}: ₹{breakdown['grand_total']:,.2f}")
        print(f"  {'Cost per Unit':>20}: ₹{breakdown['cost_per_unit']:.2f}")

        print("\n" + "="*80 + "\n")


def main():
    """Interactive CLI for print costing"""
    print("="*80)
    print("PRINT COSTING AGENT - Expert Print Estimation System")
    print("="*80)

    # Load configuration
    config = PricingConfig()
    agent = PrintCostingAgent(config)

    # Load materials from CSV
    try:
        agent.load_materials_from_csv('GS_Final_Printing_Costing_System.csv')
        print(f"\n✓ Loaded {len(agent.materials)} materials from CSV")
    except Exception as e:
        print(f"\n⚠ Warning: Could not load materials from CSV: {e}")
        # Add default materials
        agent.materials['170 GSM Art - 25x36'] = Material(
            "170 GSM Art - 25x36", "Art/Maplitho", 25, 36, 170
        )

    # Show available materials
    print("\nAvailable Materials:")
    for i, (name, mat) in enumerate(agent.materials.items(), 1):
        print(f"  {i}. {name} - {mat.width}\"×{mat.height}\" - {mat.gsm} GSM")

    # Example job
    print("\n" + "-"*80)
    print("SAMPLE CALCULATION: Packaging Box")
    print("-"*80)

    # Create a sample job
    material = list(agent.materials.values())[0]

    sample_job = JobSpecification(
        job_name="Luxury Packaging Box",
        print_type=PrintType.PACKAGING,
        finished_width=8.0,
        finished_height=10.0,
        quantity=5000,
        material=material,
        colors_front=4,
        colors_back=4,
        die_required=True,
        lamination_sides=1,
        finishing=[FinishingType.LAMINATION],
        wastage_percent=8.0,
        setup_sheets=100
    )

    # Calculate and print
    breakdown = agent.calculate_total_cost(sample_job)
    agent.print_detailed_quotation(breakdown)

    # Another example - Business Cards
    print("\n" + "-"*80)
    print("SAMPLE CALCULATION: Business Cards")
    print("-"*80)

    business_card_job = JobSpecification(
        job_name="Premium Business Cards",
        print_type=PrintType.BUSINESS_CARD,
        finished_width=3.5,
        finished_height=2.0,
        quantity=1000,
        material=material,
        colors_front=4,
        colors_back=4,
        die_required=True,
        lamination_sides=2,
        finishing=[FinishingType.LAMINATION],
        wastage_percent=10.0,
        setup_sheets=50
    )

    breakdown2 = agent.calculate_total_cost(business_card_job)
    agent.print_detailed_quotation(breakdown2)


if __name__ == "__main__":
    main()
