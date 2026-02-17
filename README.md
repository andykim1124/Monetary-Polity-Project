Macroeconomic Shocks & Equity Market Risk writeup

Introduction
Monetary policy decisions by the Federal Reserve are announced approximately eight times per year and represent discrete changes in the expected path of interest rates. These announcements can affect financial markets not only through changes in asset prices, but also through changes in market uncertainty. This project examines how monetary policy rate announcements affect equity market volatility across different economic sectors.
Rather than focusing on the direction of stock prices, this analysis studies volatility, which captures the magnitude of uncertainty in equity returns. Using an event-study framework centered on Federal Open Market Committee (FOMC) announcement dates, I analyze how sector-level volatility evolves before and after monetary policy announcements and whether these responses differ across sectors with varying sensitivity to interest rates.

Data Equity

Data Sector-level equity data are constructed using Sector SPDR exchange-traded funds (ETFs), which provide liquid and well-defined exposure to the eleven Global Industry Classification Standard (GICS) sectors:
Information Technology (XLK)
Financials (XLF)
Energy (XLE)
Industrials (XLI)
Consumer Discretionary (XLY)
Consumer Staples (XLP)
Health Care (XLV)
Utilities (XLU)
Materials (XLB)
Real Estate (XLRE)
Communication Services (XLC)
Daily adjusted closing prices are used to account for dividends and stock splits, ensuring that return calculations reflect total returns to investors.
Interest Rate Data
Monetary policy conditions are measured using:
The Effective Federal Funds Rate (EFFR)
The 10-Year Treasury Yield
Daily rate changes are used to proxy for unexpected movements in interest rates around FOMC announcement dates.
Volatility Construction
Daily log returns are computed for each sector ETF. Volatility is measured as the rolling standard deviation of returns over 5-day, 20-day, and 60-day windows and is annualized using a √252 scaling factor.
To examine short-run changes in market uncertainty, I also construct changes in volatility (Δvol) by taking first differences of the rolling volatility series. These measures allow the analysis to focus on immediate responses to monetary policy announcements rather than persistent differences in volatility levels across sectors.
Volatility construction is kept separate from monetary policy identification to maintain a clean and transparent empirical pipeline.
Identification Strategy and Empirical Design
FOMC announcement dates are treated as exogenous policy events. For each sector ETF, an event-time variable is constructed measuring the number of days relative to the announcement date. This allows volatility behavior to be compared within a tight window around policy announcements.
Monetary policy “shocks” are proxied using daily changes in interest rates on FOMC announcement dates. By focusing on narrow event windows and discrete announcement dates, this approach reduces concerns that observed volatility movements are driven by slow-moving macroeconomic trends or omitted variables.
A key identifying assumption of the event-study design is that, absent the policy announcement, volatility would have followed similar trends in the pre-event period. This assumption is assessed visually using pre-announcement volatility behavior.

Event Study Results

Figure 1 plots average 20-day annualized equity volatility across all sectors around FOMC announcement dates. Volatility remains relatively flat in the days leading up to announcements, providing visual support for the parallel-trends assumption underlying the event-study design.
Following the announcement, volatility increases sharply, peaking several days after the event before gradually reverting toward baseline levels. This pattern suggests that monetary policy announcements generate short-run increases in market uncertainty rather than permanent shifts in volatility.
![Figure 1: Average equity volatility around FOMC announcements](figures/event_study_overall.png)

Heterogeneity Across Sectors
Figure 2 presents event-study results by sector group. Rate-sensitive sectors—such as financials, real estate, and utilities—exhibit larger post-announcement volatility responses compared to defensive sectors. Cyclical and growth-oriented sectors also display pronounced volatility spikes, reflecting their greater exposure to macroeconomic conditions.
These heterogeneous responses highlight that the impact of monetary policy announcements on volatility is not uniform across the equity market and depends on the underlying economic sensitivity of each sector.
![Figure 2: Equity volatility around FOMC announcements by sector group](figures/event_study_heter.png)


Robustness: Changes in Volatility

Summary statistics for changes in volatility indicate that average daily changes are close to zero but exhibit substantial dispersion. For the 20-day volatility measure, the mean daily change is approximately 0.00004 with a standard deviation of 0.027, while minimum and maximum values range from approximately −0.22 to +0.72. The 60-day volatility changes display similar fat-tailed behavior with a standard deviation of approximately 0.022.
These results suggest that while volatility does not permanently increase following policy announcements, certain events generate large and asymmetric responses. This pattern is consistent with the interpretation that markets respond primarily to unexpected components of monetary policy announcements, with effects varying across sectors and economic regimes.

Limitations

This analysis relies on daily data and therefore cannot capture intraday market reactions to policy announcements. Additionally, interest rate changes may partially reflect market anticipation prior to announcements, potentially attenuating measured shock effects. Finally, sector ETFs provide broad exposure but may mask firm-level heterogeneity within sectors.

Conclusion

This project provides evidence that monetary policy announcements are associated with short-run increases in equity market volatility, with effects that differ meaningfully across sectors. The event-study results support the interpretation that monetary policy shocks affect market uncertainty rather than simply inducing price movements, and that rate-sensitive and cyclical sectors are particularly exposed to policy-driven volatility.


