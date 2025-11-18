# Print Expert Agent - Intelligent Costing System

## Overview

The Print Expert Agent is an AI-powered system that analyzes print jobs like a professional print production expert. It goes beyond simple calculations to provide intelligent recommendations, optimization strategies, and industry best practices.

## Key Features

### 🧮 Intelligent Imposition Analysis
- Automatically calculates how many pieces fit on a sheet
- Tests both orientations (portrait and landscape) to find optimal layout
- Accounts for bleed and gripper margins
- Maximizes sheet utilization to reduce waste

### 📊 Spoilage Management
Smart spoilage allowances based on industry standards:
- 5% for runs under 500
- 4% for 501-1,000
- 3% for 1,001-2,500
- 2% for 2,501-5,000
- 1% for 5,000+

### 🎯 Material Recommendation Engine
- Suggests optimal materials based on job type
- Considers GSM requirements:
  - Business Cards / Packaging: 300-400 GSM
  - Flyers / Brochures: 170-250 GSM
  - Posters: 170-300 GSM
- Analyzes sheet utilization across all suitable materials
- Provides alternatives with cost comparison

### 💰 Cost Optimization
- Identifies quantity break points (multiples of 1000)
- Calculates savings from ordering slightly more
- Shows per-unit cost at different quantities
- Helps customers make informed decisions

### ✨ Finishing Intelligence
- Knows typical finishing for each job type
- Compares costs across finish options:
  - No lamination
  - Matte lamination
  - Gloss lamination
  - Die cutting
  - Combinations
- Shows incremental cost for premium options

### ⚠️ Expert Warnings & Tips
Provides context-aware advice:
- Warns about high setup costs on small runs
- Suggests bulk discounts for large orders
- Recommends finishing appropriate for job type
- Alerts to potential production issues

## Usage

### Interactive Mode

```bash
python3 print_expert_agent.py
```

Menu options:
1. **Full Expert Analysis** - Complete job analysis with recommendations
2. **Quantity Optimization** - Find best quantity for pricing
3. **Finish Comparison** - Compare lamination and die options
4. **Quick Quotes** - Pre-configured common jobs
5. **Material Catalog** - View available materials
6. **Exit**

### Programmatic Usage

```python
from print_expert_agent import (
    PrintExpertAgent, JobSpecification, JobType, FinishType
)

# Initialize the agent
agent = PrintExpertAgent()

# Create job specification
job_spec = JobSpecification(
    job_type=JobType.BUSINESS_CARD,
    final_size_width=3.5,
    final_size_height=2.0,
    quantity=1000,
    finish=FinishType.MATTE_LAMINATION,
    die_cutting=True
)

# Get full expert analysis
analysis = agent.analyze_job(job_spec)

# Access results
print(f"Total Cost: ₹{analysis.total_cost:,.2f}")
print(f"Per Unit: ₹{analysis.cost_per_unit:.2f}")
print(f"Material: {analysis.recommendation.recommended_material}")
print(f"Layout: {analysis.imposition.layout}")
print(f"Utilization: {analysis.imposition.utilization_percent}%")
```

## Expert Analysis Example

### Business Card Job

**Customer Request:**
- 1,000 business cards
- 3.5" × 2" (standard size)
- Matte lamination
- Rounded corners (die cut)

**Expert Analysis:**

```
✅ RECOMMENDED MATERIAL: 350 GSM Art Board - Demy 23x36

💭 Expert Reasoning:
   • Job type 'business_card' typically uses 300-400 GSM
   • 350 GSM Art Board: 91.71% utilization (6 across × 15 down)

📐 IMPOSITION ANALYSIS:
   Sheet Size: 23.0" × 36.0"
   Layout: 6 across × 15 down
   Pieces per Sheet: 90
   Sheet Utilization: 91.71% (Wastage: 8.29%)
   Spoilage Allowance: 40 pieces
   Total Sheets Needed: 12

💰 COST CALCULATION:
   Board: ₹175.00
   Printing: ₹2,500.00
   Matte Lamination: ₹49.00
   Die Making & Cutting: ₹3,000.00

   Subtotal: ₹5,724.00
   GST (18%): ₹1,030.32
   TOTAL: ₹6,754.32
   Cost Per Unit: ₹6.75

📊 ALTERNATIVE MATERIALS:
   • 300 GSM Art Board: ₹3,127.00 (91.71% utilization)
   • 400 GSM Art Board: ₹3,189.42 (90.4% utilization)
```

