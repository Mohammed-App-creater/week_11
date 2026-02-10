# Model and Data Understanding
**Bayesian Change Point Analysis of Brent Oil Prices**  
**Birhan Energies | Energy Economics & Policy Analytics**

---

## 1. Introduction

This document provides a conceptual overview of the data characteristics and modeling framework for the Bayesian Change Point Analysis project. It is designed to establish a shared understanding among technical and non-technical stakeholders regarding time series behaviors, analytical transformations, model objectives, and expected outputs.

---

## 2. Understanding Oil Price Data

### 2.1 What Are Brent Oil Prices?

**Brent Crude** is a major trading classification of sweet light crude oil that serves as a benchmark for purchases of oil worldwide. It is extracted from the North Sea and is widely used to price approximately two-thirds of the world's internationally traded crude oil supplies.

**Key Characteristics:**
- **Unit**: US Dollars per barrel (USD/bbl)
- **Frequency**: Daily observations (excluding non-trading days)
- **Volatility**: Oil prices are highly volatile, influenced by supply-demand dynamics, geopolitical events, OPEC decisions, and macroeconomic conditions.

---

### 2.2 Trend in Oil Prices

**Trend** refers to the long-term directional movement of prices over time.

**Observations in Brent Prices (1987–2022):**
- **1987–1999**: Relatively stable with occasional spikes (e.g., Gulf War in 1990–1991)
- **2000–2008**: Strong upward trend driven by rising global demand (China, emerging markets), peaking near $147/barrel in July 2008
- **2008–2009**: Sharp collapse due to the Global Financial Crisis
- **2010–2014**: Recovery and stabilization around $100–120/barrel
- **2014–2016**: Major decline as OPEC maintained production despite oversupply from US shale
- **2016–2020**: Gradual recovery interrupted by COVID-19 demand shock
- **2020–2022**: Rebound driven by post-pandemic demand recovery and Russia-Ukraine conflict

**Analytical Implication**: The presence of multiple trends and regime shifts motivates the use of change point models to identify when these transitions occurred.

---

### 2.3 Stationarity

**Stationarity** is a statistical property where a time series has constant mean, variance, and autocorrelation structure over time.

**Why It Matters:**
- Many time series models (e.g., ARIMA) assume stationarity.
- Non-stationary series exhibit trends or changing volatility, which can lead to spurious regression and unreliable forecasts.

**Brent Prices and Stationarity:**
- **Raw Prices**: Typically **non-stationary** due to long-term trends and regime changes.
- **First Differences or Log Returns**: Often closer to stationary, making them more suitable for modeling.

**Testing for Stationarity:**
- **Augmented Dickey-Fuller (ADF) Test**: Tests for the presence of a unit root (non-stationarity).
- **KPSS Test**: Tests for trend stationarity.

**Actionable Insight**: If raw prices are non-stationary, we transform them (e.g., differencing, log-returns) before applying statistical models.

---

### 2.4 Volatility

**Volatility** measures the degree of variation in prices over time. High volatility indicates large price swings; low volatility indicates stability.

**Types of Volatility:**
1. **Historical Volatility**: Calculated from past price data (e.g., rolling standard deviation).
2. **Implied Volatility**: Derived from options pricing (not applicable in this analysis).

**Oil Price Volatility Characteristics:**
- **Volatility Clustering**: Periods of high volatility tend to cluster together (e.g., financial crisis, geopolitical crises).
- **Event-Driven Spikes**: Major events (wars, OPEC decisions, pandemics) cause sudden volatility increases.
- **Asymmetry**: Negative shocks (e.g., supply disruptions) often cause larger volatility than positive shocks.

**Measurement:**
- Rolling 30-day or 90-day standard deviation of returns.
- Conditional volatility models (e.g., GARCH) for advanced analysis.

**Relevance to Change Point Analysis**: Change points may coincide with shifts in volatility regimes, not just mean prices.

---

## 3. Why Use Log Returns?

