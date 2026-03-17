"""Main script for Supplier Management"""
import sys, os
sys.path.append(os.path.dirname(__file__))
from src.supplier_scorer import SupplierScorer
from src.rfq_automation import RFQAutomation

def main():
    print("=" * 80)
    print("AI-POWERED SUPPLIER MANAGEMENT & PROCUREMENT AUTOMATION")
    print("=" * 80)

    print("\n[1/2] Scoring suppliers...")
    scorer = SupplierScorer()
    score = scorer.calculate_score(otd_rate=95, quality=90, price_competitiveness=85)
    print(f"Supplier score: {score}/100")

    print("\n[2/2] Generating RFQ...")
    rfq_gen = RFQAutomation()
    rfq = rfq_gen.generate_rfq("Steel Pipes", 1000, "Grade A, 2-inch diameter")
    print(rfq)

    print("=" * 80)

if __name__ == "__main__":
    main()
