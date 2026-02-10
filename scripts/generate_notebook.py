
import json
import os

notebook_content = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Bayesian Change Point Analysis of Brent Oil Prices (1987-2022)\n",
    "\n",
    "**Start Date**: May 20, 1987  \n",
    "**End Date**: September 30, 2022  \n",
    "\n",
    "## Objective\n",
    "This notebook implements a Bayesian Change Point Detection analysis on daily Brent crude oil prices. The goal is to identify structural breaks in price dynamics (specifically in log returns) and Associate them with major geopolitical, economic, and OPEC events.\n",
    "\n",
    "## Methodology\n",
    "1. **Data Preparation**: Cleaning and transformation to log returns.\n",
    "2. **EDA**: Visual identification of trends and volatility.\n",
    "3. **Stationarity Testing**: ADF and KPSS tests to confirm suitability for modeling.\n",
    "4. **Bayesian Modeling**: A single-change-point model using PyMC to detect regime shifts in mean returns.\n",
    "5. **Impact Quantification**: Estimating the magnitude of change and uncertainty.\n",
    "6. **Event Association**: Aligning detected breaks with real-world events.\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import pymc as pm\n",
    "import arviz as az\n",
    "from statsmodels.tsa.stattools import adfuller, kpss\n",
    "import warnings\n",
    "\n",
    "# Settings\n",
    "warnings.filterwarnings('ignore')\n",
    "plt.style.use('seaborn-v0_8-whitegrid')\n",
    "sns.set_context(\"talk\")\n",
    "np.random.seed(42)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# 1. Data Preparation & Exploratory Data Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Load Data\n",
    "data_path = \"../data/raw/BrentOilPrices.csv\"\n",
    "try:\n",
    "    df = pd.read_csv(data_path)\n",
    "    df['Date'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True)\n",
    "    df = df.sort_values('Date').set_index('Date')\n",
    "    \n",
    "    # Handle missing values (forward fill)\n",
    "    if df.isNone().sum().sum() > 0:\n",
    "        print(f\"Imputing {df.isNone().sum().sum()} missing values with forward fill.\")\n",
    "        df = df.ffill()\n",
    "        \n",
    "    print(f\"Data loaded: {df.shape[0]} observations from {df.index.min().date()} to {df.index.max().date()}\")\n",
    "    display(df.head())\n",
    "except Exception as e:\n",
    "    print(f\"Error loading data: {e}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1.1 Price Series Visualization\n",
    "Visualizing the raw price series to identify long-term trends and major shocks."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "plt.figure(figsize=(15, 6))\n",
    "plt.plot(df.index, df['Price'], color='darkblue', linewidth=1)\n",
    "plt.title('Daily Brent Crude Oil Prices (1987-2022)', fontsize=16)\n",
    "plt.ylabel('Price (USD/Barrel)')\n",
    "plt.xlabel('Date')\n",
    "plt.grid(True, alpha=0.3)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1.2 Log Returns Transformation\n",
    "We use log returns for modeling because they are typically more stationary and additive.\n",
    "\n",
    "$$ r_t = \\ln(P_t) - \\ln(P_{t-1}) $$"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "df['Log_Return'] = np.log(df['Price']) - np.log(df['Price'].shift(1))\n",
    "df_returns = df.dropna()\n",
    "\n",
    "plt.figure(figsize=(15, 6))\n",
    "plt.plot(df_returns.index, df_returns['Log_Return'], color='purple', linewidth=0.5, alpha=0.7)\n",
    "plt.title('Daily Log Returns (Volatility Clustering)', fontsize=16)\n",
    "plt.ylabel('Log Return')\n",
    "plt.xlabel('Date')\n",
    "plt.grid(True, alpha=0.3)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1.3 Stationarity Tests\n",
    "Checking if the series is stationary using ADF and KPSS tests."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "def interpret_stationarity(name, series):\n",
    "    print(f\"--- {name} ---\")\n",
    "    # ADF Test\n",
    "    adf = adfuller(series)\n",
    "    print(f\"ADF Statistic: {adf[0]:.4f} (p-value: {adf[1]:.4f})\")\n",
    "    print(f\"Stationary (ADF < 0.05)? {'Yes' if adf[1] < 0.05 else 'No'}\")\n",
    "    \n",
    "    # KPSS Test\n",
    "    kpss_stat = kpss(series, regression='c', nlags='auto')\n",
    "    print(f\"KPSS Statistic: {kpss_stat[0]:.4f} (p-value: {kpss_stat[1]:.4f})\")\n",
    "    print(f\"Stationary (KPSS > 0.05)? {'Yes' if kpss_stat[1] > 0.05 else 'No'}\")\n",
    "    print(\"\")\n",
    "\n",
    "interpret_stationarity(\"Raw Prices\", df['Price'])\n",
    "interpret_stationarity(\"Log Returns\", df_returns['Log_Return'])"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# 2. Bayesian Change Point Model\n",
    "We model a single change point in the mean of the log returns series.\n",
    "\n",
    "**Model Specification:**\n",
    "- **Likelihood**: $y \\sim \\mathcal{N}(\\mu, \\sigma)$\n",
    "- **Prior for $\\tau$**: $\\tau \\sim \\text{DiscreteUniform}(0, N)$\n",
    "- **Priors for $\\mu$**: $\\mu_1, \\mu_2 \\sim \\mathcal{N}(0, 0.1)$\n",
    "- **Prior for $\\sigma$**: $\\sigma \\sim \\text{HalfNormal}(0.1)$"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Prepare data for PyMC\n",
    "y = df_returns['Log_Return'].values\n",
    "dates = df_returns.index\n",
    "n_obs = len(y)\n",
    "\n",
    "with pm.Model() as model:\n",
    "    # 1. Prior for change point location (discrete time index)\n",
    "    tau = pm.DiscreteUniform('tau', lower=0, upper=n_obs - 1)\n",
    "    \n",
    "    # 2. Priors for regime parameters (Mean returns)\n",
    "    mu_1 = pm.Normal('mu_1', mu=0, sigma=0.1)\n",
    "    mu_2 = pm.Normal('mu_2', mu=0, sigma=0.1)\n",
    "    \n",
    "    # 3. Prior for standard deviation (Shared for simplicity)\n",
    "    sigma = pm.HalfNormal('sigma', sigma=0.1)\n",
    "    \n",
    "    # 4. Regime switching logic\n",
    "    idx = np.arange(n_obs)\n",
    "    mu = pm.math.switch(tau >= idx, mu_1, mu_2)\n",
    "    \n",
    "    # 5. Likelihood\n",
    "    obs = pm.Normal('obs', mu=mu, sigma=sigma, observed=y)\n",
    "    \n",
    "    # 6. Sampling\n",
    "    print(\"Starting MCMC sampling...\")\n",
    "    trace = pm.sample(draws=2000, tune=1000, chains=2, random_seed=42, target_accept=0.9)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# 3. Model Diagnostics\n",
    "Assessing convergence and sampling quality."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Trace Plots\n",
    "az.plot_trace(trace)\n",
    "plt.tight_layout()\n",
    "plt.show()\n",
    "\n",
    "# Summary Statistics\n",
    "summary = az.summary(trace, var_names=['tau', 'mu_1', 'mu_2', 'sigma'])\n",
    "display(summary)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# 4. Impact Quantification & Event Association\n",
    "Identifying the date and magnitude of the structural break."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Extract Change Point Date\n",
    "tau_samples = trace.posterior['tau'].values.flatten()\n",
    "tau_mode_idx = int(np.bincount(tau_samples).argmax())\n",
    "change_point_date = dates[tau_mode_idx]\n",
    "\n",
    "# Credible Interval\n",
    "hdi = az.hdi(trace.posterior['tau'], hdi_prob=0.95)\n",
    "ci_lower_idx = int(hdi['tau'].values[0])\n",
    "ci_upper_idx = int(hdi['tau'].values[1])\n",
    "ci_lower_date = dates[ci_lower_idx]\n",
    "ci_upper_date = dates[ci_upper_idx]\n",
    "\n",
    "print(f\"Most Probable Change Point: {change_point_date.date()}\")\n",
    "print(f\"95% Credible Interval: {ci_lower_date.date()} to {ci_upper_date.date()}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Quantify Regime Shift\n",
    "mu_1_samples = trace.posterior['mu_1'].values.flatten()\n",
    "mu_2_samples = trace.posterior['mu_2'].values.flatten()\n",
    "\n",
    "mean_diff = mu_2_samples - mu_1_samples\n",
    "prob_increase = (mean_diff > 0).mean()\n",
    "\n",
    "print(f\"Mean Return (Regime 1): {mu_1_samples.mean():.5f}\")\n",
    "print(f\"Mean Return (Regime 2): {mu_2_samples.mean():.5f}\")\n",
    "print(f\"Absolute Change: {mean_diff.mean():.5f}\")\n",
    "print(f\"Probability of Increase: {prob_increase:.2%}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Visualizing the Change Point"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "plt.figure(figsize=(15, 6))\n",
    "plt.plot(df.index, df['Price'], color='gray', alpha=0.5, label='Brent Price')\n",
    "\n",
    "# Plot Change Point\n",
    "plt.axvline(x=change_point_date, color='red', linestyle='--', linewidth=2, label=f'Change Point: {change_point_date.date()}')\n",
    "\n",
    "# Plot Credible Interval\n",
    "plt.axvspan(ci_lower_date, ci_upper_date, color='red', alpha=0.1, label='95% Credible Interval')\n",
    "\n",
    "plt.title('Detected Structural Break in Brent Oil Prices', fontsize=16)\n",
    "plt.ylabel('Price (USD/Barrel)')\n",
    "plt.legend()\n",
    "plt.grid(True, alpha=0.3)\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Event Association\n",
    "We load the event dataset to check for alignment."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "events_df = pd.read_csv('../data/event_dataset.csv')\n",
    "events_df['event_date'] = pd.to_datetime(events_df['event_date'])\n",
    "\n",
    "# Find events close to change point (e.g., +/- 90 days)\n",
    "close_events = events_df[\n",
    "    (events_df['event_date'] >= (change_point_date - pd.Timedelta(days=90))) &\n",
    "    (events_df['event_date'] <= (change_point_date + pd.Timedelta(days=90)))\n",
    "]\n",
    "\n",
    "print(\"Events near detected change point:\")\n",
    "display(close_events)"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.8.10"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

# Write to file
output_path = r'c:\Users\yoga\code\10_Academy\week_11\notebooks\02_bayesian_changepoint_analysis.ipynb'
os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(output_path, 'w') as f:
    json.dump(notebook_content, f, indent=1)

print(f"Notebook created at {output_path}")
