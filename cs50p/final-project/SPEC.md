# BTC Reality Check: Research Specification

Daniel · v1.0 · December 30, 2026

This specification is fixed before any strategy performance is computed, as recorded by the git tag `spec-v1.0`. Subsequent changes are entered in the change log (section 10) with their date and rationale.

## 1. Research question

Do classic trend-following rules add value on Bitcoin relative to buy and hold, or is their measured performance attributable to chance, omitted costs and parameter selection?


## 2. Hypotheses and thresholds

**Common terms**

- **Design period:** January 1, 2013 to December 31, 2025. Verdicts depend exclusively on this period.
- **Base case:** 25 bps per side, fill at the next open, mean bootstrap block of 20 days.
- **Economic significance:** whether the size threshold below is met. **Statistical significance:** what the 95% interval supports.
- H1 and H2 are evaluated on one **canonical variant** per family (MA 50/200, momentum 365 and breakout 55/20), each with a separate verdict.

### H1, risk: trend rules reduce maximum drawdown

Both economic conditions are required:

$$MDD_{rule} \le 0.75 \times MDD_{BH} \qquad \text{and} \qquad MDD_{rule} < MDD_{scaled}$$

`scaled` is buy and hold at the same volatility as the rule (section 6). The second condition distinguishes market timing from a mere reduction in Bitcoin exposure. The factor 0.75 requires a drawdown reduction of at least 25%, the minimum considered economically material.

| Verdict | Condition |
| --- | --- |
| Supported | Both conditions hold, and the 95% intervals for $MDD_{rule}-MDD_{BH}$ and $MDD_{rule}-MDD_{scaled}$ are entirely below 0 |
| Inconclusive | Both conditions hold, but at least one interval includes 0 |
| Rejected | At least one condition fails |

### H2, return: no clearly higher net Sharpe than buy and hold

Let $\Delta = SR_{rule} - SR_{BH}$, with 95% interval $[L, U]$ and an economic margin of 0.20 (annualized), the smallest advantage considered sufficient to justify active trading.

| Verdict | Condition |
| --- | --- |
| Supported (no meaningful advantage) | $U < 0.20$ |
| Rejected (rule is clearly better) | $\Delta \ge 0.20$ and $L > 0$ |
| Inconclusive | Anything else |

**Expected power.** To a first approximation, $SE(\Delta) \approx \sqrt{2(1-\rho)/T}$, where $T$ is measured in years. Assuming a correlation of $\rho = 0.7$ and $T = 13$ years, the 95% half-width is approximately 0.4, so an inconclusive verdict is likely. A non-significant difference is not evidence of no difference.

### H3, overfitting: the best variant's edge is mostly explained by the search

- Edge series: $x_t = r_{variant,t} - r_{BH,t}$.
- Winner: among all N = 27 variants, the one with the highest Sharpe of $x$ in the design period.
- Luck benchmark (expected maximum Sharpe across N trials without skill):

$$SR_0 = \sqrt{V}\left[(1-\gamma)\,\Phi^{-1}\!\left(1-\tfrac{1}{N}\right) + \gamma\,\Phi^{-1}\!\left(1-\tfrac{1}{Ne}\right)\right]$$

- Deflated Sharpe Ratio:

$$DSR = \Phi\!\left(\frac{(\widehat{SR}-SR_0)\sqrt{n-1}}{\sqrt{1-\gamma_3\widehat{SR}+\frac{\gamma_4-1}{4}\widehat{SR}^2}}\right)$$

Here, $\widehat{SR}$ is the winner's daily (not annualized) Sharpe of $x$, and $V$ is the variance of that Sharpe across the 27 variants. $\gamma \approx 0.5772$, $\gamma_3$ is the skewness and $\gamma_4$ the kurtosis (normal = 3) of the winner's $x$, and $n$ is the number of daily observations.

| Verdict | Condition |
| --- | --- |
| Supported | $SR_0/\widehat{SR} > 0.5$ and $DSR < 0.95$ |
| Rejected | $SR_0/\widehat{SR} \le 0.5$ and $DSR \ge 0.95$ |
| Inconclusive | Only one of the two conditions points to overfitting |
| No apparent edge | $\widehat{SR} \le 0$: there is nothing to deflate |

