import logging
from config import AI_SYSTEM_PROMPT

logger = logging.getLogger("AIAnalyst")

class AIAnalyst:
    """
    Simulates the AI Executive Intelligence Chatbot.
    In a real production app, this would call OpenAI/Gemini APIs.
    Here, we use a sophisticated template engine to match the requested persona.
    """

    def generate_executive_summary(self, metrics: dict, regional_df) -> str:
        """
        Generates the narrative based on the system prompt and actual data.
        """
        logger.info("Generating AI Executive Narrative...")
        
        # 1. Analyze Health
        revenue_fmt = f"${metrics['TotalRevenue']:,.0f}"
        margin_fmt = f"{metrics['AvgMargin']:.1%}"
        
        health_status = "ROBUST" if metrics['AvgMargin'] > 0.12 else "CONCERNING"
        
        # 2. Identify Top Region
        top_region = regional_df['Revenue'].idxmax()
        top_region_rev = f"${regional_df.loc[top_region, 'Revenue']:,.0f}"

        # 3. Anomaly/Risk Narrative
        risks = []
        if metrics['LowMarginDeals'] > 50:
            risks.append(f"significant margin erosion in {metrics['LowMarginDeals']} deals")
        if metrics['SLAMisses'] > 10:
            risks.append(f"SLA compliance risks (missed {metrics['SLAMisses']} targets)")
            
        risk_narrative = f"However, operational bottlenecks are emerging, specifically {' and '.join(risks)}." if risks else "Operational risks remain well within tolerance levels."

        # 4. Construct the Narrative (Simulating the mocked LLM output)
        # We wrap the output to look exactly like the "Instant Executive Summary" requested.
        
        narrative = f"""
**EXECUTIVE SUMMARY**

**Business Performance & Revenue Health:**
Current period performance is **{health_status}**. The enterprise generated **{revenue_fmt}** in total revenue with a gross margin of **{margin_fmt}**. The **{top_region}** region led performance, contributing {top_region_rev} to the top line.

**Operational Risks & Anomalies:**
{risk_narrative}

**Strategic Focus Area:**
{ "Immediate focus is required on discount controls and SLA adherence to protect profitability." if health_status == "CONCERNING" else "Capitalize on strong inventory turnover to drive further market share in top performing regions."}
"""
        return narrative.strip()