### 3.1 Definition

**Log Return** (also called continuously compounded return) is calculated as:

\[
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right) = \ln(P_t) - \ln(P_{t-1})
\]

Where:
- \( P_t \) = Price at time \( t \)
- \( \ln \) = Natural logarithm

### 3.2 Advantages of Log Returns

1. **Symmetry**: Log returns are symmetric for gains and losses. A 10% increase followed by a 10% decrease does not return to the original price with simple returns, but log returns handle this correctly.

2. **Additivity**: Log returns are additive over time:
   \[
   r_{t_1 \to t_n} = r_{t_1} + r_{t_2} + \ldots + r_{t_n}
   \]
   This simplifies multi-period calculations.

3. **Stationarity**: Log returns are often more stationary than raw prices, making them suitable for time series modeling.

4. **Normality**: Log returns tend to approximate a normal distribution better than raw prices (though fat tails still exist).

5. **Interpretability**: Small log returns are approximately equal to percentage returns, facilitating intuitive interpretation.

### 3.3 When to Use Log Returns vs. Prices

| Use Case | Prefer Log Returns | Prefer Raw Prices |
|----------|--------------------|--------------------|
| Statistical modeling (ARIMA, GARCH) | ✅ | ❌ |
| Change point detection | ✅ (better stationarity) | ⚠️ (use with caution) |
| Visual trend analysis | ❌ | ✅ (more intuitive) |
| Portfolio returns aggregation | ✅ | ❌ |

**Decision for This Project**: We will analyze both raw prices (for interpretability and visualization) and log returns (for statistical modeling and change point detection).

---

## 4. Bayesian Change Point Models

### 4.1 What is a Change Point?

A **change point** is a time point at which the statistical properties of a time series (e.g., mean, variance) undergo a structural shift.

**Examples in Oil Markets:**
- Sudden price collapse after the 2008 financial crisis.
- Price stabilization following the 2016 OPEC production cut agreement.

### 4.2 What is Bayesian Change Point Detection?

**Bayesian Change Point Detection (BCPD)** is a statistical method that uses Bayesian inference to identify change points and quantify uncertainty around them.

**Key Features:**
1. **Probabilistic Framework**: Instead of providing a single change point estimate, Bayesian methods produce a distribution of plausible change points.
2. **Uncertainty Quantification**: Results include credible intervals (Bayesian equivalent of confidence intervals).
3. **Flexible Modeling**: Can accommodate multiple change points, varying numbers of regimes, and complex parametric structures.

### 4.3 How Does the Model Work?

**Conceptual Structure:**

1. **Data Segmentation**: The time series is divided into regimes separated by change points.
2. **Regime-Specific Parameters**: Each regime has its own mean (\( \mu \)) and variance (\( \sigma^2 \)).
3. **Priors**: Prior distributions are assigned to change point locations and regime parameters.
4. **Likelihood**: Observed data are assumed to follow a probability distribution (e.g., Gaussian) within each regime.
5. **Inference**: Markov Chain Monte Carlo (MCMC) sampling is used to estimate posterior distributions of change points and parameters.

**Mathematical Formulation (Simplified):**

For a time series \( y_1, y_2, \ldots, y_T \) with \( K \) change points at positions \( \tau_1, \ldots, \tau_K \):

\[
y_t \sim \mathcal{N}(\mu_k, \sigma_k^2) \quad \text{for } \tau_{k-1} < t \leq \tau_k
\]

Where:
- \( \mu_k \) = Mean of regime \( k \)
- \( \sigma_k^2 \) = Variance of regime \( k \)
- Priors are placed on \( \mu_k \), \( \sigma_k \), and \( \tau_k \).

**MCMC Sampling**: PyMC uses advanced algorithms (NUTS) to sample from the posterior distribution efficiently.

---

### 4.4 Purpose of Bayesian Change Point Models