## Demonstrations

Run the comprehensive demo:

```bash
python3 expert_demo.py
```

### Demo Scenarios

1. **Business Cards** - Shows imposition and quantity optimization
2. **Packaging Box** - Large format with die cutting
3. **Promotional Flyer** - Finish comparison analysis
4. **Product Labels** - Small quantity with warnings
5. **Large Poster** - Low utilization challenges
6. **Small Run** - Expert warnings about setup costs
7. **Material Comparison** - Side-by-side alternatives

## Job Types Supported

| Job Type | Typical GSM | Common Finishing |
|----------|-------------|------------------|
| Business Card | 300-400 | Lamination + Die |
| Box/Packaging | 300-400 | Lamination + Die |
| Flyer | 170-250 | None or Lamination |
| Brochure | 170-250 | None |
| Poster | 170-300 | None |
| Label | 170-250 | Die Cutting |
| Booklet | 170-250 | None |

## Finish Types

- **NO_LAMINATION** - Raw printed finish
- **MATTE_LAMINATION** - Matte laminate for premium feel
- **GLOSS_LAMINATION** - Glossy laminate for vibrant colors
- **SPOT_UV** - (Future feature)
- **EMBOSSING** - (Future feature)

## Calculation Formulas

### Imposition (Pieces per Sheet)

```
Usable Width = Sheet Width - Gripper Margin (0.5")
Usable Height = Sheet Height - Gripper Margin (0.5")

Piece Size = Final Size + (2 × Bleed)

Test Orientation 1:
  Across = floor(Usable Width / Piece Width)
  Down = floor(Usable Height / Piece Height)

Test Orientation 2:
  Across = floor(Usable Width / Piece Height)
  Down = floor(Usable Height / Piece Width)

Choose orientation with more pieces per sheet
```

### Sheet Utilization

```
Piece Area = Piece Width × Piece Height
Sheet Area = Sheet Width × Sheet Height
Used Area = Pieces per Sheet × Piece Area

Utilization % = (Used Area / Sheet Area) × 100
Wastage % = 100 - Utilization %
```

### Total Sheets Needed

```
Spoilage Rate = Based on quantity bracket
Spoilage Pieces = Quantity × Spoilage Rate
Total Pieces = Quantity + Spoilage Pieces

Sheets Needed = ceil(Total Pieces / Pieces per Sheet)
```

## API Reference

### PrintExpertAgent Class

#### `__init__(csv_file: str = 'GS_Final_Printing_Costing_System.csv')`
Initialize the expert agent with pricing data.

#### `analyze_job(job_spec: JobSpecification) -> CostAnalysis`
Complete expert analysis of a print job.

**Returns:** CostAnalysis object with:
- `job_spec` - Original job specification
- `imposition` - Imposition analysis
- `cost_breakdown` - Component costs
- `total_cost` - Final cost with GST
- `cost_per_unit` - Per-unit pricing
- `recommendation` - Expert recommendations

#### `optimize_quantity(job_spec: JobSpecification) -> Dict`
Analyze quantity break points for better pricing.

**Returns:** Dictionary with:
- `current_quantity` - Original quantity
- `current_cost_per_unit` - Current per-unit cost
- `alternatives` - List of better quantity options

#### `compare_finishing_options(job_spec: JobSpecification) -> Dict`
Compare costs across different finishing options.

**Returns:** List of finish options with costs

#### `recommend_material(job_spec: JobSpecification) -> ExpertRecommendation`
Get material recommendation with reasoning.

**Returns:** ExpertRecommendation with:
- `recommended_material` - Best material choice
- `reasoning` - List of reasons
- `warnings` - Important alerts
- `tips` - Professional advice
- `alternatives` - Other suitable materials

#### `calculate_imposition(job_spec: JobSpecification, material: Material) -> ImpositionAnalysis`
Calculate how pieces fit on sheets.

**Returns:** ImpositionAnalysis with:
- `pieces_per_sheet` - Number that fit
- `layout` - Layout pattern (e.g., "6 × 15")
- `utilization_percent` - Sheet usage efficiency
- `wastage_percent` - Wasted material
- `total_sheets` - Sheets needed including spoilage

