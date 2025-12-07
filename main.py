from aggregator import DataAggregator
from report_generator import ReportGenerator
from rich.console import Console
from rich.layout import Layout
from rich.panel import Panel
from rich.markdown import Markdown
import sys
import os

def main():
    console = Console()
    console.clear()
    console.print(Panel.fit("[bold blue]QSourceGroup Inc.[/bold blue] - [bold white]AI Executive Assistant[/bold white]", subtitle="PoC Demo: Use Case #3"))

    aggregator = DataAggregator(data_dir=os.path.join(os.path.dirname(__file__), 'data'))
    reporter = ReportGenerator()

    with console.status("[bold green]Fetching Project Data (Sales, Inventory, KPIs)...[/bold green]"):
        success = aggregator.load_data()
        if not success:
            console.print("[bold red]Failed to load data. Please check csv files in data/ directory.[/bold red]")
            return

    console.print("✅ [green]Data Fetching Complete[/green]\n")

    # Perform Aggregation
    with console.status("[bold blue]Aggregating Results & Generating Insights...[/bold blue]"):
        regional_perf, merged_sales = aggregator.get_sales_performance()
        kpi_results = aggregator.get_kpi_analysis(merged_sales)
        insights = aggregator.generate_ai_insights(regional_perf, kpi_results)

    # Display Output
    console.print("[bold yellow]>>> GENERATING EXECUTIVE SUMMARY <<<[/bold yellow]\n")

    # 1. Insights
    console.print(Panel(Markdown("\n".join([f"- {i}" for i in insights])), title="[bold magenta]AI Insights & Alerts[/bold magenta]", expand=False))
    console.print("\n")

    # 2. Regional Table
    console.print(reporter.create_regional_table(regional_perf))
    console.print("\n")

    # 3. KPI Table
    console.print(reporter.create_kpi_table(kpi_results))
    console.print("\n")

    # Save to file
    report_content = reporter.generate_markdown_report(kpi_results, regional_perf, insights)
    with open("weekly_executive_summary.md", "w") as f:
        f.write(report_content)
    
    console.print(Panel(f"[bold green]Report saved to: {os.path.abspath('weekly_executive_summary.md')}[/bold green]", border_style="green"))

if __name__ == "__main__":
    main()
