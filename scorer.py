class LeadScorer:
    def __init__(self):
        pass
    
    def score_lead(self, row):
        score = 0
        
        # engagement score — 40 points max
        if row.engagement_score >= 75:
            score += 40
        elif row.engagement_score >= 50:
            score += 30
        elif row.engagement_score >= 25:
            score += 20
        else:
            score += 10
        
        # source — 20 points max
        if row.source == "Referral":
            score += 20
        elif row.source == "Website":
            score += 10
        elif row.source == "Social":
            score += 5
        else:
            score += 0
        
        # decision maker — 15 points max
        if row.decision_maker == "Yes":
            score += 15
        
        # budget — 15 points max
        if row.budget_range == "High":
            score += 15
        elif row.budget_range == "Medium":
            score += 8
        
        # days since contact — 10 points max
        if row.days_since_contact <= 5:
            score += 10
        elif row.days_since_contact <= 15:
            score += 5
        
        return score
    
    def rank_leads(self, df):
        df["lead_score"] = [
            self.score_lead(row) 
            for row in df.itertuples()
        ]
        return df.sort_values("lead_score", ascending=False)