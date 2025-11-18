#!/usr/bin/env python3
"""
Custom Print Job Calculator
Easy-to-use interface for calculating print job costs
"""

from print_costing_agent import (
    PrintCostingAgent, PricingConfig, JobSpecification,
    Material, PrintType, FinishingType
)


def get_material_choice(agent: PrintCostingAgent) -> Material:
    """Let user select material"""
    materials = list(agent.materials.values())

    print("\nSelect Material:")
    for i, mat in enumerate(materials, 1):
        print(f"  {i}. {mat.name} ({mat.gsm} GSM, {mat.width}\"×{mat.height}\")")

    while True:
        try:
            choice = int(input("\nEnter material number: "))
            if 1 <= choice <= len(materials):
                return materials[choice - 1]
            else:
                print(f"Please enter a number between 1 and {len(materials)}")
        except ValueError:
            print("Please enter a valid number")


def get_print_type() -> PrintType:
    """Let user select print type"""
    print("\nSelect Print Type:")
    types = list(PrintType)
    for i, ptype in enumerate(types, 1):
        print(f"  {i}. {ptype.value.replace('_', ' ').title()}")

    while True:
        try:
            choice = int(input("\nEnter print type number: "))
            if 1 <= choice <= len(types):
                return types[choice - 1]
            else:
                print(f"Please enter a number between 1 and {len(types)}")
        except ValueError:
            print("Please enter a valid number")


def get_float_input(prompt: str, default: float = None) -> float:
    """Get float input with optional default"""
    if default is not None:
        prompt += f" [{default}]"
    prompt += ": "

    while True:
        try:
            value = input(prompt).strip()
            if value == "" and default is not None:
                return default
            return float(value)
        except ValueError:
            print("Please enter a valid number")


def get_int_input(prompt: str, default: int = None) -> int:
    """Get integer input with optional default"""
    if default is not None:
        prompt += f" [{default}]"
    prompt += ": "

    while True:
        try:
            value = input(prompt).strip()
            if value == "" and default is not None:
                return default
            return int(value)
        except ValueError:
            print("Please enter a valid integer")


def get_yes_no(prompt: str, default: bool = False) -> bool:
    """Get yes/no input"""
    default_str = "Y/n" if default else "y/N"
    prompt += f" [{default_str}]: "

    while True:
        value = input(prompt).strip().lower()
        if value == "":
            return default
        if value in ['y', 'yes']:
            return True
        if value in ['n', 'no']:
            return False
        print("Please enter 'y' or 'n'")


def calculate_custom_job():
    """Interactive custom job calculator"""
    print("="*80)
    print("CUSTOM PRINT JOB CALCULATOR")
    print("="*80)

    # Initialize agent
    config = PricingConfig()
    agent = PrintCostingAgent(config)

    # Load materials
    try:
        agent.load_materials_from_csv('GS_Final_Printing_Costing_System.csv')
        print(f"✓ Loaded {len(agent.materials)} materials")
    except Exception as e:
        print(f"⚠ Could not load materials: {e}")
        return

    # Get job details
    job_name = input("\nJob Name: ").strip() or "Custom Print Job"

    print_type = get_print_type()
    material = get_material_choice(agent)

    print("\n" + "-"*80)
    print("FINISHED SIZE (in inches)")
    print("-"*80)
    finished_width = get_float_input("Width")
    finished_height = get_float_input("Height")

    print("\n" + "-"*80)
    print("QUANTITY & PRINTING")
    print("-"*80)
    quantity = get_int_input("Quantity")
    colors_front = get_int_input("Colors on front (CMYK = 4)", 4)
    colors_back = get_int_input("Colors on back (0 for none)", 0)

    print("\n" + "-"*80)
    print("FINISHING OPTIONS")
    print("-"*80)
    die_required = get_yes_no("Die cutting required?")

    lamination_sides = 0
    if get_yes_no("Lamination required?"):
        lamination_sides = get_int_input("Lamination sides (1 or 2)", 1)

    # Additional finishing
    finishing = []
    if get_yes_no("Embossing?"):
        finishing.append(FinishingType.EMBOSSING)
    if get_yes_no("Spot UV?"):
        finishing.append(FinishingType.SPOT_UV)
    if get_yes_no("Foil stamping?"):
        finishing.append(FinishingType.FOIL_STAMPING)

    print("\n" + "-"*80)
    print("PRODUCTION PARAMETERS")
    print("-"*80)
    wastage_percent = get_float_input("Wastage percentage", 8.0)
    setup_sheets = get_int_input("Setup sheets", 100)

    # Create job specification
    job = JobSpecification(
        job_name=job_name,
        print_type=print_type,
        finished_width=finished_width,
        finished_height=finished_height,
        quantity=quantity,
        material=material,
        colors_front=colors_front,
        colors_back=colors_back,
        die_required=die_required,
        lamination_sides=lamination_sides,
        finishing=finishing,
        wastage_percent=wastage_percent,
        setup_sheets=setup_sheets
    )

    # Calculate and display
    print("\n\n")
    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)


