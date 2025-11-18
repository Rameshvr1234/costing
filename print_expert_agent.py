#!/usr/bin/env python3
"""
Print Expert Agent - Intelligent Costing System
Analyzes print jobs like a professional print expert with logical decision-making
"""

import math
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional
from enum import Enum
from costing_calculator import CostingSystem, Material


class JobType(Enum):
    """Types of print jobs"""
    BOX = "box"
    FLYER = "flyer"
    BROCHURE = "brochure"
    BUSINESS_CARD = "business_card"
    LABEL = "label"
    POSTER = "poster"
    BOOKLET = "booklet"
    PACKAGING = "packaging"
    GENERAL = "general"


class FinishType(Enum):
    """Types of finishing"""
    MATTE_LAMINATION = "matte_lamination"
    GLOSS_LAMINATION = "gloss_lamination"
    NO_LAMINATION = "no_lamination"
    SPOT_UV = "spot_uv"
    EMBOSSING = "embossing"


@dataclass
class JobSpecification:
    """Complete job specification from customer"""
    job_type: JobType
    final_size_width: float  # inches
    final_size_height: float  # inches
    quantity: int
    colors: str = "4+4"  # e.g., "4+4" = CMYK both sides
    finish: FinishType = FinishType.NO_LAMINATION
    die_cutting: bool = False
    bleed: float = 0.125  # inches (standard bleed)

    @property
    def finished_size_with_bleed(self) -> Tuple[float, float]:
        """Returns size including bleed"""
        return (
            self.final_size_width + (2 * self.bleed),
            self.final_size_height + (2 * self.bleed)
        )


@dataclass
class ImpositionAnalysis:
    """Analysis of how pieces fit on sheets"""
    sheet_material: Material
    pieces_per_sheet: int
    sheets_needed: int
    layout: str  # e.g., "3 across × 4 down"
    utilization_percent: float
    wastage_percent: float
    spoilage_sheets: int
    total_sheets: int


@dataclass
class ExpertRecommendation:
    """Expert recommendation with reasoning"""
    recommended_material: str
    reasoning: List[str]
    warnings: List[str]
    tips: List[str]
    alternatives: List[Dict]


@dataclass
class CostAnalysis:
    """Complete cost analysis with expert insights"""
    job_spec: JobSpecification
    imposition: ImpositionAnalysis
    cost_breakdown: Dict
    total_cost: float
    cost_per_unit: float
    recommendation: ExpertRecommendation


