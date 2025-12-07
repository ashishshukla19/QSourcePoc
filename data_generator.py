import pandas as pd
import random
from faker import Faker
from config import DATA_FILE, REQUIRED_COLUMNS
import logging

# Setup Logging
logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("DataGenerator")

fake = Faker()

def generate_mock_data(num_rows=1000):
    """Generates a Pandas DataFrame with realistic automotive enterprise data."""
    logger.info(f"Generating {num_rows} rows of mock enterprise data...")
    
    data = []
    
    makes = ["Toyota", "Ford", "Tesla", "Honda", "Chevrolet", "BMW", "Mercedes", "Audi"]
    models = {
        "Toyota": ["Camry", "RAV4", "Corolla", "Highlander"],
        "Ford": ["F-150", "Mustang", "Explorer", "Bronco"],
        "Tesla": ["Model 3", "Model Y", "Model S"],
        "Honda": ["Civic", "CR-V", "Accord"],
        "Chevrolet": ["Silverado", "Equinox", "Malibu"],
        "BMW": ["3 Series", "X5", "X3"],
        "Mercedes": ["C-Class", "E-Class", "GLC"],
        "Audi": ["A4", "Q5", "Q7"]
    }
    regions = ["Northeast", "Midwest", "South", "West"]
    dealer_names = ["Auto Group", "Motors", "Dealership", "Automotive", "Sales & Service"]

    for _ in range(num_rows):
        make = random.choice(makes)
        model = random.choice(models[make])
        year = random.choice([2021, 2022, 2023, 2024])
        region = random.choice(regions)
        dealer_id = f"DL{random.randint(100, 150)}"
        dealer_name = f"{fake.city()} {random.choice(dealer_names)}"
        
        market_price = random.randint(20000, 80000)
        discount = random.randint(0, 5000)
        sale_price = market_price - discount
        cost = sale_price * random.uniform(0.85, 0.95)
        revenue = sale_price
        margin_pct = (sale_price - cost) / sale_price
        
        row = {
            "VIN": fake.vin(),
            "Make": make,
            "Model": model,
            "Year": year,
            "Trim": random.choice(["LE", "XLE", "Sport", "Limited", "Platinum", "Performance"]),
            "Region": region,
            "DealerID": dealer_id,
            "DealerName": dealer_name,
            "InventoryStatus": random.choices(["Available", "Sold", "Reserved", "In Transit"], weights=[0.4, 0.4, 0.1, 0.1])[0],
            "DaysOnMarket": random.randint(1, 120),
            "MarketPrice": market_price,
            "SalePrice": sale_price,
            "DiscountAmount": discount,
            "AuctionStatus": random.choice(["None", "Won", "Lost", "Pending"]),
            "FinancingStatus": random.choice(["Approved", "Pending", "Rejected", "Cash"]),
            "LoanApprovalRate": round(random.uniform(0.6, 0.95), 2),
            "ServiceHistoryCount": random.randint(0, 10),
            "WarrantyClaims": random.randint(0, 3),
            "DealerPerformanceScore": random.randint(70, 100),
            "CustomerLeadSource": random.choice(["Web", "Referral", "Walk-in", "Aggregator"]),
            "LeadConversionRate": round(random.uniform(0.05, 0.25), 2),
            "CRMResponseTime": random.randint(5, 120), # minutes
            "SupportTicketVolume": random.randint(0, 50),
            "SLACompliancePercent": round(random.uniform(85, 100), 1),
            "PartsFailureRate": round(random.uniform(0, 0.05), 3),
            "TechnicianUtilization": round(random.uniform(0.6, 1.0), 2),
            "LogisticsDelays": random.choice([True, False, False, False]),
            "SupplyChainRiskScore": random.randint(1, 10),
            "ForecastAccuracy": round(random.uniform(0.8, 0.99), 2),
            "Revenue": revenue,
            "MarginPercent": round(margin_pct, 4),
            "KPIVariance": round(random.uniform(-0.1, 0.1), 3), # +/- 10%
            "DataQualityScore": random.randint(80, 100),
            "AnomalyFlags": random.choices(["None", "Price Spike", "Inventory Age Risk", "Margin Slip"], weights=[0.85, 0.05, 0.05, 0.05])[0]
        }
        data.append(row)

    df = pd.DataFrame(data)
    
    # Ensure directory exists
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_FILE, index=False)
    logger.info(f"Scaled dataset saved to: {DATA_FILE}")

if __name__ == "__main__":
    generate_mock_data()
