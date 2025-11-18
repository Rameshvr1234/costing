# GS Printing Costing Calculator

A Python-based cost calculation system for printing jobs based on material costs, printing rates, lamination, and die cutting.

## Features

- Load pricing parameters and material catalog from CSV
- Calculate board/material costs based on weight and GSM
- Calculate printing costs with slab-based pricing (first 1000 vs additional)
- Calculate lamination costs
- Calculate die making and cutting costs
- Automatic GST calculation
- Interactive CLI interface
- Programmatic API for custom integrations

## Installation

No external dependencies required - uses only Python standard library.

```bash
python3 costing_calculator.py
```

## Usage

### Interactive CLI

Run the script to access the interactive menu:

```bash
python3 costing_calculator.py
```

Menu options:
1. List all materials - View available materials with specifications
2. Show pricing parameters - Display all rates and pricing
3. Calculate job cost - Complete job calculation with all components
4. Quick board cost calculation - Calculate material cost only
5. Quick printing cost calculation - Calculate printing cost only
6. Exit

### Programmatic Usage

```python
from costing_calculator import CostingSystem

# Initialize the system
system = CostingSystem('GS_Final_Printing_Costing_System.csv')

# Calculate board cost
board_cost = system.calculate_board_cost(
    material_name='300 GSM Art Board - Demy 23x36',
    quantity=1000
)
print(f"Board cost: ₹{board_cost['board_cost']}")

# Calculate printing cost
printing_cost = system.calculate_printing_cost(quantity=2500)
print(f"Printing cost: ₹{printing_cost['printing_cost']}")

# Calculate lamination cost
lamination_cost = system.calculate_lamination_cost(
    width_inch=10,
    height_inch=12,
    quantity=1000
)
print(f"Lamination cost: ₹{lamination_cost['lamination_cost']}")

# Calculate complete job
complete_job = system.calculate_complete_job(
    material_name='300 GSM Art Board - Demy 23x36',
    quantity=2000,
    include_lamination=True,
    lamination_width=10,
    lamination_height=12,
    include_die=True,
    num_dies=2
)
print(f"Total cost: ₹{complete_job['total']}")
```

## Data Structure

### Pricing Parameters

- Board Rate: ₹78/kg
- Lamination: ₹0.7/100 sq.in
- Printing (First 1000): ₹2500
- Printing (Extra 1000): ₹500
- Die Making: ₹2500/die
- Die Cutting: ₹500/1000 copies
- GST: 18%
- Book Inside Print: ₹2500/signature
- Book Cover Print: ₹2500/cover

### Available Materials

1. **170 GSM Art/Maplitho - 25x36**
   - Category: Art/Maplitho
   - Size: 25" × 36" (900 sq.in)
   - GSM: 170

2. **350 GSM Art Board - Demy 23x36**
   - Category: Art Board
   - Size: 23" × 36" (828 sq.in)
   - GSM: 350

3. **300 GSM Art Board - Demy 23x36**
   - Category: Art Board
   - Size: 23" × 36" (828 sq.in)
   - GSM: 300

4. **400 GSM Art Board - Double Demy 28x40**
   - Category: Art Board
   - Size: 28" × 40" (1120 sq.in)
   - GSM: 400

5. **300 GSM SBS Board - Demy 23x36**
   - Category: SBS
   - Size: 23" × 36" (828 sq.in)
   - GSM: 300

6. **350 GSM Duplex Grey Back 23x36**
   - Category: Duplex
   - Size: 23" × 36" (828 sq.in)
   - GSM: 350

## Calculation Methods

### Board Cost Calculation

```
Weight (kg) = (Width × Height × GSM × Quantity) / 1,550,000
Board Cost = Weight × Board Rate per kg
```

### Printing Cost Calculation

- First 1000 impressions: ₹2500 (flat rate)
- Each additional 1000: ₹500
- Example: 3500 impressions = ₹2500 + (2.5 × ₹500) = ₹3750

### Lamination Cost Calculation

```
Total Area = Width × Height × Quantity
Units of 100 sq.in = Total Area / 100
Lamination Cost = Units × Rate per 100 sq.in
```

### Die Cost Calculation

```
Die Making Cost = Number of Dies × ₹2500
Die Cutting Cost = (Quantity / 1000) × ₹500
Total Die Cost = Die Making + Die Cutting
```

### GST Calculation

```
Subtotal = Sum of all components
GST Amount = Subtotal × 18%
Total = Subtotal + GST Amount
```

## Example Scenarios

### Scenario 1: Box Printing (2000 copies)

- Material: 300 GSM Art Board - Demy 23x36
- Quantity: 2000 sheets
- Lamination: 10" × 12" per piece
- Die: 1 die required

**Cost Breakdown:**
- Board Cost: ~₹1,800
- Printing Cost: ₹3,000 (1000 @ ₹2500 + 1000 @ ₹500)
- Lamination Cost: ~₹1,680
- Die Cost: ₹3,500 (Making ₹2,500 + Cutting ₹1,000)
- Subtotal: ~₹9,980
- GST (18%): ~₹1,796
- **Total: ~₹11,776**

### Scenario 2: Simple Flyer Printing (500 copies)

- Material: 170 GSM Art/Maplitho - 25x36
- Quantity: 500 sheets
- No lamination
- No die cutting

**Cost Breakdown:**
- Board Cost: ~₹380
- Printing Cost: ₹2,500
- Subtotal: ~₹2,880
- GST (18%): ~₹518
- **Total: ~₹3,398**

## API Reference

### CostingSystem Class

#### `__init__(csv_file: str)`
Initialize the costing system with a CSV file.

#### `calculate_board_cost(material_name: str, quantity: int) -> Dict`
Calculate the cost of board/material.

#### `calculate_printing_cost(quantity: int) -> Dict`
Calculate printing cost based on quantity.

#### `calculate_lamination_cost(width_inch: float, height_inch: float, quantity: int) -> Dict`
Calculate lamination cost for given dimensions and quantity.

#### `calculate_die_cost(num_dies: int, quantity: int) -> Dict`
Calculate die making and cutting costs.

#### `calculate_complete_job(...) -> Dict`
Calculate complete job cost with all optional components.

#### `list_materials()`
Print all available materials with specifications.

#### `print_pricing()`
Print all pricing parameters.

## License

Internal use for GS Printing
