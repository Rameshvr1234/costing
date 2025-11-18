#!/usr/bin/env python3
"""Showcase key expert features with real-world scenarios"""

from print_expert_agent import PrintExpertAgent, JobSpecification, JobType, FinishType

print("\n" + "="*70)
print("🎯 PRINT EXPERT AGENT - KEY FEATURES SHOWCASE")
print("="*70)

agent = PrintExpertAgent()

# Scenario 1: Show how expert optimizes quantity
print("\n" + "▸"*70)
print("SCENARIO 1: Small Run Warning + Quantity Optimization")
print("▸"*70)

print("\n👤 Customer: 'I need 120 business cards'")

job_small = JobSpecification(
    job_type=JobType.BUSINESS_CARD,
    final_size_width=3.5,
    final_size_height=2.0,
    quantity=120,
    finish=FinishType.MATTE_LAMINATION,
    die_cutting=True
)

print("\n🤖 Expert Agent analyzing...\n")
agent.analyze_job(job_small)

# Scenario 2: Material comparison for same job
print("\n" + "▸"*70)
print("SCENARIO 2: Intelligent Material Selection")
print("▸"*70)

print("\n👤 Customer: 'Need boxes but not sure what material to use'")

job_box = JobSpecification(
    job_type=JobType.BOX,
    final_size_width=10.0,
    final_size_height=8.0,
    quantity=1500,
    finish=FinishType.MATTE_LAMINATION,
    die_cutting=True
)

print("\n🤖 Expert Agent comparing all suitable materials...\n")
analysis = agent.analyze_job(job_box)

# Scenario 3: Imposition magic
print("\n" + "▸"*70)
print("SCENARIO 3: Imposition Intelligence (Tests Both Orientations)")
print("▸"*70)

print("\n👤 Customer: 'Custom size labels: 5\" × 7\"'")
print("💭 Agent thinks: 'Let me test portrait vs landscape layout...'")

job_custom = JobSpecification(
    job_type=JobType.LABEL,
    final_size_width=5.0,
    final_size_height=7.0,
    quantity=1000,
    die_cutting=True
)

print("\n🤖 Expert Agent calculating optimal imposition...\n")
agent.analyze_job(job_custom)

# Scenario 4: Large run with bulk tip
print("\n" + "▸"*70)
print("SCENARIO 4: Large Run - Bulk Discount Suggestion")
print("▸"*70)

print("\n👤 Customer: '8,000 flyers for a big campaign'")

job_large = JobSpecification(
    job_type=JobType.FLYER,
    final_size_width=8.27,
    final_size_height=11.69,
    quantity=8000
)

print("\n🤖 Expert Agent analyzing...\n")
agent.analyze_job(job_large)

# Summary
print("\n" + "="*70)
print("🎓 WHAT MAKES THE EXPERT AGENT SMART?")
print("="*70)

features = [
    ("🧮 Imposition Magic", "Tests both orientations, maximizes pieces per sheet automatically"),
    ("📊 Spoilage Science", "Adds 5% for small runs, 1% for large - industry standard"),
    ("🎯 Material Genius", "Knows which GSM for each job type, tests all options"),
    ("💰 Cost Optimizer", "Finds quantity break points (multiples of 1000 save money)"),
    ("⚠️ Professional Warnings", "Alerts about setup costs, inefficiencies, issues"),
    ("💡 Expert Tips", "Suggests lamination, die cutting, bulk discounts"),
    ("📈 Alternatives", "Shows other materials with utilization comparison"),
    ("🔍 Utilization", "Calculates wastage %, helps you save material"),
]

for i, (feature, description) in enumerate(features, 1):
    print(f"\n{i}. {feature}")
    print(f"   {description}")

print("\n" + "="*70)
print("✨ REAL-WORLD VALUE")
print("="*70)

print("""
Before Expert Agent:
❌ Manual imposition calculation (error-prone)
❌ Guess which material is best
❌ Miss quantity optimization opportunities
❌ No visibility into sheet utilization
❌ Forget spoilage allowance
❌ Time-consuming quote process

With Expert Agent:
✅ Instant accurate imposition (both orientations tested)
✅ Recommended material with reasoning
✅ Automatic quantity optimization suggestions
✅ See exactly how much material is wasted
✅ Professional spoilage built-in
✅ 30-second expert-level quotes
""")

print("\n" + "="*70)
print("🚀 START USING IT NOW!")
print("="*70)
print("""
Interactive Mode:
  python3 print_expert_agent.py

API Mode:
  from print_expert_agent import PrintExpertAgent
  agent = PrintExpertAgent()
  analysis = agent.analyze_job(your_job_spec)

See full documentation: EXPERT_AGENT_GUIDE.md
""")
