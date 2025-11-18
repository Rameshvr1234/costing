#!/usr/bin/env python3
"""
GS Printing Costing Calculator
Processes pricing data from CSV and calculates printing costs
"""

import csv
from dataclasses import dataclass
from typing import Dict, List, Optional
import sys


@dataclass
class PricingParameters:
    """Stores all pricing parameters from the CSV"""
    board_rate_per_kg: float
    lamination_rate_per_100sqin: float
    printing_first_1000: float
    printing_extra_1000: float
    die_making_per_die: float
    die_cutting_per_1000: float
    gst_percent: float
    book_inside_print_rate: float
    book_cover_print_rate: float


@dataclass
class Material:
    """Represents a printing material"""
    name: str
    category: str
    width_inch: float
    height_inch: float
    gsm: int

    @property
    def area_sq_inch(self) -> float:
        """Calculate area in square inches"""
        return self.width_inch * self.height_inch

    @property
    def area_sq_feet(self) -> float:
        """Calculate area in square feet"""
        return self.area_sq_inch / 144


class CostingSystem:
    """Main class for handling printing cost calculations"""

    def __init__(self, csv_file: str):
        self.csv_file = csv_file
        self.pricing: Optional[PricingParameters] = None
        self.materials: Dict[str, Material] = {}
        self.load_data()

    def load_data(self):
        """Load pricing parameters and materials from CSV"""
        with open(self.csv_file, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            rows = list(reader)

        # Extract pricing parameters (rows 1-9, index 1-9)
        pricing_data = {}
        for row in rows[1:10]:
            if len(row) >= 2 and row[0] and row[1]:
                try:
                    pricing_data[row[0]] = float(row[1])
                except ValueError:
                    continue

        self.pricing = PricingParameters(
            board_rate_per_kg=pricing_data.get('Board Rate/kg', 78),
            lamination_rate_per_100sqin=pricing_data.get('Lamination rate per 100 sq.in', 0.7),
            printing_first_1000=pricing_data.get('Printing first 1000 (Slab)', 2500),
            printing_extra_1000=pricing_data.get('Printing each extra 1000 (Slab)', 500),
            die_making_per_die=pricing_data.get('Die making per die', 2500),
            die_cutting_per_1000=pricing_data.get('Die cutting per 1000', 500),
            gst_percent=pricing_data.get('GST %', 18),
            book_inside_print_rate=pricing_data.get('Book Inside Print Rate per Signature', 2500),
            book_cover_print_rate=pricing_data.get('Book Cover Print Rate', 2500)
        )

        # Extract materials (rows 12 onwards, index 12+)
        for row in rows[12:]:
            if len(row) >= 5 and row[0] and row[1]:
                try:
                    material = Material(
                        name=row[0],
                        category=row[1],
                        width_inch=float(row[2]),
                        height_inch=float(row[3]),
                        gsm=int(row[4])
                    )
                    self.materials[material.name] = material
                except (ValueError, IndexError):
                    continue

    def calculate_board_cost(self, material_name: str, quantity: int) -> Dict:
        """
        Calculate board/material cost

        Args:
            material_name: Name of the material from catalog
            quantity: Number of sheets needed

        Returns:
            Dictionary with cost breakdown
        """
        if material_name not in self.materials:
            raise ValueError(f"Material '{material_name}' not found in catalog")

        material = self.materials[material_name]

        # Calculate weight: (width * height * GSM * quantity) / (1550 * 1000)
        # 1550 is conversion factor for inches to meters and GSM to kg
        weight_kg = (material.width_inch * material.height_inch * material.gsm * quantity) / 1550000

        board_cost = weight_kg * self.pricing.board_rate_per_kg

        return {
            'material': material.name,
            'quantity': quantity,
            'weight_kg': round(weight_kg, 3),
            'rate_per_kg': self.pricing.board_rate_per_kg,
            'board_cost': round(board_cost, 2)
        }

    def calculate_printing_cost(self, quantity: int) -> Dict:
        """
        Calculate printing cost based on slab rates

        Args:
            quantity: Number of impressions/copies

        Returns:
            Dictionary with printing cost breakdown
        """
        if quantity <= 1000:
            printing_cost = self.pricing.printing_first_1000
            breakdown = f"First {quantity} impressions @ ₹{self.pricing.printing_first_1000}"
        else:
            extra_thousands = (quantity - 1000) / 1000
            printing_cost = self.pricing.printing_first_1000 + (extra_thousands * self.pricing.printing_extra_1000)
            breakdown = f"First 1000 @ ₹{self.pricing.printing_first_1000} + {extra_thousands:.1f} extra @ ₹{self.pricing.printing_extra_1000} each"

        return {
            'quantity': quantity,
            'printing_cost': round(printing_cost, 2),
            'breakdown': breakdown
        }

    def calculate_lamination_cost(self, width_inch: float, height_inch: float, quantity: int) -> Dict:
        """
        Calculate lamination cost

        Args:
            width_inch: Width in inches
            height_inch: Height in inches
            quantity: Number of pieces to laminate

        Returns:
            Dictionary with lamination cost breakdown
        """
        area_per_piece = width_inch * height_inch
        total_area = area_per_piece * quantity
        total_100_sqin_units = total_area / 100

        lamination_cost = total_100_sqin_units * self.pricing.lamination_rate_per_100sqin

        return {
            'width_inch': width_inch,
            'height_inch': height_inch,
            'quantity': quantity,
            'total_area_sqin': round(total_area, 2),
            'rate_per_100sqin': self.pricing.lamination_rate_per_100sqin,
            'lamination_cost': round(lamination_cost, 2)
        }

    def calculate_die_cost(self, num_dies: int, quantity: int) -> Dict:
        """
        Calculate die making and cutting cost

        Args:
            num_dies: Number of dies needed
            quantity: Number of copies to cut

        Returns:
            Dictionary with die cost breakdown
        """
        die_making_cost = num_dies * self.pricing.die_making_per_die
        die_cutting_cost = (quantity / 1000) * self.pricing.die_cutting_per_1000
        total_die_cost = die_making_cost + die_cutting_cost

        return {
            'num_dies': num_dies,
            'quantity': quantity,
            'die_making_cost': round(die_making_cost, 2),
            'die_cutting_cost': round(die_cutting_cost, 2),
            'total_die_cost': round(total_die_cost, 2)
        }

    def calculate_total_cost(self, components: Dict) -> Dict:
        """
        Calculate total cost with GST

        Args:
            components: Dictionary with cost components

        Returns:
            Dictionary with total cost breakdown including GST
        """
        subtotal = sum(components.values())
        gst_amount = subtotal * (self.pricing.gst_percent / 100)
        total = subtotal + gst_amount

        return {
            'subtotal': round(subtotal, 2),
            'gst_percent': self.pricing.gst_percent,
            'gst_amount': round(gst_amount, 2),
            'total': round(total, 2),
            'components': components
        }

    def calculate_complete_job(self, material_name: str, quantity: int,
                              include_lamination: bool = False,
                              lamination_width: float = 0, lamination_height: float = 0,
                              include_die: bool = False, num_dies: int = 0) -> Dict:
        """
        Calculate complete job cost with all components

        Args:
            material_name: Material to use
            quantity: Number of copies
            include_lamination: Whether to include lamination
            lamination_width: Width for lamination (if applicable)
            lamination_height: Height for lamination (if applicable)
            include_die: Whether to include die making/cutting
            num_dies: Number of dies (if applicable)

        Returns:
            Complete cost breakdown
        """
        components = {}

        # Board cost
        board_calc = self.calculate_board_cost(material_name, quantity)
        components['board_cost'] = board_calc['board_cost']

        # Printing cost
        printing_calc = self.calculate_printing_cost(quantity)
        components['printing_cost'] = printing_calc['printing_cost']

        # Lamination cost
        if include_lamination and lamination_width > 0 and lamination_height > 0:
            lamination_calc = self.calculate_lamination_cost(lamination_width, lamination_height, quantity)
            components['lamination_cost'] = lamination_calc['lamination_cost']

        # Die cost
        if include_die and num_dies > 0:
            die_calc = self.calculate_die_cost(num_dies, quantity)
            components['die_cost'] = die_calc['total_die_cost']

        # Total with GST
        total_calc = self.calculate_total_cost(components)

        return {
            'job_details': {
                'material': material_name,
                'quantity': quantity
            },
            'cost_breakdown': components,
            'subtotal': total_calc['subtotal'],
            'gst': total_calc['gst_amount'],
            'total': total_calc['total']
        }

    def list_materials(self):
        """Print all available materials"""
        print("\n=== Available Materials ===\n")
        for name, material in self.materials.items():
            print(f"{name}")
            print(f"  Category: {material.category}")
            print(f"  Size: {material.width_inch}\" × {material.height_inch}\" ({material.area_sq_inch} sq.in)")
            print(f"  GSM: {material.gsm}")
            print()

    def print_pricing(self):
        """Print all pricing parameters"""
        print("\n=== Pricing Parameters ===\n")
        print(f"Board Rate: ₹{self.pricing.board_rate_per_kg}/kg")
        print(f"Lamination: ₹{self.pricing.lamination_rate_per_100sqin}/100 sq.in")
        print(f"Printing (First 1000): ₹{self.pricing.printing_first_1000}")
        print(f"Printing (Extra 1000): ₹{self.pricing.printing_extra_1000}")
        print(f"Die Making: ₹{self.pricing.die_making_per_die}/die")
        print(f"Die Cutting: ₹{self.pricing.die_cutting_per_1000}/1000 copies")
        print(f"GST: {self.pricing.gst_percent}%")
        print(f"Book Inside Print: ₹{self.pricing.book_inside_print_rate}/signature")
        print(f"Book Cover Print: ₹{self.pricing.book_cover_print_rate}/cover")
        print()


def main():
    """Main CLI interface"""
    csv_file = 'GS_Final_Printing_Costing_System.csv'

    try:
        system = CostingSystem(csv_file)
    except FileNotFoundError:
        print(f"Error: Could not find {csv_file}")
        sys.exit(1)

    print("=" * 60)
    print("GS Printing Costing Calculator")
    print("=" * 60)

    while True:
        print("\nOptions:")
        print("1. List all materials")
        print("2. Show pricing parameters")
        print("3. Calculate job cost")
        print("4. Quick board cost calculation")
        print("5. Quick printing cost calculation")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == '1':
            system.list_materials()

        elif choice == '2':
            system.print_pricing()

        elif choice == '3':
            print("\n=== Job Cost Calculator ===\n")
            system.list_materials()

            material = input("Enter material name (copy from above): ").strip()
            if material not in system.materials:
                print("Error: Material not found!")
                continue

            try:
                quantity = int(input("Enter quantity (number of sheets): "))

                laminate = input("Include lamination? (y/n): ").strip().lower() == 'y'
                lam_width, lam_height = 0, 0
                if laminate:
                    lam_width = float(input("Lamination width (inches): "))
                    lam_height = float(input("Lamination height (inches): "))

                die = input("Include die making/cutting? (y/n): ").strip().lower() == 'y'
                num_dies = 0
                if die:
                    num_dies = int(input("Number of dies: "))

                result = system.calculate_complete_job(
                    material, quantity, laminate, lam_width, lam_height, die, num_dies
                )

                print("\n" + "=" * 60)
                print("COST BREAKDOWN")
                print("=" * 60)
                print(f"\nMaterial: {result['job_details']['material']}")
                print(f"Quantity: {result['job_details']['quantity']} sheets\n")

                for component, cost in result['cost_breakdown'].items():
                    print(f"{component.replace('_', ' ').title()}: ₹{cost:,.2f}")

                print(f"\n{'-' * 60}")
                print(f"Subtotal: ₹{result['subtotal']:,.2f}")
                print(f"GST ({system.pricing.gst_percent}%): ₹{result['gst']:,.2f}")
                print(f"{'=' * 60}")
                print(f"TOTAL: ₹{result['total']:,.2f}")
                print(f"{'=' * 60}\n")

            except ValueError as e:
                print(f"Error: Invalid input - {e}")

        elif choice == '4':
            system.list_materials()
            material = input("\nEnter material name: ").strip()
            if material not in system.materials:
                print("Error: Material not found!")
                continue

            try:
                quantity = int(input("Enter quantity (sheets): "))
                result = system.calculate_board_cost(material, quantity)

                print(f"\nBoard Cost Calculation:")
                print(f"Material: {result['material']}")
                print(f"Quantity: {result['quantity']} sheets")
                print(f"Weight: {result['weight_kg']} kg")
                print(f"Rate: ₹{result['rate_per_kg']}/kg")
                print(f"Total Board Cost: ₹{result['board_cost']:,.2f}\n")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '5':
            try:
                quantity = int(input("Enter quantity (impressions): "))
                result = system.calculate_printing_cost(quantity)

                print(f"\nPrinting Cost Calculation:")
                print(f"Quantity: {result['quantity']} impressions")
                print(f"Breakdown: {result['breakdown']}")
                print(f"Total Printing Cost: ₹{result['printing_cost']:,.2f}\n")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '6':
            print("\nThank you for using GS Printing Costing Calculator!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == '__main__':
    main()
