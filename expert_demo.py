#!/usr/bin/env python3
"""
Demonstration of Print Expert Agent
Shows intelligent analysis and recommendations for various print jobs
"""

from print_expert_agent import (
    PrintExpertAgent, JobSpecification, JobType, FinishType
)


def demo_business_cards():
    """Demo: Business card printing with expert analysis"""
    print("\n" + "█"*70)
    print("DEMO 1: BUSINESS CARD PRINTING")
    print("█"*70)

    agent = PrintExpertAgent()

    # Customer wants 1000 business cards
    job_spec = JobSpecification(
        job_type=JobType.BUSINESS_CARD,
        final_size_width=3.5,
        final_size_height=2.0,
        quantity=1000,
        finish=FinishType.MATTE_LAMINATION,
        die_cutting=True,
        colors="4+4"
    )

    print("\n📞 Customer Request:")
    print(f"   'I need {job_spec.quantity} business cards, 3.5\" × 2\"'")
    print(f"   'Want them laminated with rounded corners'")

    analysis = agent.analyze_job(job_spec)

    # Show optimization
    print("\n🤔 Expert: 'Let me check if adjusting quantity could save you money...'")
    agent.optimize_quantity(job_spec)


def demo_packaging_box():
    """Demo: Custom packaging box with die cutting"""
    print("\n" + "█"*70)
    print("DEMO 2: CUSTOM PACKAGING BOX")
    print("█"*70)

    agent = PrintExpertAgent()

    job_spec = JobSpecification(
        job_type=JobType.BOX,
        final_size_width=8.0,
        final_size_height=6.0,
        quantity=2500,
        finish=FinishType.GLOSS_LAMINATION,
        die_cutting=True
    )

    print("\n📞 Customer Request:")
    print(f"   'Need {job_spec.quantity} product boxes, 8\" × 6\" flat size'")
    print(f"   'Premium finish with die cut for assembly'")

    analysis = agent.analyze_job(job_spec)


def demo_flyer_comparison():
    """Demo: A5 flyer with finish comparison"""
    print("\n" + "█"*70)
    print("DEMO 3: PROMOTIONAL FLYER - FINISH COMPARISON")
    print("█"*70)

    agent = PrintExpertAgent()

    # A5 size
    job_spec = JobSpecification(
        job_type=JobType.FLYER,
        final_size_width=5.83,
        final_size_height=8.27,
        quantity=3000,
        finish=FinishType.NO_LAMINATION,
        die_cutting=False
    )

    print("\n📞 Customer Request:")
    print(f"   'Need {job_spec.quantity} A5 flyers for an event'")
    print(f"   'Not sure if we should laminate them or not'")

    print("\n🤔 Expert: 'Let me show you the cost difference for various finishing options...'")

    agent.compare_finishing_options(job_spec)


def demo_label_production():
    """Demo: Product labels with optimization"""
    print("\n" + "█"*70)
    print("DEMO 4: PRODUCT LABELS")
    print("█"*70)

    agent = PrintExpertAgent()

    job_spec = JobSpecification(
        job_type=JobType.LABEL,
        final_size_width=4.0,
        final_size_height=3.0,
        quantity=800,
        finish=FinishType.NO_LAMINATION,
        die_cutting=True
    )

    print("\n📞 Customer Request:")
    print(f"   'Need about {job_spec.quantity} product labels, 4\" × 3\"'")
    print(f"   'Die cut to oval shape'")

    print("\n🤔 Expert: 'I notice you're ordering 800. Let me analyze the best quantity...'")

    analysis = agent.analyze_job(job_spec)

    # Show why 1000 might be better
    agent.optimize_quantity(job_spec)


def demo_large_poster():
    """Demo: Large format poster"""
    print("\n" + "█"*70)
    print("DEMO 5: LARGE FORMAT POSTER")
    print("█"*70)

    agent = PrintExpertAgent()

    job_spec = JobSpecification(
        job_type=JobType.POSTER,
        final_size_width=18.0,
        final_size_height=24.0,
        quantity=500,
        finish=FinishType.NO_LAMINATION,
        die_cutting=False
    )

    print("\n📞 Customer Request:")
    print(f"   'Need {job_spec.quantity} posters, 18\" × 24\"'")
    print(f"   'For indoor display'")

    analysis = agent.analyze_job(job_spec)

    print("\n💭 Expert Note:")
    print("   For this large size, we're seeing lower sheet utilization.")
    print("   The expert system automatically calculated the optimal imposition.")