The 0.5 threshold marks the point at which the luck benchmark accounts for more than half of the observed Sharpe; 0.95 is the conventional confidence level.

## 3. Data

- Bitstamp BTC/USD 1-minute candles from Kaggle (mczielinski), licensed under CC BY-SA 4.0. Source: [https://www.kaggle.com/datasets/mczielinski/bitcoin-historical-data](https://www.kaggle.com/datasets/mczielinski/bitcoin-historical-data)
- The downloaded source file is `btcusd_1-min_data.csv`. The frozen dataset is `btcusd_1-min_data_frozen_2026-12-31.csv`.
- Download timestamp: January 1, 2027, 10:29 a.m. (America/Guayaquil, UTC−05:00). The frozen dataset was created on January 1, 2027, at 10:41 a.m. (America/Guayaquil, UTC−05:00).
- The frozen dataset includes observations through December 31, 2026, 23:59 UTC. Observations after this cutoff are excluded.
- Original dataset: 7,890,030 rows. Frozen dataset: 7,889,759 rows. The 271 observations after the cutoff are excluded.
- Original file SHA-256: `e9a607fd45ce49022f151c892f16fbf7f0aae20f085e2041a669c4cc6437b8b9`.
- Frozen file SHA-256: `a75ca6b76300de9c656cf26ff3bd6b2735f057b4ac94e63a074164c1db37674d`.
- Cleaning: exact duplicate rows and invalid rows are removed; for conflicting timestamps the last valid row is kept. A Coinbase close difference above 1% counts as material.
- Daily UTC bars: first open, maximum high, minimum low, last close and summed volume.
- Days with missing minutes are reported. For days without any price, the last close is carried forward and pending orders move to the next available open.
- **Data validation requirement:** daily closes must be compared with Coinbase BTC-USD over the overlapping period, and material discrepancies must be reported. This comparison has not yet been run; no Coinbase cross-validation result is claimed.
- **Observed coverage:** 5,479 calendar days, from January 1, 2012 to December 31, 2026. There are 5,478 complete days, one partial day and no empty days, corresponding to one missing minute.
- The only partial day is January 1, 2012. The missing observation is 00:00 UTC; the first available observation is 00:01 UTC. No price or volume is imputed for this missing minute.
- **Warm-up:** 2012. The longest lookback is 365 days, so the first signal comes at the close of December 31, 2012, and every rule starts on the same date.
## 4. Trading rules and parameter grid

$C_t$ is the daily close. The position $p_t$ is either 1 (all in Bitcoin) or 0 (all in cash).

| Family | Rule | Grid (days) | Variants |
| --- | --- | --- | --- |
| Moving average crossover | $p_t = 1$ if $SMA_s > SMA_l$, else 0 | $s \in \{5,10,20,50\}$, $l \in \{50,100,150,200\}$, $s<l$ | 15 |
| Time-series momentum | $p_t = 1$ if $C_t/C_{t-L} - 1 > 0$, else 0 | $L \in \{7,14,28,60,90,180,365\}$ | 7 |
| Channel breakout | Enter if $C_t$ is above the highest close of the previous $N$ days; exit if it is below the lowest close of the previous $M$ days; otherwise hold. The position is 0 before the first signal date | $(N,M) \in$ (10,5), (20,10), (55,20), (100,50), (200,100) | 5 |

**Why these values**

- Lookbacks go from about one week to one year. They are spaced approximately geometrically because neighbouring values define nearly identical rules.
- 50/200 is a widely used crossover, and 55/20 comes from the Turtle trading rules. 365 days matches the 12-month horizon in Moskowitz, Ooi and Pedersen (2012).
- No canonical setting was selected using Bitcoin results from this project.

## 5. Execution and costs

| Item | Assumption |
| --- | --- |
| Signal time | Close of UTC day $t$, using data up to that close |
| Execution | Open of day $t+1$ |
| Position | 100% or 0%, held until the signal changes; no leverage or shorting |
| Cost | $c$ times traded value on every entry and exit (fee plus slippage) |
| Cost levels | 0, 10, **25 (base)** and 50 bps per side |
| Cash | Earns 0%; the risk-free rate in the Sharpe is 0 |
| Start | A rule already long on the start date buys at that open and pays the cost; buy and hold does the same |
| End | Open positions are marked at the last close with no exit cost, for both rules and benchmark |

Equity is marked at each close. With $O_d$ as the open of day $d$, and $p_{old}, p_{new}$ as the positions before and after that open:

$$V_d = V_{d-1}\,\bigl[1+p_{old}(O_d/C_{d-1}-1)\bigr]\,\bigl[1-c\,|p_{new}-p_{old}|\bigr]\,\bigl[1+p_{new}(C_d/O_d-1)\bigr]$$

## 6. Testing methodology

**Benchmarks**

- Buy and hold.
- Scaled buy and hold: $r_{scaled} = w\,r_{BH}$, with $w = \sigma_{rule}/\sigma_{BH}$ over the same period. $w$ uses hindsight and rebalancing is free, so it serves only as a benchmark and is not a tradable strategy.

**Metrics**

- Daily return: $r_d = V_d/V_{d-1}-1$.
- Sharpe: $\text{mean}(r)/\text{sd}(r) \times \sqrt{365}$.
- Maximum drawdown: the largest fall of $V$ from its running peak, as a positive fraction.
- Additional metrics: CAGR, volatility, 95% daily historical VaR and Expected Shortfall, number of trades and time in the market.

**Bootstrap**

- Stationary bootstrap (Politis and Romano) with a mean block of 20 days, 10,000 resamples, a fixed seed and 95% percentile intervals.
- Resampling is paired: the rule and the benchmarks use the same resampled dates.
- For scaled buy and hold, $w$ is recomputed in every resample.

**Robustness (reported, never changes a verdict)**

- Cost levels of 0, 10 and 50 bps.
- Fill at the open of day $t+2$ (one full day of delay).
- Mean blocks of 5 and 60 days.
- Cash earning the 3-month US Treasury bill rate (FRED, DTB3), including the uninvested share of the scaled benchmark, with Sharpe ratios computed on excess returns.
- Net Sharpe for all 27 variants, to assess parameter stability.

If any robustness run would flip a verdict, the report states this alongside the verdict.

**2026 stress period**

The same frozen rules run continuously from 2025, so positions carry over. Metrics use 2026 returns only. This part is purely descriptive: no verdicts and no parameter changes.

## 7. Required tests

1. Changing prices after day $t$ never changes positions up to day $t$.
2. A toy price series computed by hand matches the engine, costs included.
3. Zero-cost buy and hold equals the price return from the first open to the last close.
4. With the same positions, a higher cost never gives a higher final equity.

## 8. Limits

- The 2026 period was already known when this specification was written and is therefore not a blind test. Earlier Bitcoin history is also widely known.
- A single asset with a short history does not support conclusions about other markets.
- A constant 25 bps does not reflect how costs changed over the years.
- The base case assigns no interest to cash and therefore ignores its opportunity cost.
- The bootstrap breaks up trends longer than its blocks, so the drawdown intervals are especially approximate.
- The 27 variants are correlated, so counting them as independent trials is an approximation.
- H1 and H2 give three verdicts each, with no multiple-testing correction across families.
- No result constitutes investment advice or a promise of returns.

## 9. Out of scope

Shorting, leverage, position sizing, other assets, and adding rules or parameters after results have been observed.

## 10. Change log

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-31 | Section 3: added rules for duplicate and invalid rows and a 1% materiality threshold for the Coinbase comparison | These rules were not previously stated; added before any performance was computed |
| 2027-01-01 | Section 3: recorded the downloaded dataset version, download and frozen-file creation timestamps, SHA-256 hashes, frozen cutoff, and observed daily coverage | Documented the exact dataset used and its observed completeness; the first minute of January 1, 2012 is absent from the source data; the independent Coinbase comparison remains pending |