class PrintExpertAgent:
    """
    Intelligent agent that analyzes print jobs like a professional print expert
    Considers imposition, wastage, material selection, and cost optimization
    """

    def __init__(self, csv_file: str = 'GS_Final_Printing_Costing_System.csv'):
        self.costing = CostingSystem(csv_file)

        # Expert knowledge: spoilage allowances by quantity
        self.spoilage_rates = {
            (0, 500): 0.05,      # 5% for small runs
            (501, 1000): 0.04,   # 4%
            (1001, 2500): 0.03,  # 3%
            (2501, 5000): 0.02,  # 2%
            (5001, float('inf')): 0.01  # 1% for large runs
        }

        # Expert knowledge: recommended GSM by job type
        self.gsm_recommendations = {
            JobType.BUSINESS_CARD: (300, 400),
            JobType.BOX: (300, 400),
            JobType.PACKAGING: (300, 400),
            JobType.FLYER: (170, 250),
            JobType.BROCHURE: (170, 250),
            JobType.POSTER: (170, 300),
            JobType.LABEL: (170, 250),
            JobType.BOOKLET: (170, 250),
            JobType.GENERAL: (170, 350)
        }

        # Expert knowledge: typical finishing by job type
        self.typical_finishing = {
            JobType.BUSINESS_CARD: (True, True),   # (lamination, die)
            JobType.BOX: (True, True),
            JobType.PACKAGING: (True, True),
            JobType.FLYER: (False, False),
            JobType.BROCHURE: (False, False),
            JobType.POSTER: (False, False),
            JobType.LABEL: (False, True),
            JobType.BOOKLET: (False, False),
            JobType.GENERAL: (False, False)
        }

    def calculate_spoilage(self, quantity: int) -> Tuple[int, float]:
        """
        Calculate spoilage allowance based on quantity
        Returns (spoilage_sheets, rate_used)
        """
        for (min_qty, max_qty), rate in self.spoilage_rates.items():
            if min_qty <= quantity <= max_qty:
                spoilage = math.ceil(quantity * rate)
                return spoilage, rate
        return 0, 0.0

    def calculate_imposition(self, job_spec: JobSpecification, material: Material) -> ImpositionAnalysis:
        """
        Calculate how many pieces fit on a sheet (imposition)
        Considers orientation, bleed, and gripper margins
        """
        piece_width, piece_height = job_spec.finished_size_with_bleed
        sheet_width = material.width_inch
        sheet_height = material.height_inch

        # Account for gripper margin (0.5 inch on one edge)
        gripper_margin = 0.5
        usable_width = sheet_width - gripper_margin
        usable_height = sheet_height - gripper_margin

        # Try both orientations
        # Orientation 1: piece as-is
        across_1 = int(usable_width / piece_width)
        down_1 = int(usable_height / piece_height)
        per_sheet_1 = across_1 * down_1

        # Orientation 2: piece rotated
        across_2 = int(usable_width / piece_height)
        down_2 = int(usable_height / piece_width)
        per_sheet_2 = across_2 * down_2

        # Choose best orientation
        if per_sheet_2 > per_sheet_1:
            pieces_per_sheet = per_sheet_2
            across, down = across_2, down_2
        else:
            pieces_per_sheet = per_sheet_1
            across, down = across_1, down_1

        if pieces_per_sheet == 0:
            raise ValueError(f"Piece size ({piece_width}×{piece_height}) too large for sheet ({sheet_width}×{sheet_height})")

        # Calculate sheets needed
        spoilage_pieces, spoilage_rate = self.calculate_spoilage(job_spec.quantity)
        total_pieces_needed = job_spec.quantity + spoilage_pieces
        sheets_needed = math.ceil(total_pieces_needed / pieces_per_sheet)

        # Calculate utilization
        piece_area = piece_width * piece_height
        sheet_area = sheet_width * sheet_height
        used_area = pieces_per_sheet * piece_area
        utilization = (used_area / sheet_area) * 100
        wastage = 100 - utilization

        return ImpositionAnalysis(
            sheet_material=material,
            pieces_per_sheet=pieces_per_sheet,
            sheets_needed=sheets_needed,
            layout=f"{across} across × {down} down",
            utilization_percent=round(utilization, 2),
            wastage_percent=round(wastage, 2),
            spoilage_sheets=spoilage_pieces,
            total_sheets=sheets_needed
        )

    def recommend_material(self, job_spec: JobSpecification) -> ExpertRecommendation:
        """
        Recommend best material based on job type and requirements
        Like a print expert would advise
        """
        reasoning = []
        warnings = []
        tips = []
        alternatives = []

        # Get recommended GSM range for job type
        min_gsm, max_gsm = self.gsm_recommendations.get(
            job_spec.job_type, (170, 350)
        )

        reasoning.append(f"Job type '{job_spec.job_type.value}' typically uses {min_gsm}-{max_gsm} GSM")

        # Filter suitable materials
        suitable_materials = []
        for name, material in self.costing.materials.items():
            if min_gsm <= material.gsm <= max_gsm:
                suitable_materials.append((name, material))

        if not suitable_materials:
            warnings.append("No exact match found, using closest available material")
            # Find closest
            all_materials = [(name, mat, abs(mat.gsm - min_gsm))
                           for name, mat in self.costing.materials.items()]
            all_materials.sort(key=lambda x: x[2])
            recommended = all_materials[0][0]
        else:
            # Choose material with best sheet size for this job
            best_score = 0
            recommended = suitable_materials[0][0]

            for name, material in suitable_materials:
                try:
                    imp = self.calculate_imposition(job_spec, material)
                    score = imp.utilization_percent

                    if score > best_score:
                        best_score = score
                        recommended = name
                        reasoning.append(f"{name}: {imp.utilization_percent}% utilization ({imp.layout})")
                except ValueError:
                    continue

        # Check if job needs typical finishing
        typical_lam, typical_die = self.typical_finishing.get(
            job_spec.job_type, (False, False)
        )

        if typical_lam and job_spec.finish == FinishType.NO_LAMINATION:
            tips.append(f"💡 Most {job_spec.job_type.value}s benefit from lamination for durability and premium feel")

        if typical_die and not job_spec.die_cutting:
            tips.append(f"💡 Consider die cutting for {job_spec.job_type.value}s to achieve custom shapes")

        # Quantity warnings
        if job_spec.quantity < 500:
            warnings.append("⚠️  Small quantity: setup costs will increase per-unit price")

        if job_spec.quantity > 5000:
            tips.append("💡 Large quantity: consider requesting bulk discount from supplier")

        # Generate alternatives
        for name, material in suitable_materials:
            if name != recommended:
                try:
                    imp = self.calculate_imposition(job_spec, material)
                    alternatives.append({
                        'material': name,
                        'gsm': material.gsm,
                        'utilization': imp.utilization_percent,
                        'reason': f"Alternative with {material.gsm} GSM"
                    })
                except ValueError:
                    continue

        return ExpertRecommendation(
            recommended_material=recommended,
            reasoning=reasoning,
            warnings=warnings,
            tips=tips,
            alternatives=alternatives[:3]  # Top 3 alternatives
        )

    def analyze_job(self, job_spec: JobSpecification) -> CostAnalysis:
        """
        Complete expert analysis of a print job
        Returns detailed cost analysis with recommendations
        """
        print(f"\n{'='*70}")
        print(f"🖨️  PRINT EXPERT ANALYSIS")
        print(f"{'='*70}\n")

        # Step 1: Material recommendation
        print("📋 Analyzing job requirements...")
        recommendation = self.recommend_material(job_spec)

        print(f"\n✅ RECOMMENDED MATERIAL: {recommendation.recommended_material}")
        print("\n💭 Expert Reasoning:")
        for reason in recommendation.reasoning:
            print(f"   • {reason}")

        if recommendation.warnings:
            print("\n⚠️  Warnings:")
            for warning in recommendation.warnings:
                print(f"   {warning}")

        if recommendation.tips:
            print("\n💡 Expert Tips:")
            for tip in recommendation.tips:
                print(f"   {tip}")

        # Step 2: Imposition analysis
        material = self.costing.materials[recommendation.recommended_material]
        imposition = self.calculate_imposition(job_spec, material)

        print(f"\n📐 IMPOSITION ANALYSIS:")
        print(f"   Sheet Size: {material.width_inch}\" × {material.height_inch}\"")
        print(f"   Piece Size: {job_spec.final_size_width}\" × {job_spec.final_size_height}\" (+ {job_spec.bleed}\" bleed)")
        print(f"   Layout: {imposition.layout}")
        print(f"   Pieces per Sheet: {imposition.pieces_per_sheet}")
        print(f"   Sheet Utilization: {imposition.utilization_percent}% (Wastage: {imposition.wastage_percent}%)")
        print(f"   Spoilage Allowance: {imposition.spoilage_sheets} pieces")
        print(f"   Total Sheets Needed: {imposition.total_sheets}")

        # Step 3: Cost calculation
        print(f"\n💰 COST CALCULATION:")

        cost_components = {}

        # Board cost
        board_calc = self.costing.calculate_board_cost(
            recommendation.recommended_material,
            imposition.total_sheets
        )
        cost_components['Board'] = board_calc['board_cost']
        print(f"   Board ({imposition.total_sheets} sheets × {material.gsm}gsm): ₹{board_calc['board_cost']:,.2f}")

        # Printing cost
        printing_calc = self.costing.calculate_printing_cost(imposition.total_sheets)
        cost_components['Printing'] = printing_calc['printing_cost']
        print(f"   Printing ({imposition.total_sheets} impressions): ₹{printing_calc['printing_cost']:,.2f}")

        # Lamination cost (if applicable)
        if job_spec.finish in [FinishType.MATTE_LAMINATION, FinishType.GLOSS_LAMINATION]:
            lam_calc = self.costing.calculate_lamination_cost(
                job_spec.final_size_width,
                job_spec.final_size_height,
                job_spec.quantity
            )
            cost_components['Lamination'] = lam_calc['lamination_cost']
            print(f"   {job_spec.finish.value.replace('_', ' ').title()}: ₹{lam_calc['lamination_cost']:,.2f}")

        # Die cutting cost (if applicable)
        if job_spec.die_cutting:
            # Estimate number of dies needed (typically 1 die per unique shape)
            num_dies = 1
            die_calc = self.costing.calculate_die_cost(num_dies, job_spec.quantity)
            cost_components['Die Cutting'] = die_calc['total_die_cost']
            print(f"   Die Making & Cutting: ₹{die_calc['total_die_cost']:,.2f}")

        # Total with GST
        total_calc = self.costing.calculate_total_cost(cost_components)

        print(f"\n   {'-'*65}")
        print(f"   Subtotal: ₹{total_calc['subtotal']:,.2f}")
        print(f"   GST ({self.costing.pricing.gst_percent}%): ₹{total_calc['gst_amount']:,.2f}")
        print(f"   {'-'*65}")
        print(f"   TOTAL COST: ₹{total_calc['total']:,.2f}")
        print(f"   Cost Per Unit: ₹{total_calc['total']/job_spec.quantity:.2f}")
        print(f"   {'-'*65}")

        # Alternative materials comparison
        if recommendation.alternatives:
            print(f"\n📊 ALTERNATIVE MATERIALS:")
            for alt in recommendation.alternatives:
                try:
                    alt_material = self.costing.materials[alt['material']]
                    alt_imp = self.calculate_imposition(job_spec, alt_material)
                    alt_board = self.costing.calculate_board_cost(alt['material'], alt_imp.total_sheets)
                    alt_print = self.costing.calculate_printing_cost(alt_imp.total_sheets)
                    alt_subtotal = alt_board['board_cost'] + alt_print['printing_cost']
                    alt_total = alt_subtotal * 1.18  # With GST

                    print(f"   • {alt['material']}: ₹{alt_total:,.2f} ({alt['utilization']}% utilization)")
                except:
                    continue

        print(f"\n{'='*70}\n")

        return CostAnalysis(
            job_spec=job_spec,
            imposition=imposition,
            cost_breakdown=cost_components,
            total_cost=total_calc['total'],
            cost_per_unit=total_calc['total']/job_spec.quantity,
            recommendation=recommendation
        )

    def optimize_quantity(self, job_spec: JobSpecification) -> Dict:
        """
        Analyze if adjusting quantity could save money (quantity breaks)
        """
        print(f"\n{'='*70}")
        print(f"📈 QUANTITY OPTIMIZATION ANALYSIS")
        print(f"{'='*70}\n")

        base_analysis = self.analyze_job(job_spec)
        base_cpu = base_analysis.cost_per_unit

        print(f"\n🔍 Checking quantity break points...\n")

        # Test nearby quantity break points
        test_quantities = []
        current_qty = job_spec.quantity

        # Test printing break points (multiples of 1000)
        if current_qty < 1000:
            test_quantities.append(1000)
        elif current_qty % 1000 != 0:
            test_quantities.append(math.ceil(current_qty / 1000) * 1000)

        # Test 10% more
        test_quantities.append(int(current_qty * 1.1))

        results = []
        for test_qty in test_quantities:
            test_spec = JobSpecification(
                job_type=job_spec.job_type,
                final_size_width=job_spec.final_size_width,
                final_size_height=job_spec.final_size_height,
                quantity=test_qty,
                colors=job_spec.colors,
                finish=job_spec.finish,
                die_cutting=job_spec.die_cutting,
                bleed=job_spec.bleed
            )

            # Quick calculation without full analysis
            rec = self.recommend_material(test_spec)
            material = self.costing.materials[rec.recommended_material]
            imp = self.calculate_imposition(test_spec, material)

            board = self.costing.calculate_board_cost(rec.recommended_material, imp.total_sheets)
            printing = self.costing.calculate_printing_cost(imp.total_sheets)

            subtotal = board['board_cost'] + printing['printing_cost']
            total = subtotal * 1.18
            cpu = total / test_qty

            savings_percent = ((base_cpu - cpu) / base_cpu) * 100

            if savings_percent > 0:
                results.append({
                    'quantity': test_qty,
                    'total': total,
                    'cost_per_unit': cpu,
                    'savings_percent': savings_percent
                })

        if results:
            print("💡 Better pricing available at these quantities:\n")
            for r in results:
                print(f"   Quantity {r['quantity']:,}: ₹{r['cost_per_unit']:.2f}/unit "
                      f"(saves {r['savings_percent']:.1f}% per unit, total: ₹{r['total']:,.2f})")
        else:
            print("✓ Current quantity already optimized for best pricing")

        print(f"\n{'='*70}\n")

        return {
            'current_quantity': current_qty,
            'current_cost_per_unit': base_cpu,
            'alternatives': results
        }

    def compare_finishing_options(self, job_spec: JobSpecification) -> Dict:
        """
        Compare costs with different finishing options
        """
        print(f"\n{'='*70}")
        print(f"✨ FINISHING OPTIONS COMPARISON")
        print(f"{'='*70}\n")

        options = [
            (FinishType.NO_LAMINATION, False, "No finishing"),
            (FinishType.MATTE_LAMINATION, False, "Matte lamination only"),
            (FinishType.GLOSS_LAMINATION, False, "Gloss lamination only"),
            (FinishType.NO_LAMINATION, True, "Die cutting only"),
            (FinishType.MATTE_LAMINATION, True, "Matte lamination + die cutting"),
        ]

        results = []

        for finish, die, description in options:
            test_spec = JobSpecification(
                job_type=job_spec.job_type,
                final_size_width=job_spec.final_size_width,
                final_size_height=job_spec.final_size_height,
                quantity=job_spec.quantity,
                colors=job_spec.colors,
                finish=finish,
                die_cutting=die,
                bleed=job_spec.bleed
            )

            rec = self.recommend_material(test_spec)
            material = self.costing.materials[rec.recommended_material]
            imp = self.calculate_imposition(test_spec, material)

            components = {}
            board = self.costing.calculate_board_cost(rec.recommended_material, imp.total_sheets)
            components['board'] = board['board_cost']

            printing = self.costing.calculate_printing_cost(imp.total_sheets)
            components['printing'] = printing['printing_cost']

            if finish in [FinishType.MATTE_LAMINATION, FinishType.GLOSS_LAMINATION]:
                lam = self.costing.calculate_lamination_cost(
                    job_spec.final_size_width,
                    job_spec.final_size_height,
                    job_spec.quantity
                )
                components['lamination'] = lam['lamination_cost']

            if die:
                die_cost = self.costing.calculate_die_cost(1, job_spec.quantity)
                components['die'] = die_cost['total_die_cost']

            subtotal = sum(components.values())
            total = subtotal * 1.18

            results.append({
                'description': description,
                'total': total,
                'components': components
            })

        # Sort by price
        results.sort(key=lambda x: x['total'])

        print(f"{'Option':<40} {'Total Cost':>15} {'Difference':>15}\n")
        print("-" * 70)

        base_cost = results[0]['total']
        for r in results:
            diff = r['total'] - base_cost
            diff_str = f"+₹{diff:,.2f}" if diff > 0 else "₹0.00"
            print(f"{r['description']:<40} ₹{r['total']:>13,.2f} {diff_str:>15}")

        print(f"\n{'='*70}\n")

        return results


