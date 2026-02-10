# Data Analysis Workflow
**Bayesian Change Point Analysis of Brent Oil Prices**  
**Birhan Energies | Energy Economics & Policy Analytics**

---

## 1. Introduction

This document outlines the comprehensive analytical workflow for conducting Bayesian Change Point Detection (BCPD) on daily Brent crude oil prices spanning May 20, 1987, to September 30, 2022. The analysis aims to identify structural breaks in price dynamics and correlate these with major geopolitical, economic, and OPEC-related events to provide actionable insights for investors, policymakers, and energy sector stakeholders.

---

## 2. Data Acquisition and Cleaning

### 2.1 Data Source
- **Dataset**: Daily Brent crude oil prices (USD/barrel)
- **Time Period**: May 20, 1987 – September 30, 2022
- **Format**: Time series data with date and price columns
- **Source**: Historical commodity price databases (e.g., EIA, FRED, or Bloomberg)

### 2.2 Data Validation and Cleaning Steps
1. **Missing Value Assessment**: Identify and document missing observations
2. **Imputation Strategy**: Apply forward-fill for isolated missing values; flag extended gaps for special treatment
3. **Outlier Detection**: Use rolling statistics (IQR, z-scores) to flag anomalous observations
4. **Holiday and Weekend Handling**: Remove non-trading days or apply appropriate interpolation
5. **Data Type Conversion**: Ensure date column is in datetime format and prices are numeric (float64)
6. **Quality Assurance**: Verify data integrity through summary statistics and visual inspection

---

## 3. Exploratory Data Analysis (EDA)

### 3.1 Descriptive Statistics
- Calculate mean, median, standard deviation, min/max prices
- Compute price range, volatility measures (CV, rolling SD)
- Identify long-term trends and cyclical patterns

### 3.2 Visual Exploration
- **Line Plot**: Full time series of Brent prices with major event annotations
- **Histogram & Distribution**: Assess normality of price distribution
- **Boxplot by Decade**: Compare price behavior across different decades
- **Seasonal Decomposition**: Separate trend, seasonality, and residuals (if applicable)

### 3.3 Key Questions to Address
- What is the overall price trajectory?
- Are there visible structural breaks or regime shifts?
- How volatile are prices across different periods?

---

## 4. Time Series Diagnostics

### 4.1 Stationarity Testing
- **Augmented Dickey-Fuller (ADF) Test**: Assess presence of unit root
- **KPSS Test**: Test for trend stationarity
- **Interpretation**: Non-stationary prices suggest the need for differencing or log transformation

### 4.2 Trend Analysis
- **Linear Regression on Time**: Identify overall trend direction
- **Moving Averages**: Calculate 30-day, 90-day, and 365-day moving averages to smooth short-term noise

### 4.3 Volatility Analysis
- **Rolling Standard Deviation**: Compute rolling 30-day and 90-day volatility
- **GARCH Modeling (Optional)**: Capture volatility clustering if needed
- **Identification of High-Volatility Periods**: Align with geopolitical or economic events

---

## 5. Bayesian Change Point Modeling Approach

### 5.1 Model Specification
- **Framework**: PyMC (Probabilistic Programming in Python)
- **Model Type**: Piecewise linear or piecewise constant regression with unknown change points
- **Priors**:
  - Change point locations: Discrete Uniform or Categorical
  - Regime-specific parameters (mean, variance): Weakly informative Normal and Half-Normal priors
- **Likelihood**: Gaussian likelihood for price observations (or log-returns if using transformations)

### 5.2 Implementation Steps
1. **Data Transformation**: Convert raw prices to log-returns or differences to stabilize variance
2. **Prior Definition**: Specify prior distributions for change point positions and model parameters
3. **Model Compilation**: Define the probabilistic model structure in PyMC
4. **Inference**: Use MCMC sampling (NUTS algorithm) to estimate posterior distributions
5. **Convergence Diagnostics**: Assess trace plots, R-hat statistics, and effective sample sizes
6. **Posterior Analysis**: Extract change point estimates with credible intervals

### 5.3 Expected Outputs
- **Change Point Dates**: Most probable dates of structural breaks with uncertainty quantification
- **Regime-Specific Parameters**: Mean and variance estimates for each identified regime
- **Posterior Predictive Checks**: Validate model fit by comparing observed vs. simulated data

---

## 6. Event Alignment and Interpretation

### 6.1 Event Dataset Integration
- **Event Catalog**: Cross-reference detected change points with curated event dataset (CSV)
- **Temporal Matching**: Align change points within ±30 days of known major events
- **Event Types**: Categorize as Geopolitical, OPEC, Economic, Conflict, or Sanctions

### 6.2 Interpretation Framework
- **Statistical Association vs. Causation**: Emphasize that detected change points indicate correlation, not causation
- **Multiple Contributing Factors**: Acknowledge that real-world events rarely act in isolation
- **Contextual Analysis**: Provide historical and economic context for each identified break

### 6.3 Validation and Sensitivity Analysis
- **Robustness Checks**: Test model sensitivity to prior choices and data transformations
- **Out-of-Sample Validation**: Assess model performance on held-out data (if applicable)

---

## 7. Insight Generation and Communication

### 7.1 Key Insights to Derive
- Which events had the most pronounced impact on oil prices?
- How do different event types (OPEC vs. geopolitical) affect price dynamics?
- What is the typical duration of post-event price regimes?
- How has oil price volatility evolved over the 35-year period?

### 7.2 Deliverables
1. **Technical Report**: Full methodology, results, and statistical details for technical audiences
2. **Executive Summary**: High-level findings with visualizations for decision-makers
3. **Interactive Dashboard**: Web-based tool for exploring change points and event impacts
4. **Policy Brief**: Condensed insights tailored for government and regulatory bodies

### 7.3 Visualization Strategy
- **Annotated Time Series**: Plot prices with detected change points and event markers
- **Posterior Distributions**: Display uncertainty around change point estimates
- **Heatmap**: Event-type vs. price impact magnitude
- **Regime Comparison**: Before-and-after analysis for key events

---

## 8. Project Timeline and Milestones

| Phase | Duration | Deliverable |
|-------|----------|-------------|
| Data Acquisition & Cleaning | Week 1 | Clean dataset ready for analysis |
| EDA & Diagnostics | Week 1-2 | EDA report with key findings |
| Bayesian Model Development | Week 2-3 | Functional PyMC model with initial results |
| Event Alignment & Validation | Week 3-4 | Validated change points with event mapping |
| Insight Generation & Reporting | Week 4-5 | Final reports, dashboards, and presentations |

---

## 9. Tools and Technologies

- **Programming Language**: Python 3.9+
- **Libraries**: PyMC, NumPy, Pandas, Matplotlib, Seaborn, statsmodels, ArviZ
- **Computing Environment**: Jupyter Notebooks for exploratory work; scripts for production
- **Version Control**: Git for reproducibility
- **Documentation**: Markdown for reports and workflow documentation

---

## 10. Quality Assurance and Reproducibility

- **Code Documentation**: Comprehensive inline comments and docstrings
- **Notebook Organization**: Clear section headers, narrative text, and visualizations
- **Random Seed Management**: Set seeds for MCMC sampling to ensure reproducibility
- **Data Provenance**: Document data sources and processing steps
- **Peer Review**: Internal review of methodology and results before stakeholder presentation

---

**Document Version**: 1.0  
**Last Updated**: February 9, 2026  
**Prepared By**: Senior Data Scientist, Birhan Energies
