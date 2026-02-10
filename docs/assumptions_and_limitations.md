# Assumptions and Limitations
**Bayesian Change Point Analysis of Brent Oil Prices**  
**Birhan Energies | Energy Economics & Policy Analytics**

---

## 1. Introduction

This document explicitly outlines the key assumptions underpinning the Bayesian Change Point Analysis and acknowledges the inherent limitations of the methodology. Transparent communication of these considerations is essential for appropriate interpretation of results and avoidance of over-extrapolation.

---

## 2. Modeling Assumptions

### 2.1 Stationarity and Distribution Assumptions

**Assumption 1: Conditional Stationarity**
- We assume that within each regime (between change points), oil prices or their transformations (e.g., log-returns) exhibit relatively stable statistical properties (mean and variance).
- **Justification**: This assumption enables the use of piecewise models where parameters shift at change points but remain constant within regimes.
- **Limitation**: Real oil markets rarely exhibit perfect stationarity even within regimes; micro-level fluctuations and short-term shocks may introduce noise.

**Assumption 2: Gaussian Likelihood**
- The Bayesian model assumes that observed prices (or log-returns) are drawn from a normal (Gaussian) distribution within each regime.
- **Justification**: The Central Limit Theorem and empirical evidence suggest that daily returns approximate normality reasonably well.
- **Limitation**: Oil prices exhibit fat tails and occasional extreme outliers (e.g., negative WTI prices in April 2020). A Gaussian assumption may underestimate tail risk. Future work could explore Student-t or mixture distributions.

**Assumption 3: Independence of Observations**
- We assume that daily price observations are conditionally independent within regimes after accounting for change points.
- **Limitation**: Oil prices exhibit autocorrelation and momentum effects; this assumption simplifies the model but may overlook short-term dependencies. Time series models (e.g., ARIMA or GARCH) could be incorporated for robustness.

---

### 2.2 Change Point Model Assumptions

**Assumption 4: Discrete Change Points**
- The model assumes that structural breaks occur at discrete time points, causing instantaneous shifts in parameters.
- **Limitation**: In reality, transitions may be gradual (e.g., OPEC policy changes take time to affect markets). Discrete change points are approximations of more complex, continuous processes.

**Assumption 5: Number of Change Points**
- The model either specifies a fixed number of change points or uses model comparison techniques to infer the optimal number.
- **Limitation**: Misspecification of the number of change points can lead to over-fitting (too many) or under-fitting (too few). Sensitivity analysis is essential.

**Assumption 6: Prior Distributions**
- Weakly informative priors are used for change point locations and regime parameters to allow the data to dominate inference.
- **Limitation**: Prior choices inevitably influence posteriors, especially in regions with sparse data. Sensitivity analysis will assess robustness to prior specifications.

---

## 3. Data Limitations

### 3.1 Price-Only Data

**Limitation 1: Univariate Analysis**
- This analysis relies solely on Brent crude oil prices without incorporating supply data, demand indicators, inventory levels, geopolitical indices, or macroeconomic variables.
- **Implication**: The model identifies *when* structural breaks occurred but provides limited insight into *why* without external context. Event alignment is performed post-hoc and is inherently subjective.

**Limitation 2: Market-Specific Focus**
- Brent crude is one benchmark among several (WTI, Dubai, etc.). Price dynamics may differ across benchmarks due to regional factors, quality differences, and transportation costs.
- **Implication**: Findings may not generalize to other crude oil benchmarks or energy commodities.

---

### 3.2 Temporal Coverage and Granularity

**Limitation 3: Historical Data Begin in 1987**
- The dataset starts in May 1987, missing earlier oil shocks (e.g., 1973 OPEC embargo, 1979 Iranian Revolution).
- **Implication**: Long-term historical context is incomplete. Comparisons to pre-1987 events are not possible.

**Limitation 4: Daily Frequency**
- While daily data capture short-term volatility, they may also introduce noise and make long-term trend identification more challenging.
- **Implication**: Weekly or monthly aggregation could improve signal-to-noise ratio but would sacrifice temporal precision for change point detection.

---