def interactive_expert_mode():
    """Interactive mode with expert consultation"""
    agent = PrintExpertAgent()

    print("\n" + "="*70)
    print("🎯 PRINT EXPERT CONSULTATION SYSTEM")
    print("="*70)
    print("\nWelcome! I'm your AI print production expert.")
    print("I'll help you analyze jobs, optimize costs, and make professional recommendations.\n")

    while True:
        print("\n" + "="*70)
        print("What would you like to do?")
        print("="*70)
        print("1. 💼 Analyze a print job (full expert analysis)")
        print("2. 📊 Optimize quantity for best pricing")
        print("3. ✨ Compare finishing options")
        print("4. 🎨 Quick quote for common jobs")
        print("5. 📚 View material catalog")
        print("6. 🚪 Exit")

        choice = input("\nEnter choice (1-6): ").strip()

        if choice == '1':
            print("\n" + "="*70)
            print("📋 JOB SPECIFICATION")
            print("="*70)

            # Job type
            print("\nJob Types:")
            for i, jt in enumerate(JobType, 1):
                print(f"{i}. {jt.value}")

            job_type_idx = int(input("\nSelect job type (1-9): ")) - 1
            job_type = list(JobType)[job_type_idx]

            # Dimensions
            width = float(input("Final width (inches): "))
            height = float(input("Final height (inches): "))
            quantity = int(input("Quantity needed: "))

            # Finishing
            laminate = input("Add lamination? (y/n): ").lower() == 'y'
            finish = FinishType.MATTE_LAMINATION if laminate else FinishType.NO_LAMINATION

            die_cut = input("Die cutting needed? (y/n): ").lower() == 'y'

            # Create job spec
            job_spec = JobSpecification(
                job_type=job_type,
                final_size_width=width,
                final_size_height=height,
                quantity=quantity,
                finish=finish,
                die_cutting=die_cut
            )

            # Analyze
            analysis = agent.analyze_job(job_spec)

            # Ask if they want optimization
            optimize = input("\n🔍 Would you like to see quantity optimization? (y/n): ").lower()
            if optimize == 'y':
                agent.optimize_quantity(job_spec)

        elif choice == '2':
            print("\n📈 QUANTITY OPTIMIZATION")
            # Quick job spec
            width = float(input("Width (inches): "))
            height = float(input("Height (inches): "))
            quantity = int(input("Quantity: "))

            job_spec = JobSpecification(
                job_type=JobType.GENERAL,
                final_size_width=width,
                final_size_height=height,
                quantity=quantity
            )

            agent.optimize_quantity(job_spec)

        elif choice == '3':
            print("\n✨ FINISHING COMPARISON")
            width = float(input("Width (inches): "))
            height = float(input("Height (inches): "))
            quantity = int(input("Quantity: "))

            job_spec = JobSpecification(
                job_type=JobType.GENERAL,
                final_size_width=width,
                final_size_height=height,
                quantity=quantity
            )

            agent.compare_finishing_options(job_spec)

        elif choice == '4':
            print("\n🎨 QUICK QUOTES FOR COMMON JOBS\n")
            print("1. Business Cards (3.5\" × 2\", 300 GSM, laminated)")
            print("2. A4 Flyers (8.27\" × 11.69\", 170 GSM)")
            print("3. 4\" × 6\" Postcard (300 GSM)")
            print("4. Custom Box (6\" × 4\", 350 GSM, die cut)")

            quick_choice = input("\nSelect (1-4): ").strip()
            quantity = int(input("Quantity: "))

            if quick_choice == '1':
                job_spec = JobSpecification(
                    job_type=JobType.BUSINESS_CARD,
                    final_size_width=3.5,
                    final_size_height=2,
                    quantity=quantity,
                    finish=FinishType.MATTE_LAMINATION,
                    die_cutting=True
                )
            elif quick_choice == '2':
                job_spec = JobSpecification(
                    job_type=JobType.FLYER,
                    final_size_width=8.27,
                    final_size_height=11.69,
                    quantity=quantity
                )
            elif quick_choice == '3':
                job_spec = JobSpecification(
                    job_type=JobType.FLYER,
                    final_size_width=6,
                    final_size_height=4,
                    quantity=quantity
                )
            elif quick_choice == '4':
                job_spec = JobSpecification(
                    job_type=JobType.BOX,
                    final_size_width=6,
                    final_size_height=4,
                    quantity=quantity,
                    finish=FinishType.MATTE_LAMINATION,
                    die_cutting=True
                )
            else:
                continue

            agent.analyze_job(job_spec)

        elif choice == '5':
            agent.costing.list_materials()
            input("\nPress Enter to continue...")

        elif choice == '6':
            print("\n✨ Thank you for using Print Expert System!")
            print("Happy printing! 🖨️\n")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == '__main__':
    interactive_expert_mode()
