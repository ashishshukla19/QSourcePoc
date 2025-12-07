import argparse
import logging
import sys
from rich.console import Console
from rich.logging import RichHandler
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table

from config import AI_SYSTEM_PROMPT, REPORT_FILE
from data_generator import generate_mock_data
from aggregator import DataAggregator
from ai_analyst import AIAnalyst

# Configure Rich Logging
logging.basicConfig(
    level="INFO",
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(rich_tracebacks=True)]
)

logger = logging.getLogger("Main")
console = Console()

def setup_args():
    parser = argparse.ArgumentParser(description="QSource Executive AI Assistant")
    parser.add_argument("--generate-data", action="store_true", help="Regenerate the mock enterprise dataset")
    return parser.parse_args()

def main():
    args = setup_args()
    
    console.clear()
    console.print(Panel.fit("[bold blue]QSourceGroup Inc.[/bold blue] - [bold white]Executive AI Intelligence[/bold white]", subtitle="Production PoC"))

    # 1. Data Generation
    if args.generate_data:
        try:
            generate_mock_data()
            console.print("[bold green][OK] Data Generation Complete[/bold green]")
        except Exception as e:
            logger.exception("Data generation failed")
            sys.exit(1)

    # 2. Initialize Components
    aggregator = DataAggregator()
    analyst = AIAnalyst()

    # 3. Load Data
    with console.status("[bold green]Connecting to Enterprise Data Warehouse...[/bold green]"):
        if not aggregator.load_data():
            logger.error("Failed to load data. Use --generate-data to create the dataset first.")
            sys.exit(1)

    # 4. Analysis
    with console.status("[bold blue]Running AI Analysis & Aggregation...[/bold blue]"):
        metrics = aggregator.get_executive_metrics()
        regional_df = aggregator.get_regional_summary()
        anomalies = aggregator.get_anomalies()
        
        # Simulate AI Processing
        narrative = analyst.generate_executive_summary(metrics, regional_df)

    # 5. Display Dashboard
    
    # Section: AI Narrative
    console.print("\n")
    console.print(Panel(Markdown(narrative), title="[bold magenta]AI Instant Executive Summary[/bold magenta]", border_style="magenta"))
    
    # Section: Key Metrics Table
    table = Table(title="Live KPI Snapshot")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", justify="right", style="green")
    
    table.add_row("Total Revenue", f"${metrics['TotalRevenue']:,.2f}")
    table.add_row("Avg Margin", f"{metrics['AvgMargin']:.2%}")
    table.add_row("Units Sold", str(metrics['UnitsSold']))
    table.add_row("SLA Misses", f"[red]{metrics['SLAMisses']}[/red]" if metrics['SLAMisses'] > 0 else "0")
    
    console.print(table)

    # Section: Anomalies
    if not anomalies.empty:
        console.print(f"\n[bold red][!] Detected {len(anomalies)} Operational Anomalies[/bold red]")
    
    # Save Report
    with open(REPORT_FILE, "w") as f:
        f.write(f"# QSource Executive Report\n\n{narrative}\n\n## Data Metrics\nMatched to System Prompt.")
    
    logger.info(f"Report saved to {REPORT_FILE}")

if __name__ == "__main__":
    main()