## 4. Interpretation Limitations

### 4.1 Correlation vs. Causation

**Critical Limitation: Statistical Association is Not Causation**
- Detected change points indicate statistical breaks in price behavior, but they do not prove that a specific event *caused* the break.
- **Why This Matters**: 
  - Multiple events often occur in close proximity (e.g., geopolitical tensions and OPEC decisions).
  - Markets anticipate events, meaning price changes may precede official event dates.
  - Unobserved factors (e.g., speculative trading, policy announcements) may drive breaks.
- **Recommendation**: Results should be interpreted as *potential associations* and supplemented with domain expertise, qualitative analysis, and additional data sources.

---

### 4.2 Risk of Over-Attribution

**Limitation 5: Event Selection Bias**
- The event dataset is curated based on historical prominence and expert judgment, which may introduce selection bias.
- **Implication**: Detected change points may be attributed to well-known events, while lesser-known but equally impactful factors are overlooked.

**Limitation 6: Temporal Matching Challenges**
- Matching change points to events within a ±30-day window is somewhat arbitrary.
- **Implication**: Some change points may be spuriously linked to nearby events, while true drivers remain unidentified.

---

## 5. Model and Methodological Limitations

### 5.1 Computational Constraints

**Limitation 7: MCMC Convergence**
- Bayesian inference via MCMC requires careful tuning and diagnostic checks. Non-convergence or poor mixing can invalidate results.
- **Mitigation**: Report R-hat statistics, effective sample sizes, and trace plots for transparency.

**Limitation 8: Computational Cost**
- High-dimensional change point models with many potential breaks can be computationally expensive.
- **Implication**: May limit the complexity of models that can be explored within reasonable time frames.

---

### 5.2 External Validity

**Limitation 9: Historical Analysis vs. Forecasting**
- This analysis is retrospective and identifies historical change points. It does not provide predictive models for future price movements.
- **Implication**: Results should inform strategic planning but not be used as standalone forecasting tools.

**Limitation 10: Generalizability to Other Commodities**
- Findings are specific to Brent crude oil and may not apply to other energy markets (natural gas, coal) or commodities (metals, agricultural products).

---

## 6. Communication and Use-Case Limitations

### 6.1 Audience-Specific Considerations

**For Policymakers:**
- Avoid over-reliance on statistical findings without considering geopolitical nuance and real-time intelligence.
- Change points indicate potentially important moments for policy intervention but require complementary political and economic analysis.

**For Investors:**
- Statistical change points do not provide actionable trading signals. Market timing based solely on historical breaks is risky.
- Results should inform long-term portfolio strategy and risk management, not short-term speculation.

**For Energy Companies:**
- Detected breaks reflect historical volatility but do not guarantee future patterns will repeat.
- Operational decisions should integrate these insights with supply-demand fundamentals, technological trends, and regulatory changes.

---

## 7. Recommendations for Mitigating Limitations

1. **Multivariate Extensions**: Incorporate supply, demand, and macroeconomic variables to improve causal inference.
2. **Alternative Distributions**: Test Student-t or skewed distributions to better capture tail risk.
3. **Robustness Checks**: Conduct sensitivity analyses on prior choices, time windows, and event definitions.
4. **Cross-Validation**: Where feasible, validate findings against alternative datasets (e.g., WTI prices, regional benchmarks).
5. **Expert Consultation**: Engage geopolitical analysts and energy economists to provide qualitative validation of detected change points.
6. **Transparent Reporting**: Clearly communicate uncertainty intervals and avoid deterministic language.

---

## 8. Conclusion

This Bayesian Change Point Analysis is a powerful tool for identifying structural breaks in Brent oil prices and contextualizing them within historical events. However, it is essential to recognize its assumptions and limitations. Results should be interpreted as **exploratory and indicative**, not definitive or causal. Sound decision-making requires integrating statistical findings with domain expertise, real-time market intelligence, and a clear understanding of the inherent uncertainties in complex systems.

---

**Document Version**: 1.0  
**Last Updated**: February 9, 2026  
**Prepared By**: Senior Data Scientist, Birhan Energies