def demo_small_run_warning():
    """Demo: Small run showing warnings"""
    print("\n" + "█"*70)
    print("DEMO 6: SMALL RUN WITH EXPERT WARNINGS")
    print("█"*70)

    agent = PrintExpertAgent()

    job_spec = JobSpecification(
        job_type=JobType.FLYER,
        final_size_width=5.5,
        final_size_height=8.5,
        quantity=100,  # Very small quantity
        finish=FinishType.MATTE_LAMINATION,
        die_cutting=True
    )

    print("\n📞 Customer Request:")
    print(f"   'Need just {job_spec.quantity} flyers with lamination and die cutting'")

    print("\n🤔 Expert: 'This is a small quantity with premium finishing...'")

    analysis = agent.analyze_job(job_spec)

    print("\n💭 Expert Consultation:")
    print("   Notice how the expert warned about setup costs for small quantities.")
    print("   This helps customers make informed decisions!")


def demo_material_comparison():
    """Demo: Comparing materials for same job"""
    print("\n" + "█"*70)
    print("DEMO 7: MATERIAL COMPARISON FOR SAME JOB")
    print("█"*70)

    agent = PrintExpertAgent()

    job_spec = JobSpecification(
        job_type=JobType.PACKAGING,
        final_size_width=10.0,
        final_size_height=8.0,
        quantity=2000,
        finish=FinishType.MATTE_LAMINATION,
        die_cutting=True
    )

    print("\n📞 Customer Request:")
    print(f"   'Need packaging, 10\" × 8\", {job_spec.quantity} units'")
    print(f"   'What's my best material option?'")

    print("\n🤔 Expert: 'I'll analyze all suitable materials for your job...'")

    analysis = agent.analyze_job(job_spec)

    print("\n💭 Expert Note:")
    print("   The expert automatically compared alternative materials")
    print("   showing you different options with their utilization rates!")


def show_key_features():
    """Explain key features of the expert system"""
    print("\n" + "="*70)
    print("🎓 KEY FEATURES OF THE PRINT EXPERT AGENT")
    print("="*70)

    features = [
        ("🧮 Intelligent Imposition",
         "Automatically calculates how many pieces fit on a sheet, trying both orientations"),

        ("📊 Spoilage Calculation",
         "Adds appropriate waste allowance based on quantity (5% for small, 1% for large)"),

        ("🎯 Material Recommendation",
         "Suggests best material based on job type, size, and sheet utilization"),

        ("💰 Cost Optimization",
         "Identifies quantity break points where per-unit pricing improves"),

        ("✨ Finish Comparison",
         "Shows cost impact of different lamination and die options"),

        ("⚠️ Expert Warnings",
         "Alerts about setup costs, small quantities, and other considerations"),

        ("💡 Professional Tips",
         "Provides industry best practices and recommendations"),

        ("📈 Alternative Analysis",
         "Compares multiple suitable materials side-by-side"),

        ("🔍 Utilization Analysis",
         "Shows sheet wastage and optimal layout patterns"),

        ("🎨 Job Type Intelligence",
         "Knows typical specs for business cards, boxes, flyers, etc.")
    ]

    for i, (feature, description) in enumerate(features, 1):
        print(f"\n{i:2d}. {feature}")
        print(f"    {description}")

    print("\n" + "="*70)


def main():
    """Run all demonstrations"""
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  🖨️  PRINT EXPERT AGENT - INTELLIGENT COSTING SYSTEM  🖨️  ".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)

    print("\n🎯 This demo shows how the Print Expert Agent analyzes jobs")
    print("   like a professional print production expert would.\n")

    input("Press Enter to start demonstrations...")

    # Run all demos
    demo_business_cards()
    input("\n⏸️  Press Enter for next demo...")

    demo_packaging_box()
    input("\n⏸️  Press Enter for next demo...")

    demo_flyer_comparison()
    input("\n⏸️  Press Enter for next demo...")

    demo_label_production()
    input("\n⏸️  Press Enter for next demo...")

    demo_large_poster()
    input("\n⏸️  Press Enter for next demo...")

    demo_small_run_warning()
    input("\n⏸️  Press Enter for next demo...")

    demo_material_comparison()
    input("\n⏸️  Press Enter to see key features...")

    show_key_features()

    print("\n" + "="*70)
    print("✅ DEMONSTRATIONS COMPLETE!")
    print("="*70)
    print("\n🚀 Ready to try it yourself?")
    print("   Run: python3 print_expert_agent.py")
    print("\n💡 Or use it programmatically in your own scripts!")
    print("   from print_expert_agent import PrintExpertAgent\n")


if __name__ == '__main__':
    main()
