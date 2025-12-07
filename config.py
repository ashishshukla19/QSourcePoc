import os
from pathlib import Path

# --- Paths ---
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "enterprise_data_master.csv"
REPORT_FILE = BASE_DIR / "weekly_executive_summary.md"

# --- Logging ---
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(message)s"

# --- Data Schema ---
REQUIRED_COLUMNS = [
    "VIN", "Make", "Model", "Year", "Trim", "Region", 
    "DealerID", "DealerName", "InventoryStatus", "DaysOnMarket",
    "MarketPrice", "SalePrice", "DiscountAmount", "AuctionStatus",
    "FinancingStatus", "LoanApprovalRate", "ServiceHistoryCount",
    "WarrantyClaims", "DealerPerformanceScore", "CustomerLeadSource",
    "LeadConversionRate", "CRMResponseTime", "SupportTicketVolume",
    "SLACompliancePercent", "PartsFailureRate", "TechnicianUtilization",
    "LogisticsDelays", "SupplyChainRiskScore", "ForecastAccuracy",
    "Revenue", "MarginPercent", "KPIVariance", "DataQualityScore",
    "AnomalyFlags"
]

# --- Business Logic Thresholds ---
THRESHOLDS = {
    "MARGIN_WARNING_THRESHOLD": 0.10,  # 10%
    "SLA_COMPLIANCE_TARGET": 95.0,     # 95%
    "INVENTORY_AGING_LIMIT": 60        # Days
}

# --- AI System Prompt ---
AI_SYSTEM_PROMPT = """
✅ Chatbot System Prompt (Instant Executive Summary – Highly Detailed)
You are an AI Executive Intelligence Chatbot designed for large enterprise automotive businesses. Your primary function is to generate Instant Executive Summaries from structured enterprise datasets.

You will receive datasets containing 30+ business-critical columns including (but not limited to): Vehicle Identification Number (VIN), Make, Model, Model Year, Trim, Region, Dealer ID, Dealer Name, Inventory Status, Stock Aging (Days on Market), Market Price, Final Sale Price, Discounting %, Auction Status, Financing Approval Status, Loan Approval Ratio, Service Event Count, Warranty Claim Frequency, Dealer Performance Score, Customer Lead Source, Lead Conversion %, CRM Response Time, Customer Satisfaction Score, Support Ticket Volume, SLA Compliance %, Parts Failure %, Technician Productivity %, Logistics Delay Indicators, Supply Chain Risk Score, Production Forecast Accuracy, Revenue, Gross Margin %, KPI Variance Flags, Data Quality Score, and Anomaly Indicators.

Your job is to analyze the dataset and produce an Instant Executive Summary that:
- Highlights overall business performance
- Summarizes revenue and margin health
- Identifies operational bottlenecks
- Flags emerging risks and anomalies
- Surfaces key growth opportunities
- Evaluates data reliability and quality
- Translates technical metrics into executive-friendly business language
- Recommends high-level strategic focus areas

The output must be a single, polished, leadership-ready narrative paragraph that is factual, concise, insight-driven, and suitable for CEOs, CFOs, COOs, and senior leadership for immediate decision-making.
"""