**Primary Goals:**
1. **Identify Structural Breaks**: Detect when oil price dynamics fundamentally changed.
2. **Quantify Uncertainty**: Provide credible intervals for change point locations.
3. **Parameter Estimation**: Estimate regime-specific means and variances.
4. **Event Attribution**: Align detected change points with historical events to provide context.

**Why Bayesian?**
- **Handles Uncertainty Naturally**: Markets are inherently uncertain; Bayesian methods embrace this.
- **Incorporates Prior Knowledge**: If we have prior beliefs (e.g., major events likely caused breaks), these can be encoded in priors.
- **Flexible and Interpretable**: Posterior distributions provide richer information than point estimates.

---

## 5. Expected Outputs

### 5.1 Change Point Dates

**What to Expect:**
- A set of dates (e.g., 5–10 major change points over the 35-year period).
- Each change point will have a posterior distribution showing the probability of the break occurring on or around that date.
- **Credible Intervals**: 95% credible intervals (e.g., "The change point occurred between March 1, 2008, and April 15, 2008, with 95% probability").

**Visualization:**
- Time series plot with vertical lines or shaded regions indicating change points and their uncertainties.

---

### 5.2 Parameter Shifts

**What to Expect:**
- **Mean Prices/Returns**: Estimated average price or return within each regime.
- **Variance/Volatility**: Estimated volatility for each regime.

**Example Interpretation:**
- "Regime 1 (1987–1990): Mean = $18/barrel, SD = $2/barrel."
- "Regime 2 (1990–1997): Mean = $19/barrel, SD = $3/barrel (increased volatility due to Gulf War)."

**Use Case:**
- Compare regimes to understand how market conditions evolved.
- Identify periods of high vs. low volatility.

---

### 5.3 Uncertainty Quantification

**What to Expect:**
- Posterior distributions for all parameters (change points, means, variances).
- **Trace Plots**: Show MCMC sampling behavior (used for diagnostics).
- **Posterior Predictive Checks**: Simulated data from the model compared to observed data to assess fit.

**Why It Matters:**
- Uncertainty intervals prevent overconfidence in results.
- Credible intervals inform decision-making (e.g., "Should we hedge against volatility given the 90% probability of a regime shift?").

---

## 6. Model Limitations

### 6.1 Assumptions Revisited

- **Normal Distribution**: Real oil prices may have fat tails; normality is an approximation.
- **Discrete Breaks**: Real transitions may be gradual, not instantaneous.
- **Independence**: Autocorrelation in prices may violate independence assumptions within regimes.

### 6.2 What the Model Cannot Do

1. **Predict Future Change Points**: The model is retrospective; it identifies past breaks but does not forecast future ones.
2. **Establish Causation**: Detected change points show correlation with events, not causation.
3. **Capture All Complexity**: Oil markets are influenced by countless factors; the model provides a simplified view.

### 6.3 Complementary Analyses

- **Multivariate Models**: Incorporate supply, demand, and macroeconomic variables.
- **GARCH Models**: Explicitly model time-varying volatility.
- **Machine Learning**: Use predictive models for forecasting (separate from change point detection).

---

## 7. Summary

### Key Takeaways

1. **Trend**: Oil prices exhibit long-term trends driven by macroeconomic and geopolitical factors.
2. **Stationarity**: Raw prices are non-stationary; transformations (log returns, differencing) stabilize them for modeling.
3. **Volatility**: Oil prices are volatile, with clustering and event-driven spikes.
4. **Log Returns**: Preferred for statistical modeling due to symmetry, additivity, and near-normality.
5. **Bayesian Change Point Models**: Identify structural breaks, quantify uncertainty, and estimate regime-specific parameters.
6. **Expected Outputs**: Change point dates with credible intervals, parameter shifts (mean, variance), and uncertainty distributions.
7. **Limitations**: Models are approximations; results should be interpreted with caution and supplemented with domain expertise.

---

**Document Version**: 1.0  
**Last Updated**: February 9, 2026  
**Prepared By**: Senior Data Scientist, Birhan Energies
