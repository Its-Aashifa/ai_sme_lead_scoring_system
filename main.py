from ingestion import DataLoader
from scorer import LeadScorer
from outreach import OutreachGenerator
import logging
import time

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    
    # step 1 - load data
    loader = DataLoader()
    df = loader.load()
    df = loader.preprocess(df)
    
    if df is None:
        logger.critical("Data loading failed, exiting")
        exit()
    
    # step 2 - score and rank leads
    scorer = LeadScorer()
    ranked_leads = scorer.rank_leads(df)
    
    print("\n--- LEAD SCORING RESULTS ---")
    print(ranked_leads[["company_name", "lead_score", "source", "converted"]].to_string())
    
    # step 3 - generate outreach for top 3
    outreach = OutreachGenerator()
    top_leads = ranked_leads.head(3)
    
    print("\n--- PERSONALISED OUTREACH MESSAGES ---")
   

    for lead in top_leads.itertuples():
        print(f"\nCompany: {lead.company_name} (Score: {lead.lead_score})")
        print("-" * 40)
        message = outreach.generate_message(lead)
        print(message)
        time.sleep(2)  # wait 2 seconds between calls

        