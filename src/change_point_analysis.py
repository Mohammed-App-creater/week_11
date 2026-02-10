import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pymc as pm
import arviz as az
from statsmodels.tsa.stattools import adfuller, kpss
import os

# Set plotting style
plt.style.use('seaborn-v0_8-whitegrid')
import warnings
warnings.filterwarnings('ignore')

def load_and_clean_data(filepath):
    """Load and clean Brent oil price data."""
    print(f"Loading data from {filepath}...")
    try:
        df = pd.read_csv(filepath)
        # Parse dates - handle mixed formats (DD-Mon-YY and "Mon DD, YYYY")
        df['Date'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True)
        df = df.sort_values('Date')
        df = df.set_index('Date')
        
        # Handle missing values
        null_counts = df.isnull().sum()
        if null_counts.sum() > 0:
            print(f"Found {null_counts.sum()} missing values. Forward filling...")
            df = df.ffill()
            
        print(f"Data loaded successfully. Shape: {df.shape}")
        print(f"Date range: {df.index.min()} to {df.index.max()}")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def compute_log_returns(df):
    """Compute log returns from price data."""
    df['Log_Return'] = np.log(df['Price']) - np.log(df['Price'].shift(1))
    return df.dropna()

def perform_stationarity_tests(series, name="Series"):
    """Perform ADF and KPSS tests for stationarity."""
    print(f"\n--- Stationarity Tests for {name} ---")
    
    # ADF Test
    adf_result = adfuller(series.dropna())
    print(f"ADF Statistic: {adf_result[0]:.4f}")
    print(f"p-value: {adf_result[1]:.4f}")
    is_stationary_adf = adf_result[1] < 0.05
    print(f"Stationary (ADF): {is_stationary_adf}")
    
    # KPSS Test
    kpss_result = kpss(series.dropna(), regression='c', nlags="auto")
    print(f"KPSS Statistic: {kpss_result[0]:.4f}")
    print(f"p-value: {kpss_result[1]:.4f}")
    is_stationary_kpss = kpss_result[1] > 0.05
    print(f"Stationary (KPSS): {is_stationary_kpss}")
    
    return {
        "adf_stat": adf_result[0],
        "adf_p": adf_result[1],
        "kpss_stat": kpss_result[0],
        "kpss_p": kpss_result[1]
    }

def build_changepoint_model(log_returns):
    """Build PyMC model for change point detection."""
    print("\nBuilding PyMC model...")
    
    # Standardization for better sampling
    y = log_returns.values
    
    with pm.Model() as model:
        # Prior for change point
        n_obs = len(y)
        tau = pm.DiscreteUniform('tau', lower=0, upper=n_obs - 1)
        
        # Priors for regime parameters
        # Mean of log returns is typically close to 0
        mu_1 = pm.Normal('mu_1', mu=0, sigma=0.1)
        mu_2 = pm.Normal('mu_2', mu=0, sigma=0.1)
        
        # Sigma prior
        sigma = pm.HalfNormal('sigma', sigma=0.1)
        
        # Regime switching
        idx = np.arange(n_obs)
        mu = pm.math.switch(tau >= idx, mu_1, mu_2)
        
        # Likelihood
        obs = pm.Normal('obs', mu=mu, sigma=sigma, observed=y)
        
    return model

def run_analysis():
    # Paths
    data_path = r"c:\Users\yoga\code\10_Academy\week_11\data\raw\BrentOilPrices.csv"
    
    # 1. Load Data
    df = load_and_clean_data(data_path)
    if df is None:
        return
    
    # 2. Compute Log Returns
    df_returns = compute_log_returns(df)
    
    # 3. Stationarity Tests
    # Test on raw prices (expect non-stationary)
    perform_stationarity_tests(df['Price'], "Raw Prices")
    # Test on log returns (expect stationary)
    perform_stationarity_tests(df_returns['Log_Return'], "Log Returns")
    
    # 4. Build Model
    # Use a subset for testing to run quickly
    test_data = df_returns['Log_Return'].values[-1000:] # Last 1000 days
    print(f"\nRunning model on subset of {len(test_data)} observations for testing...")
    
    model = build_changepoint_model(pd.Series(test_data))
    
    # 5. Compile Model (check for errors)
    print("Compiling model...")
    with model:
        # Check if we can sample prior predictive
        prior_checks = pm.sample_prior_predictive(samples=10)
        print("Prior predictive check passed.")
        
    print("\nAnalysis script completed successfully.")

if __name__ == "__main__":
    run_analysis()
