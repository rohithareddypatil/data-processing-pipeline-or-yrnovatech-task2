import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_pipeline():
    logging.info("Starting Data Pipeline")
    
    # 1. Read data
    df = pd.read_csv('input.csv')
    logging.info(f"Loaded {len(df)} rows")
    
    # 2. Clean data - handle missing values
    df = df.dropna()
    df['date'] = pd.to_datetime(df['date'])
    logging.info("Data cleaned")
    
    # 3. Transform data
    df['total'] = df['price'] * df['quantity']
    logging.info("Data transformed")
    
    # 4. Save output
    df.to_csv('output.csv', index=False)
    logging.info("Pipeline completed. Output saved.")

if __name__ == "__main__":
    run_pipeline()