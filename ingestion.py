import pandas as pd
from config import DATA_PATH
import logging

logger = logging.getLogger(__name__)

class DataLoader:
    def __init__(self):
        pass
    
    def load(self):
        logger.info("Loading leads data")
        df = pd.read_csv(DATA_PATH)
        logger.info(f"Loaded {len(df)} leads")
        return df
    
    def preprocess(self, df):
        df = df.fillna(0)
        return df