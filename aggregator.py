import pandas as pd
import logging
from typing import Tuple, List, Optional
from config import DATA_FILE, REQUIRED_COLUMNS, THRESHOLDS

logger = logging.getLogger("Aggregator")

class DataAggregator:
    def __init__(self):
        self.df: Optional[pd.DataFrame] = None

    def load_data(self) -> bool:
        """Loads the master enterprise dataset with schema validation."""
        try:
            if not DATA_FILE.exists():
                logger.error(f"Data file not found at: {DATA_FILE}")
                return False
            
            self.df = pd.read_csv(DATA_FILE)
            
            # Simple Schema Validation
            missing_cols = [col for col in REQUIRED_COLUMNS if col not in self.df.columns]
            if missing_cols:
                logger.error(f"Data schema mismatch! Missing columns: {missing_cols}")
                return False

            logger.info("Data loaded successfully.")
            return True
        except Exception as e:
            logger.exception(f"Failed to load data: {e}")
            return False

    def get_executive_metrics(self) -> dict:
        """Calculates high-level executive KPIs."""
        if self.df is None:
            return {}

        total_revenue = self.df['Revenue'].sum()
        avg_margin = self.df['MarginPercent'].mean()
        total_units = len(self.df[self.df['InventoryStatus'] == 'Sold'])
        
        # Risk Analysis
        low_margin_count = len(self.df[self.df['MarginPercent'] < THRESHOLDS.get('MARGIN_WARNING_THRESHOLD', 0.10)])
        sla_misses = len(self.df[self.df['SLACompliancePercent'] < 90.0]) # Example local threshold
        
        return {
            "TotalRevenue": total_revenue,
            "AvgMargin": avg_margin,
            "UnitsSold": total_units,
            "LowMarginDeals": low_margin_count,
            "SLAMisses": sla_misses
        }

    def get_regional_summary(self) -> pd.DataFrame:
        """Aggregates performance by region."""
        if self.df is None:
            return pd.DataFrame()

        return self.df.groupby("Region").agg({
            "Revenue": "sum",
            "MarginPercent": "mean",
            "SLACompliancePercent": "mean",
            "InventoryStatus": lambda x: (x == "Available").sum()
        }).rename(columns={"InventoryStatus": "StockCount"})

    def get_anomalies(self) -> pd.DataFrame:
        """Returns rows flagged as anomalies."""
        if self.df is None:
            return pd.DataFrame()
            
        return self.df[self.df["AnomalyFlags"] != "None"]
