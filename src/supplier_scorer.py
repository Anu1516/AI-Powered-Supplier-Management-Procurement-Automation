"""AI-based Supplier Scoring"""
import pandas as pd

class SupplierScorer:
    def calculate_score(self, otd_rate, quality, price_competitiveness):
        """Calculate overall supplier score"""
        score = (otd_rate * 0.4) + (quality * 0.4) + (price_competitiveness * 0.2)
        return round(score, 2)

    def rank_suppliers(self, suppliers_df):
        """Rank suppliers by score"""
        suppliers_df['score'] = suppliers_df.apply(
            lambda row: self.calculate_score(
                row['otd_rate'], row['quality'], row['price_score']
            ), axis=1
        )
        return suppliers_df.sort_values('score', ascending=False)

if __name__ == "__main__":
    print("Supplier Scorer Module")