def quick_quote(
    job_name: str,
    width: float,
    height: float,
    quantity: int,
    material_name: str = None,
    double_sided: bool = False,
    lamination: int = 0,
    die_cutting: bool = False
):
    """Quick quote function for API usage"""

    config = PricingConfig()
    agent = PrintCostingAgent(config)
    agent.load_materials_from_csv('GS_Final_Printing_Costing_System.csv')

    # Select material
    if material_name:
        material = agent.materials.get(material_name)
        if not material:
            # Try to find partial match
            for name, mat in agent.materials.items():
                if material_name.lower() in name.lower():
                    material = mat
                    break
            else:
                material = list(agent.materials.values())[0]
    else:
        material = list(agent.materials.values())[0]

    job = JobSpecification(
        job_name=job_name,
        print_type=PrintType.PACKAGING,
        finished_width=width,
        finished_height=height,
        quantity=quantity,
        material=material,
        colors_front=4,
        colors_back=4 if double_sided else 0,
        die_required=die_cutting,
        lamination_sides=lamination,
        finishing=[FinishingType.LAMINATION] if lamination > 0 else []
    )

    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)

    return breakdown


def preset_examples():
    """Show some preset examples"""
    print("="*80)
    print("PRESET EXAMPLES")
    print("="*80)

    examples = {
        '1': {
            'name': 'Business Cards (1000 pcs)',
            'width': 3.5, 'height': 2.0, 'quantity': 1000,
            'double_sided': True, 'lamination': 2, 'die_cutting': True
        },
        '2': {
            'name': 'A4 Flyers (5000 pcs)',
            'width': 8.3, 'height': 11.7, 'quantity': 5000,
            'double_sided': True, 'lamination': 0, 'die_cutting': False
        },
        '3': {
            'name': 'Packaging Box 8x10 (3000 pcs)',
            'width': 8.0, 'height': 10.0, 'quantity': 3000,
            'double_sided': True, 'lamination': 1, 'die_cutting': True
        },
        '4': {
            'name': 'Stickers 4x4 (10000 pcs)',
            'width': 4.0, 'height': 4.0, 'quantity': 10000,
            'double_sided': False, 'lamination': 1, 'die_cutting': True
        },
        '5': {
            'name': 'Wedding Invitation 5x7 (500 pcs)',
            'width': 5.0, 'height': 7.0, 'quantity': 500,
            'double_sided': False, 'lamination': 0, 'die_cutting': True
        }
    }

    for key, example in examples.items():
        print(f"\n  {key}. {example['name']}")

    print("\n  6. Custom Job (Interactive)")
    print("  0. Exit")

    choice = input("\nSelect example: ").strip()

    if choice == '0':
        return
    elif choice == '6':
        calculate_custom_job()
    elif choice in examples:
        example = examples[choice]
        print(f"\nCalculating: {example['name']}\n")
        quick_quote(**example)
    else:
        print("Invalid choice")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        if sys.argv[1] == '--interactive':
            calculate_custom_job()
        elif sys.argv[1] == '--examples':
            preset_examples()
        else:
            print("Usage:")
            print("  python custom_calculator.py --interactive   # Interactive mode")
            print("  python custom_calculator.py --examples      # Preset examples")
    else:
        preset_examples()