### JobSpecification Class

```python
JobSpecification(
    job_type: JobType,           # Type of print job
    final_size_width: float,     # Width in inches
    final_size_height: float,    # Height in inches
    quantity: int,               # Number needed
    colors: str = "4+4",         # Color spec (CMYK)
    finish: FinishType = NO_LAMINATION,
    die_cutting: bool = False,
    bleed: float = 0.125        # Bleed in inches
)
```

## Real-World Examples

### Example 1: Business Card Optimization

**Scenario:** Customer needs "around 1,000" business cards

**Expert Analysis:**
```python
job_spec = JobSpecification(
    job_type=JobType.BUSINESS_CARD,
    final_size_width=3.5,
    final_size_height=2.0,
    quantity=900
)

# Agent analyzes and recommends 1,080 instead
# Why? 1,080 ÷ 90 per sheet = exactly 12 sheets
# No partial sheets = better pricing
```

### Example 2: Material Selection

**Scenario:** Customer wants packaging but unsure about material

**Expert Process:**
1. Identifies job needs 300-400 GSM
2. Tests all materials in range
3. Calculates utilization for each
4. Recommends material with best fit
5. Shows alternatives for comparison

### Example 3: Finish Decision

**Scenario:** Customer unsure about lamination

**Expert Analysis:**
```
No finishing:               ₹3,398.00
Matte lamination only:      ₹5,230.00  (+₹1,832)
Gloss lamination only:      ₹5,230.00  (+₹1,832)
Die cutting only:           ₹6,898.00  (+₹3,500)
Matte lam + die:           ₹8,730.00  (+₹5,332)
```

Customer can see exact cost impact and decide.

## Best Practices

### For Small Quantities (< 500)
- Agent warns about high setup costs
- Considers digital printing alternatives
- Suggests quantity optimization

### For Large Quantities (> 5,000)
- Agent recommends bulk discounts
- Analyzes multiple material options
- Optimizes for best utilization

### For Custom Sizes
- Agent tests both orientations
- Maximizes pieces per sheet
- May suggest size adjustments for better fit

### For Premium Jobs
- Recommends appropriate GSM
- Suggests finishing options
- Considers quality vs. cost

## Troubleshooting

### "Piece size too large for sheet"
- Job size doesn't fit on any available material
- Consider using larger sheets or splitting the job

### Low utilization percentage
- Many small pieces or odd sizes create wastage
- Agent will still provide best option
- Consider adjusting size slightly for better fit

### High per-unit cost
- Often due to small quantities
- Agent will suggest quantity optimization
- Setup costs (die, plates) spread over fewer units

## Integration

### With E-commerce
```python
def calculate_quote(product, quantity):
    agent = PrintExpertAgent()
    job_spec = create_job_spec(product, quantity)
    analysis = agent.analyze_job(job_spec)
    return {
        'price': analysis.total_cost,
        'per_unit': analysis.cost_per_unit,
        'delivery_sheets': analysis.imposition.total_sheets
    }
```

### With CRM
```python
def generate_quote_document(customer, job):
    agent = PrintExpertAgent()
    analysis = agent.analyze_job(job)

    return {
        'customer': customer,
        'quote': analysis.total_cost,
        'breakdown': analysis.cost_breakdown,
        'recommendations': analysis.recommendation.tips
    }
```

### With Production Planning
```python
def plan_production(orders):
    agent = PrintExpertAgent()

    for order in orders:
        analysis = agent.analyze_job(order.job_spec)

        schedule_sheets(analysis.imposition.total_sheets)
        allocate_material(analysis.recommendation.recommended_material)
        plan_finishing(order.finish, order.die_cutting)
```

## Future Enhancements

- [ ] Multi-language support
- [ ] Export quotes to PDF
- [ ] Database integration
- [ ] Real-time material inventory
- [ ] Production scheduling
- [ ] Customer quote history
- [ ] Volume discount tiers
- [ ] Rush order premiums
- [ ] Shipping cost calculation
- [ ] Digital vs offset recommendations

## Support

For issues or questions:
- Check the examples in `expert_demo.py`
- Review the base calculator in `costing_calculator.py`
- Test with `quick_test_expert.py`

## License

Internal use for GS Printing
