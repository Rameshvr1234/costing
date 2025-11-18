#!/usr/bin/env python3
"""
Print Costing Examples
Common print job scenarios with calculations
"""

from print_costing_agent import (
    PrintCostingAgent, PricingConfig, JobSpecification,
    Material, PrintType, FinishingType
)


def setup_agent():
    """Initialize agent with materials"""
    config = PricingConfig()
    agent = PrintCostingAgent(config)
    agent.load_materials_from_csv('GS_Final_Printing_Costing_System.csv')
    return agent


def example_business_cards():
    """Example: Premium business cards"""
    print("\n" + "="*80)
    print("EXAMPLE 1: Premium Business Cards")
    print("="*80)

    agent = setup_agent()
    material = agent.materials['350 GSM Art Board - Demy 23x36']

    job = JobSpecification(
        job_name="Premium Business Cards - 350 GSM",
        print_type=PrintType.BUSINESS_CARD,
        finished_width=3.5,
        finished_height=2.0,
        quantity=1000,
        material=material,
        colors_front=4,
        colors_back=4,
        die_required=True,
        lamination_sides=2,
        finishing=[FinishingType.LAMINATION, FinishingType.SPOT_UV],
        wastage_percent=10.0,
        setup_sheets=50
    )

    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)

    return breakdown


def example_packaging_box():
    """Example: Luxury packaging box"""
    print("\n" + "="*80)
    print("EXAMPLE 2: Luxury Packaging Box")
    print("="*80)

    agent = setup_agent()
    material = agent.materials['350 GSM Art Board - Demy 23x36']

    job = JobSpecification(
        job_name="Luxury Gift Box - 350 GSM Board",
        print_type=PrintType.PACKAGING,
        finished_width=10.0,
        finished_height=12.0,
        quantity=3000,
        material=material,
        colors_front=4,
        colors_back=0,
        die_required=True,
        lamination_sides=1,
        finishing=[FinishingType.LAMINATION, FinishingType.EMBOSSING, FinishingType.SPOT_UV],
        wastage_percent=8.0,
        setup_sheets=100
    )

    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)

    return breakdown


def example_product_label():
    """Example: Product labels/stickers"""
    print("\n" + "="*80)
    print("EXAMPLE 3: Product Labels (Stickers)")
    print("="*80)

    agent = setup_agent()
    material = agent.materials['170 GSM Art / Maplitho - 25x36']

    job = JobSpecification(
        job_name="Product Labels 3x3 inch",
        print_type=PrintType.LABEL,
        finished_width=3.0,
        finished_height=3.0,
        quantity=10000,
        material=material,
        colors_front=4,
        colors_back=0,
        die_required=True,
        lamination_sides=1,
        finishing=[FinishingType.LAMINATION],
        wastage_percent=10.0,
        setup_sheets=100
    )

    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)

    return breakdown


def example_brochure():
    """Example: A4 Brochure"""
    print("\n" + "="*80)
    print("EXAMPLE 4: A4 Brochure (8.3 x 11.7 inch)")
    print("="*80)

    agent = setup_agent()
    material = agent.materials['170 GSM Art / Maplitho - 25x36']

    job = JobSpecification(
        job_name="A4 Marketing Brochure",
        print_type=PrintType.BROCHURE,
        finished_width=8.3,
        finished_height=11.7,
        quantity=5000,
        material=material,
        colors_front=4,
        colors_back=4,
        die_required=False,
        lamination_sides=0,
        finishing=[],
        wastage_percent=8.0,
        setup_sheets=100
    )

    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)

    return breakdown


def example_wedding_invitation():
    """Example: Wedding invitation card"""
    print("\n" + "="*80)
    print("EXAMPLE 5: Wedding Invitation Card")
    print("="*80)

    agent = setup_agent()
    material = agent.materials['300 GSM Art Board - Demy 23x36']

    job = JobSpecification(
        job_name="Premium Wedding Invitation 5x7 inch",
        print_type=PrintType.BUSINESS_CARD,
        finished_width=5.0,
        finished_height=7.0,
        quantity=500,
        material=material,
        colors_front=4,
        colors_back=0,
        die_required=True,
        lamination_sides=0,
        finishing=[FinishingType.EMBOSSING, FinishingType.FOIL_STAMPING],
        wastage_percent=12.0,
        setup_sheets=50
    )

    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)

    return breakdown


