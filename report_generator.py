from rich.table import Table
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.text import Text

class ReportGenerator:
    def __init__(self):
        self.console = Console()

    def create_kpi_table(self, kpi_df):
        """Creates a Rich Table for KPI data."""
        table = Table(title="Weekly Dealer KPI Performance", expand=True)

        table.add_column("Dealer", style="cyan", no_wrap=True)
        table.add_column("Region", style="magenta")
        table.add_column("Target Rev", justify="right", style="green")
        table.add_column("Actual Rev", justify="right", style="green")
        table.add_column("Variance", justify="right")
        table.add_column("Status", justify="center")

        for _, row in kpi_df.iterrows():
            variance_color = "green" if row['RevenueVariance'] >= 0 else "red"
            status_style = "bold green" if row['Status'] == "On Track" else "bold red"
            
            table.add_row(
                row['DealerName'],
                row['Region'],
                f"${row['TargetRevenue']:,.0f}",
                f"${row['ActualRevenue']:,.0f}",
                f"[{variance_color}]${row['RevenueVariance']:,.0f}[/{variance_color}]",
                f"[{status_style}]{row['Status']}[/{status_style}]"
            )
        return table

    def create_regional_table(self, regional_df):
        """Creates a Rich Table for Regional data."""
        table = Table(title="Regional Financial Overview", expand=True)

        table.add_column("Region", style="magenta")
        table.add_column("Total Revenue", justify="right", style="green")
        table.add_column("Units Sold", justify="right")
        table.add_column("Avg Margin", justify="right")

        for region, row in regional_df.iterrows():
            table.add_row(
                region,
                f"${row['TotalRevenue']:,.0f}",
                str(row['UnitsSold']),
                f"{row['AvgMargin']:.1%}"
            )
        return table

    def generate_markdown_report(self, kpi_df, regional_df, insights):
        """Generates a text-based Markdown report."""
        md = "# Executive Weekly Summary\n\n"
        
        md += "## AI-Driven Insights\n"
        for insight in insights:
            md += f"- {insight}\n"
        
        md += "\n## Regional Performance\n"
        md += regional_df.to_markdown()
        
        md += "\n\n## Dealer KPI Details\n"
        md += kpi_df[['DealerName', 'Region', 'TargetRevenue', 'ActualRevenue', 'Status']].to_markdown(index=False)
        
        return md
