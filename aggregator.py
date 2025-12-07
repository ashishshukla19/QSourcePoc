import pandas as pd
import os

class DataAggregator:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.inventory_df = None
        self.sales_df = None
        self.kpi_df = None

    def load_data(self):
        """Loads data from CSV files."""
        try:
            self.inventory_df = pd.read_csv(os.path.join(self.data_dir, "vehicle_inventory.csv"))
            self.sales_df = pd.read_csv(os.path.join(self.data_dir, "sales_transactions.csv"))
            self.kpi_df = pd.read_csv(os.path.join(self.data_dir, "dealer_kpis.csv"))
            return True
        except FileNotFoundError as e:
            print(f"Error loading data: {e}")
            return False

    def get_sales_performance(self):
        """Aggregates sales performance by Region and Dealer."""
        # Merge Sales with Inventory to get Cost
        merged_sales = pd.merge(self.sales_df, self.inventory_df[['VIN', 'Cost', 'Model']], on='VIN', how='left')
        
        # Calculate Realized Margin
        merged_sales['Profit'] = merged_sales['SalePrice'] - merged_sales['Cost']
        merged_sales['Margin'] = merged_sales['Profit'] / merged_sales['SalePrice']

        # Aggregate by Region
        regional_perf = merged_sales.groupby('Region').agg({
            'SalePrice': 'sum',
            'Profit': 'sum',
            'TransactionID': 'count'
        }).rename(columns={'SalePrice': 'TotalRevenue', 'TransactionID': 'UnitsSold'})
        
        regional_perf['AvgMargin'] = regional_perf['Profit'] / regional_perf['TotalRevenue']
        
        return regional_perf, merged_sales

    def get_kpi_analysis(self, sales_data):
        """Compares actual sales against Dealer KPIs."""
        # Aggregate Sales by Dealer
        dealer_sales = sales_data.groupby('DealerID').agg({
            'SalePrice': 'sum',
            'Profit': 'sum'
        }).rename(columns={'SalePrice': 'ActualRevenue'}).reset_index()

        # Merge with Targets
        kpi_comparison = pd.merge(self.kpi_df, dealer_sales, on='DealerID', how='left')
        kpi_comparison['ActualRevenue'] = kpi_comparison['ActualRevenue'].fillna(0)
        
        # Calculate Variance
        kpi_comparison['RevenueVariance'] = kpi_comparison['ActualRevenue'] - kpi_comparison['TargetRevenue']
        kpi_comparison['Status'] = kpi_comparison.apply(
            lambda x: "On Track" if x['RevenueVariance'] >= 0 else "Below Target", axis=1
        )
        
        return kpi_comparison

    def generate_ai_insights(self, regional_perf, kpi_vs_actual):
        """Simulates AI generation of business insights."""
        insights = []

        # Margin Insights
        low_margin_regions = regional_perf[regional_perf['AvgMargin'] < 0.10]
        for region in low_margin_regions.index:
            insights.append(f"[WARNING] Margin in {region} region is below 10%. Recommend checking discounting levels.")

        # Performance Insights
        top_region = regional_perf['TotalRevenue'].idxmax()
        insights.append(f"[SUCCESS] {top_region} is the top-performing region by revenue.")

        # Dealer Insights
        underperforming = kpi_vs_actual[kpi_vs_actual['Status'] == "Below Target"]
        if not underperforming.empty:
            names = ", ".join(underperforming['DealerName'].tolist())
            insights.append(f"[ALERT] The following dealers are missing revenue targets: {names}. Investigate inventory mix or lead flow.")

        return insights
