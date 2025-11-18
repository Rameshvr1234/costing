#!/usr/bin/env python3
"""Run expert agent demo without interactive prompts"""

from print_expert_agent import PrintExpertAgent, JobSpecification, JobType, FinishType

print("\n" + "="*70)
print("🖨️  PRINT EXPERT AGENT - LIVE DEMONSTRATION")
print("="*70)

agent = PrintExpertAgent()

# Demo 1: Business Cards
print("\n" + "█"*70)
print("DEMO 1: BUSINESS CARD ANALYSIS")
print("█"*70)

job1 = JobSpecification(
    job_type=JobType.BUSINESS_CARD,
    final_size_width=3.5,
    final_size_height=2.0,
    quantity=1000,
    finish=FinishType.MATTE_LAMINATION,
    die_cutting=True
)

print("\n📞 Customer Request:")
print("   '1,000 business cards, 3.5\" × 2\"'")
print("   'Matte lamination with rounded corners'\n")

analysis1 = agent.analyze_job(job1)

# Demo 2: Packaging Box
print("\n" + "█"*70)
print("DEMO 2: PACKAGING BOX WITH DIE CUTTING")
print("█"*70)

job2 = JobSpecification(
    job_type=JobType.BOX,
    final_size_width=8.0,
    final_size_height=6.0,
    quantity=2500,
    finish=FinishType.GLOSS_LAMINATION,
    die_cutting=True
)

print("\n📞 Customer Request:")
print(f"   '{job2.quantity} product boxes, 8\" × 6\"'")
print("   'Gloss lamination with die cut'\n")

analysis2 = agent.analyze_job(job2)

# Demo 3: Finish Comparison
print("\n" + "█"*70)
print("DEMO 3: FLYER - FINISH COMPARISON")
print("█"*70)

job3 = JobSpecification(
    job_type=JobType.FLYER,
    final_size_width=5.83,
    final_size_height=8.27,
    quantity=3000,
    finish=FinishType.NO_LAMINATION
)

print("\n📞 Customer Request:")
print("   '3,000 A5 flyers'")
print("   'Should I laminate them or not?'\n")

agent.compare_finishing_options(job3)

# Demo 4: Quantity Optimization
print("\n" + "█"*70)
print("DEMO 4: QUANTITY OPTIMIZATION")
print("█"*70)

job4 = JobSpecification(
    job_type=JobType.LABEL,
    final_size_width=4.0,
    final_size_height=3.0,
    quantity=800,
    die_cutting=True
)

print("\n📞 Customer Request:")
print("   '800 product labels, 4\" × 3\" with die cut'")
print("   'Is 800 a good quantity?'\n")

agent.optimize_quantity(job4)

print("\n" + "="*70)
print("✅ DEMONSTRATION COMPLETE!")
print("="*70)
print("\n💡 The Print Expert Agent provides:")
print("   • Automatic imposition calculations")
print("   • Material recommendations")
print("   • Cost optimization strategies")
print("   • Professional production advice")
print("   • Alternative analysis")
print("\n🚀 Try it yourself: python3 print_expert_agent.py\n")
