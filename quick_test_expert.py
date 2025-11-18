#!/usr/bin/env python3
"""Quick test of the print expert agent"""

from print_expert_agent import PrintExpertAgent, JobSpecification, JobType, FinishType

# Test business card analysis
agent = PrintExpertAgent()

job_spec = JobSpecification(
    job_type=JobType.BUSINESS_CARD,
    final_size_width=3.5,
    final_size_height=2.0,
    quantity=1000,
    finish=FinishType.MATTE_LAMINATION,
    die_cutting=True
)

print("Testing Print Expert Agent with Business Card job...")
analysis = agent.analyze_job(job_spec)
print("\n✅ Test completed successfully!")