def example_large_poster():
    """Example: Large format poster"""
    print("\n" + "="*80)
    print("EXAMPLE 6: Large Format Poster")
    print("="*80)

    agent = setup_agent()
    material = agent.materials['170 GSM Art / Maplitho - 25x36']

    job = JobSpecification(
        job_name="24x36 inch Poster",
        print_type=PrintType.POSTER,
        finished_width=24.0,
        finished_height=36.0,
        quantity=100,
        material=material,
        colors_front=4,
        colors_back=0,
        die_required=False,
        lamination_sides=0,
        finishing=[],
        wastage_percent=5.0,
        setup_sheets=10
    )

    breakdown = agent.calculate_total_cost(job)
    agent.print_detailed_quotation(breakdown)

    return breakdown


def compare_quantities():
    """Compare costs at different quantities"""
    print("\n" + "="*80)
    print("EXAMPLE 7: Quantity Comparison (Business Cards)")
    print("="*80)

    agent = setup_agent()
    material = agent.materials['350 GSM Art Board - Demy 23x36']

    quantities = [500, 1000, 2000, 5000, 10000]

    print("\nCost comparison for different quantities:")
    print("-" * 80)
    print(f"{'Quantity':>10} | {'Total Cost':>15} | {'Per Unit':>12} | {'Savings':>12}")
    print("-" * 80)

    results = []
    for qty in quantities:
        job = JobSpecification(
            job_name=f"Business Cards - {qty} pcs",
            print_type=PrintType.BUSINESS_CARD,
            finished_width=3.5,
            finished_height=2.0,
            quantity=qty,
            material=material,
            colors_front=4,
            colors_back=4,
            die_required=True,
            lamination_sides=1,
            finishing=[FinishingType.LAMINATION]
        )

        breakdown = agent.calculate_total_cost(job)
        results.append(breakdown)

        if len(results) > 1:
            prev_per_unit = results[-2]['cost_per_unit']
            savings = ((prev_per_unit - breakdown['cost_per_unit']) / prev_per_unit) * 100
            savings_str = f"{savings:.1f}%"
        else:
            savings_str = "-"

        print(f"{qty:>10,} | ₹{breakdown['grand_total']:>13,.2f} | "
              f"₹{breakdown['cost_per_unit']:>10.2f} | {savings_str:>12}")

    print("-" * 80)
    print("\nKey Insight: Cost per unit decreases significantly with higher quantities")


def material_comparison():
    """Compare costs with different materials"""
    print("\n" + "="*80)
    print("EXAMPLE 8: Material Comparison (Same Job, Different Materials)")
    print("="*80)

    agent = setup_agent()

    print("\nCost comparison for 8x10 packaging box across materials:")
    print("-" * 80)
    print(f"{'Material':40} | {'GSM':>5} | {'Total Cost':>15} | {'Per Unit':>12}")
    print("-" * 80)

    for mat_name, material in agent.materials.items():
        if material.gsm < 250:  # Skip thin papers for packaging
            continue

        job = JobSpecification(
            job_name=f"Packaging Box - {mat_name}",
            print_type=PrintType.PACKAGING,
            finished_width=8.0,
            finished_height=10.0,
            quantity=3000,
            material=material,
            colors_front=4,
            colors_back=4,
            die_required=True,
            lamination_sides=1,
            finishing=[FinishingType.LAMINATION]
        )

        breakdown = agent.calculate_total_cost(job)

        print(f"{mat_name[:38]:40} | {material.gsm:>5} | "
              f"₹{breakdown['grand_total']:>13,.2f} | ₹{breakdown['cost_per_unit']:>10.2f}")

    print("-" * 80)
    print("\nKey Insight: Different materials and GSM affect cost due to weight")


def main():
    """Run all examples"""
    print("\n" + "="*80)
    print(" "*20 + "PRINT COSTING EXAMPLES")
    print(" "*15 + "Comprehensive Print Job Scenarios")
    print("="*80)

    # Run individual examples
    example_business_cards()
    example_packaging_box()
    example_product_label()
    example_brochure()
    example_wedding_invitation()
    example_large_poster()

    # Run comparisons
    compare_quantities()
    material_comparison()

    print("\n" + "="*80)
    print("All examples completed!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
