#!/usr/bin/env python3
"""
Example usage of the GS Printing Costing Calculator
Demonstrates various calculation scenarios
"""

from costing_calculator import CostingSystem


def example_1_simple_flyer():
    """Example: Simple flyer printing"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Simple Flyer (500 copies, no lamination)")
    print("="*60)

    system = CostingSystem('GS_Final_Printing_Costing_System.csv')

    result = system.calculate_complete_job(
        material_name='170 GSM Art / Maplitho - 25x36',
        quantity=500,
        include_lamination=False,
        include_die=False
    )

    print(f"\nMaterial: {result['job_details']['material']}")
    print(f"Quantity: {result['job_details']['quantity']} sheets")
    print(f"\nCost Breakdown:")
    for component, cost in result['cost_breakdown'].items():
        print(f"  {component.replace('_', ' ').title()}: ₹{cost:,.2f}")
    print(f"\nSubtotal: ₹{result['subtotal']:,.2f}")
    print(f"GST (18%): ₹{result['gst']:,.2f}")
    print(f"{'='*60}")
    print(f"TOTAL: ₹{result['total']:,.2f}")
    print(f"{'='*60}\n")


def example_2_box_with_lamination():
    """Example: Box printing with lamination and die cutting"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Box Printing (2000 copies, with lamination & die)")
    print("="*60)

    system = CostingSystem('GS_Final_Printing_Costing_System.csv')

    result = system.calculate_complete_job(
        material_name='300 GSM Art Board - Demy 23x36',
        quantity=2000,
        include_lamination=True,
        lamination_width=10,
        lamination_height=12,
        include_die=True,
        num_dies=1
    )

    print(f"\nMaterial: {result['job_details']['material']}")
    print(f"Quantity: {result['job_details']['quantity']} sheets")
    print(f"Lamination: 10\" × 12\" per piece")
    print(f"Die: 1 die")
    print(f"\nCost Breakdown:")
    for component, cost in result['cost_breakdown'].items():
        print(f"  {component.replace('_', ' ').title()}: ₹{cost:,.2f}")
    print(f"\nSubtotal: ₹{result['subtotal']:,.2f}")
    print(f"GST (18%): ₹{result['gst']:,.2f}")
    print(f"{'='*60}")
    print(f"TOTAL: ₹{result['total']:,.2f}")
    print(f"{'='*60}\n")


def example_3_large_quantity():
    """Example: Large quantity printing"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Large Quantity (5000 copies)")
    print("="*60)

    system = CostingSystem('GS_Final_Printing_Costing_System.csv')

    result = system.calculate_complete_job(
        material_name='350 GSM Art Board - Demy 23x36',
        quantity=5000,
        include_lamination=False,
        include_die=False
    )

    print(f"\nMaterial: {result['job_details']['material']}")
    print(f"Quantity: {result['job_details']['quantity']} sheets")
    print(f"\nCost Breakdown:")
    for component, cost in result['cost_breakdown'].items():
        print(f"  {component.replace('_', ' ').title()}: ₹{cost:,.2f}")

    # Show printing cost breakdown
    printing = system.calculate_printing_cost(5000)
    print(f"\nPrinting Details: {printing['breakdown']}")

    print(f"\nSubtotal: ₹{result['subtotal']:,.2f}")
    print(f"GST (18%): ₹{result['gst']:,.2f}")
    print(f"{'='*60}")
    print(f"TOTAL: ₹{result['total']:,.2f}")
    print(f"Per Unit Cost: ₹{result['total']/5000:.2f}")
    print(f"{'='*60}\n")


def example_4_comparison():
    """Example: Compare different materials"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Material Comparison (1000 copies)")
    print("="*60)

    system = CostingSystem('GS_Final_Printing_Costing_System.csv')

    materials = [
        '300 GSM Art Board - Demy 23x36',
        '350 GSM Art Board - Demy 23x36',
        '300 GSM SBS Board - Demy 23x36'
    ]

    print(f"\n{'Material':<40} {'Board Cost':>12} {'Total Cost':>12}")
    print("-" * 65)

    for material in materials:
        result = system.calculate_complete_job(
            material_name=material,
            quantity=1000,
            include_lamination=False,
            include_die=False
        )
        board_cost = result['cost_breakdown']['board_cost']
        total_cost = result['total']
        print(f"{material:<40} ₹{board_cost:>10,.2f} ₹{total_cost:>10,.2f}")

    print("=" * 65 + "\n")


def example_5_individual_calculations():
    """Example: Individual component calculations"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Individual Component Calculations")
    print("="*60)

    system = CostingSystem('GS_Final_Printing_Costing_System.csv')

    # Board cost
    board = system.calculate_board_cost('400 GSM Art Board - Double Demy 28x40', 1000)
    print(f"\nBoard Cost (1000 sheets of 400 GSM Double Demy):")
    print(f"  Weight: {board['weight_kg']} kg")
    print(f"  Cost: ₹{board['board_cost']:,.2f}")

    # Printing cost
    printing = system.calculate_printing_cost(3500)
    print(f"\nPrinting Cost (3500 impressions):")
    print(f"  {printing['breakdown']}")
    print(f"  Cost: ₹{printing['printing_cost']:,.2f}")

    # Lamination cost
    lamination = system.calculate_lamination_cost(8, 10, 1000)
    print(f"\nLamination Cost (1000 pieces at 8\" × 10\"):")
    print(f"  Total area: {lamination['total_area_sqin']:,.2f} sq.in")
    print(f"  Cost: ₹{lamination['lamination_cost']:,.2f}")

    # Die cost
    die = system.calculate_die_cost(2, 2000)
    print(f"\nDie Cost (2 dies, 2000 copies):")
    print(f"  Die making: ₹{die['die_making_cost']:,.2f}")
    print(f"  Die cutting: ₹{die['die_cutting_cost']:,.2f}")
    print(f"  Total: ₹{die['total_die_cost']:,.2f}")

    print("\n" + "="*60 + "\n")


def main():
    """Run all examples"""
    print("\n" + "#"*60)
    print("#" + " "*58 + "#")
    print("#  GS PRINTING COSTING CALCULATOR - EXAMPLE SCENARIOS  #")
    print("#" + " "*58 + "#")
    print("#"*60)

    example_1_simple_flyer()
    example_2_box_with_lamination()
    example_3_large_quantity()
    example_4_comparison()
    example_5_individual_calculations()

    print("Examples completed!")
    print("Run 'python3 costing_calculator.py' for interactive mode.\n")


if __name__ == '__main__':
    main()
