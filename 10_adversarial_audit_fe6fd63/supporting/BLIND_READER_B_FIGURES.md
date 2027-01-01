# Blind reader B: Figures 3 and 6 of the ORB paper, measured

*Supporting file of the audit of 1 January 2027. This reader was a separate context of a Claude model. It was given the paper only, and was not told any earlier count or conclusion. Not an independent third party. Local folder names are replaced by SOURCE, WORK and TOOLS. The images extracted from the paper are not kept here. Before publication the reader's word-for-word quotations from the paper were put into reported speech, with the page kept; no finding or number changed.*

---

# Figure 3 (QQQ) and Figure 6 (TQQQ) of "Can Day Trading Really Be Profitable?" — independent measurement (agent B)

Source: `SOURCE/Can-Day-Trading-Really-Be-Profitable.pdf` (18 pages; "This Version: September 22, 2025").
Everything below was produced in `WORK/`. No network, no other folder read.
Labels: **MEASURED** (script + numbers), **TEXT** (page), **INFERRED** (my reasoning; may be wrong).

Coordinates: pixel column k covers [k,k+1), row y covers [y,y+1) ("edge coordinates"); "row-centre" = edge − 0.5.

## 0. What a bar means (TEXT)

- p.5: enter at the open of the second 5-minute candle in the direction of the first; no trade if the first candle is a doji; stop at the first candle's low (long) / high (short); `$R = P − StopPrice`; target 10R, else exit at the close; start $25,000, max leverage 4x, commission $0.0005/share; size `Shares = int[min(A×0.01/$R, 4×A/P)]`.
- p.6 Table 1, note to the Entry row: the authors say that they assumed fills without slippage. p.14 says again that the model assumed none. p.16 lists slippage, which it explains as stops that are not executed properly, as an operational risk outside the model.
- p.8: the text counts 1,795 trades; Win Rate 24%; average PnL 0.13R; it says that the largest daily loss was capped at −1R and was slightly larger because of commissions; profits capped at 10R. Footnote 3 (p.8): trades were often not full size because of the leverage cap, so that losses were usually a fraction of 1R, and the footnote points to Figure 3.
- p.10: about 60% of QQQ trades had exposure 40% below the unconstrained size. p.11: for TQQQ average PnL 0.18R; only 10% of days capped, reduction about 30%.
- Captions: Fig. 3 (p.8) is described as the daily PnL in units of risk for QQQ, with the conditions of Table 2; Fig. 6 (p.12) the same for TQQQ, without the reference to a table. Both x-axes are labelled "trade #", both y-axes "R", and the title speaks of the history of PnL in R.
- INFERRED from the sizing formula: PnL is normalised by 1% of the account, so a stop-out shows −1R only when the trade was full size, i.e. when `$R ≥ P/400` (0.25% of price). A leverage-capped stop-out shows `−400·$R/P`, anywhere between 0 and −1R.

## 1. Raster or vector; size; days per column

MEASURED (`pdfobj.py`, `pagecontent.py`, `extract_img.py`, `ticks.py`, `geom2.py`):

| | Figure 3 (QQQ) | Figure 6 (TQQQ) |
|---|---|---|
| PDF object | image XObject 160 (page obj 168, `/Im5`) | image XObject 195 (page obj 209, `/Im8`) |
| Encoding | 8-bit RGB, Flate + PNG predictor (lossless) | same |
| Native size | 2127 × 975 px | 2125 × 978 px |
| Vector content on the page | none for the figure (page has 1 path op = footnote rule) | none (0 path ops) |
| Axes frame (line centres) | cols 142..2123, rows 58..831 | cols 142..2121, rows 58..833 |
| Plot area | 1981 × 773 px | 1979 × 775 px |
| x ticks 0,200,...,1600 | cols 142,362,583,804,1025,1246,1466,1687,1908 | cols 142,362,583,803,1024,1244,1465,1686,1906 |
| px per trade (fitted) | 1.10387 | 1.10276 |
| right frame in trade units | 1794.9 (so x-limit = 1795) | 1795.0 |
| bar width | 0.80 of pitch = 0.883 px | 0.882 px |

- The figures are lossless rasters (they look like MATLAB exports at 300 px/inch: 510.48 pt × 234 pt image matrix for 2127 × 975 px). The rendering is anti-aliased with 8 coverage levels per pixel: bar colour is exactly (0,114,189) blended over white in steps of 1/8 (`rowprof.py`).
- The x-axis is "trade #", not a date axis. It runs 0..1795 in both figures and there are bars right up to the frame in both. TEXT p.8 gives 1,795 trades for QQQ; no count is given for TQQQ. INFERRED: the NYSE had 1,795 sessions from 4 Jan 2016 to 17 Feb 2023 (my own holiday list in `floor.py`, typed from memory), so every session appears to have a slot, including days with no trade.
- One day therefore occupies 1.104 pixel columns (0.906 days per column). A bar is 0.88 px wide with a 0.22 px gap. From the fitted geometry 1356 of 1795 bars straddle two pixel columns and about 1170 of the ~1980 columns receive ink from two different days (`runs.py`). Bar 1795 lies under the right frame line and is not visible.

## 2. Vertical scale

MEASURED (`ticks.py`, `tickraw.py`, `yscale.py`). Tick rows (line centres) for R = 11,10,...,−2:

- Fig. 3: 58,117,177,236,296,355,415,474,534,593,653,712,772,831
- Fig. 6: 58,117,177,237,296,356,416,475,535,595,654,714,774,833

Ticks are snapped to whole pixels, so each is only good to ±0.5 px. Requiring one straight line to round to all 14 rows gives:

| | Fig. 3 | Fig. 6 |
|---|---|---|
| px per 1R | 59.46..59.54 (59.50 ± 0.04) | 59.64..59.69 (59.66 ± 0.03) |
| 0R, row-centre | 712.00..712.50 | 713.83..714.17 |
| −1R, row-centre | 771.50..772.00 | 773.50..773.83 |
| 1 px in R | 0.0168 | 0.0168 |

Resolution:
- By eye or by whole pixels: 1 px = 0.017R.
- Using the anti-aliasing, the end of an individual bar can be placed to about 1/8 px = 0.002R relative to other bars (spread of the QQQ floor is 0.13 px rms, see 4).
- Absolute position relative to the −1R level is limited by tick snapping: ±0.25 px = ±0.004R (Fig. 3), ±0.17 px = ±0.003R (Fig. 6), plus an unknown rasteriser convention that could add up to about half a pixel. I would not claim better than ±0.01R absolute.

## 3. How many days end at about −1R

### Method (MEASURED; `decode.py`, `summarize.py`, `inkcount.py`, `runs.py`, `sens.sh`)

1. Bar coverage of every pixel in eighths from the colour, `(B−G)·8/75`, corrected for the semi-transparent red "Average Loss" line (alpha 0.35/0.70/0.35 on three rows).
2. Geometry fit: bar i centred at `142.5 − 0.281 + i·pitch`, width 0.8·pitch, 8 sub-samples per pixel. This reproduces the row of "all bars present" with 0.1–0.4% of samples unexplained; moving the offset by 1/16 px quadruples the misfit, so the fit is sharp.
3. Per row, a Viterbi pass along the chain of 1,795 bars assigns the observed coverage to individual bars; each bar's depth is the number of covered rows plus the fraction in its last row. Output: `f3_trades.tsv`, `f6_trades.tsv`.
4. Checks that do not depend on step 3:
   - "ink count" = total coverage in a row ÷ 7.06 samples per bar = number of bars reaching that row.
   - Share of winners among visible bars: 24.2% (Fig. 3), 24.5% (Fig. 6); TEXT p.8 says 24% for QQQ.
   - Mean decoded loss −0.724R vs the drawn Average Loss line at −0.735R (Fig. 3); −0.974R vs −0.972R (Fig. 6).
   - Decode residual about 1% of the ink per row.

### Results

| | Fig. 3 (QQQ) | Fig. 6 (TQQQ) |
|---|---|---|
| bars visible below zero (losers) | 1343 | 1343 |
| bars visible above zero | 429 | 434 |
| no visible bar (abs PnL below about 0.03R) | 24 | 21 |
| bars ending at the −1R floor or beyond | **491** (490 in the floor cluster + 1 outlier) | **1178–1186** (includes 3 bars beyond −1.10R) |
| bars ending just above the floor | 16 between −0.98R and −1.00R | 20 hidden under the red line, somewhere between −0.95R and −1.00R |
| loss ≤ −0.97R / ≤ −0.95R / ≤ −0.90R | 512 / 525 / 562 | 1197 / 1202 / 1218 |
| ink count at −0.97R (Fig. 3) / −0.94R (Fig. 6) | 515 | 1204 |
| bar-width sensitivity (0.79..0.81) | 489..494 | 1179..1187 |

Best estimate and honest range for "ends at about −1R":
- **Figure 3: about 490, range 480–500** for the cluster at −1.00R; about 510–525 if "about" is stretched to −0.97R or −0.95R.
- **Figure 6: about 1180, range 1160–1200.**

### What can and cannot be defended

- No exact count of days can be defended from either figure. The numbers above rest on an inferred rendering model (bar width, sample pattern, offset) that reproduces the image to about 1%, on a threshold for "about −1R", and on pixels hidden by the red line (Fig. 6: it sits on top of the floor), the tick marks and the frame. A count good to roughly ±2% is the most the figures support.
- A count of pixel columns that reach −1R is not a count of days. At the row just above the floor (`runs.py`, row 770):
  - Fig. 3: 750 columns show any bar colour, 546 are at least half covered, the per-trade decode gives 507 bars, the ink count 515.
  - Fig. 6: 1590 columns, 1304 at least half covered, 1206 bars decoded, ink count 1204.
  - So column counts overstate the number of days by 6–8% (half-coverage threshold) to 32–46% (any colour), and the answer depends on the threshold chosen.
- Adjacent bars do not overlap, but the 0.22 px gap is smaller than a pixel, so neighbouring stop-outs merge into solid blocks. Counting visible "spikes" is hopeless: at that row there are only 215 (Fig. 3) and 248 (Fig. 6) connected runs. Only the coverage level (6/8 or 7/8 rather than 8/8) shows that a block consists of separate days.
- In Fig. 3 a bar at −1R is a full-size stop-out only. Leverage-capped stop-outs end above −1R and cannot be told apart from end-of-day exits at a loss (TEXT footnote 3, p.8). The figure therefore cannot give the number of stop-outs, only the number of full-size ones. The same applies to the roughly 10% of capped days in Fig. 6.

## 4. Do the bars stop exactly at −1R?

### The figure shows (MEASURED; `floor.py`, `floor_output_f3.txt`, `floor_output_f6.txt`)

**Figure 3 (QQQ).** The 490 floor bars end at edge rows 772.25..773.00: mean 772.51, sd 0.13 px (0.002R). The −1R level is at edge 772.00..772.50. The floor is therefore at −1.000R to −1.009R (centre −1.004R), i.e. between 0 and 0.5 px beyond −1R, and flat. No bar other than the outlier is more than 1.0 px (0.017R) beyond −1R. The floor is 0.2 px deeper in Jan–May 2016 (mean 772.70) than in 2020–2022 (772.45–772.49); this is at the limit of what the anti-aliasing gives and I treat it as suggestive only.

**Figure 6 (TQQQ).** The floor is not flat. Median excess beyond −1R by trade number:

| trades | 1–200 | 201–300 | 301–400 | 401–500 | 501–1000 | 1001–1200 | 1201–1600 | 1601–1700 | 1701–1795 |
|---|---|---|---|---|---|---|---|---|---|
| median excess (R) | 0.048–0.050 | 0.041 | 0.031 | 0.025 | 0.014–0.016 | 0.006–0.008 | 0.004–0.006 | 0.006 | 0.008 |

(±0.003R common calibration uncertainty.) In the first 300 trades individual bars reach −1.03R to −1.12R. Counts beyond the upper bound of the −1R level: 589 bars by more than 0.5 px, 328 by more than 1 px, 148 by more than 2 px, 64 by more than 3 px (0.05R), 25 by more than 4 px (0.067R).
The 10R winners fall short of 10R by a similar amount in the same early period (tops at rows 120–124 = 9.88–9.95R for trades near 18–22, 51, 95, 122, 208; `tops.py`), while later ones reach row 117–118.

### Resolution converted to price

TEXT gives no typical stop distance for the base strategy. What I used:
- INFERRED from the p.5 formula: a −1R bar requires `$R ≥ 0.25%` of price.
- TEXT p.14: TQQQ about $25 in February 2023.
- Assumed from memory, not in the paper: QQQ about $105 in early 2016 and about $300 in early 2023.
- INFERRED from Fig. 6: if the excess is the round-trip commission ($0.001/share ÷ $R), the February 2023 median excess of 0.008R implies a typical TQQQ stop of about $0.13 (0.5% of $25).

| | 1 px (0.0168R) in price | 1 cent in R / px | round-trip commission in R / px |
|---|---|---|---|
| QQQ 2016, full-size trade, $R ≥ $0.26 | ≥ 0.44 cent | ≤ 0.038R / ≤ 2.3 px | ≤ 0.004R / ≤ 0.23 px |
| QQQ 2023, full-size trade, $R ≥ $0.75 | ≥ 1.3 cent | ≤ 0.013R / ≤ 0.8 px | ≤ 0.0013R / ≤ 0.08 px |
| TQQQ Feb 2023, $R about $0.13 | 0.22 cent | 0.077R / 4.6 px | 0.008R / 0.5 px |

- Commission: not visible in Fig. 3 at pixel level (at most a quarter of a pixel). In Fig. 6 it is visible and is the natural reading of the excess that shrinks as the price rises, matched by the shortfall of the 10R winners. INFERRED: the size of the early excess (0.05R) needs stop distances of about 2 cents, i.e. split-adjusted TQQQ prices of a few dollars in 2016; the paper does not say which prices were used.
- One or two cents beyond the stop price:
  - Fig. 6: would be 5–9 px in 2023 and far more earlier. Nothing like that is present apart from trade 1002. A uniform overshoot of a cent is excluded for TQQQ, within the assumption about stop distance.
  - Fig. 3: two cents would be 1.6–4.6 px for trades with the smallest qualifying stops and would make the floor ragged, because the same cents are a different fraction of R on each day. The floor is smooth to 0.13 px, so a uniform two-cent overshoot is not compatible with it. One cent on days with wide stops (under 1 px) cannot be excluded.

### What the flat floor is evidence of

- The figure shows that the backtest books full-size stop-outs at −1R to within about 0.01R (Fig. 3), or −1R plus an amount that behaves like commission (Fig. 6).
- TEXT says why: the model assumes no slippage (p.6, p.14).
- So the floor is evidence about the simulation's assumption (exits booked at the stop price), and it agrees with the text. It is not evidence that real orders would be filled at the stop price, and it is not evidence against it either: the figure contains no fills. On the question of real execution it is not decisive.

## 5. Losses visibly beyond −1R

MEASURED (`floor.py`; crops `f3_outlier_trade1057.png`, `f6_outlier_trade1002.png`, `f6_zoom_left.png`):

| Figure | trade # | size | confidence | date if trade # = session number from 4 Jan 2016 (INFERRED) |
|---|---|---|---|---|
| 3 (QQQ) | 1057 (cols 1308–1309, a single 7/8-px bar) | runs into the bottom frame at −2R: loss ≥ 1.97R, true size unknown because the axis clips it | existence and position: high; size: lower bound only | 16 March 2020 |
| 6 (TQQQ) | 1002 (cols 1246–1247) | −1.48R (±0.01) | high | 24 December 2019 |
| 6 (TQQQ) | 115 | −1.12R | high that it is beyond −1.1R | 16 June 2016 |
| 6 (TQQQ) | 15 | −1.10R | same | 25 January 2016 |
| 6 (TQQQ) | 211 bars more than 1.5 px (0.025R) beyond −1R, all but 9 of them in trades 1–500; 64 of these beyond 0.05R | −1.03R to −1.10R | high as a population, ±0.01R per bar | January 2016 to December 2017 |

- Fig. 3 has no population of small overshoots: apart from trade 1057 every floor bar is within 1 px of −1R.
- Fig. 6 has many small overshoots (see section 4).
- The trade number is good to the bar (fit error well under one bar). The date mapping is an inference: it needs the series to be one slot per NYSE session starting 4 Jan 2016. Support: 1,795 slots = 1,795 sessions, and 5 slots (190, 509, 679, 898, 1023) have no visible bar in both figures, against 0.3 expected by chance.
- On slot 1057 Fig. 6 shows a gain of about +6.9R (`colprof.py`, `f6_trade1057_gain.png`) while Fig. 3 shows the ≥2R loss. On slot 1002 Fig. 3 shows −0.87R.
- TEXT: the only explanation offered for losses beyond −1R is commissions (p.8, the sentence on the cap at −1R). Nothing in the paper explains a loss of 1.5R or of 2R and more; the two outliers are not mentioned.

## 6. Figure or caption against the text

1. p.8 says the maximum daily loss is capped at −1R, slightly larger through commissions. Fig. 3 has one loss of at least 2R (clipped by the axis) and Fig. 6 one of −1.48R. A commission of $0.0005/share cannot produce either.
2. The y-axis lower limit of −2 cuts off the largest loss in Fig. 3, so the figure cannot show the maximum loss it is cited for.
3. Fig. 3's caption (and p.5) point to "Table 2" for the conditions; Table 2 (p.13) is performance statistics, the conditions are in Table 1 (p.6).
4. Axis says "trade #", caption says "daily PnL", text says 1,795 trades. The axis has 1,795 slots, equal to my count of sessions, and 21–24 slots per figure show no bar. INFERRED: the "1,795 trades" is a count of days, including days with no trade or near-zero PnL. The text says doji days are skipped but gives no number.
5. The slightly larger loss that p.8 puts down to commissions is not visible in Fig. 3 at pixel level, and in Fig. 6 the excess reaches 0.05–0.12R in 2016, which is more than slight.
6. Consistent with the text: 10R cap (no bar above 10R in either figure), Win Rate 24%, AveragePnL lines at 0.12R and 0.18R (text 0.13 and 0.18), losses that are usually a fraction of 1R in Fig. 3 (849 of 1343 losers are above −0.99R).

## Could not be determined

- The exact number of −1R days (only to about ±2%), and the number of stop-outs of any size.
- The true size of the Fig. 3 outlier (axis clipped at −2R).
- Calendar dates: the paper gives no date axis; the mapping above is inferred.
- Whether the Fig. 6 excess is commission: inferred from its pattern; the paper does not state the prices (adjusted or not) or the stop distances.
- Absolute position of the QQQ floor to better than about ±0.01R; hence whether the QQQ floor includes the commission.
- What caused the two outliers.
- Anything about real fills.

## Files

Scripts: `pdfobj.py`, `pagecontent.py`, `extract_img.py`, `text.swift`, `pdfpng.swift`, `crop.swift`, `rawcrop.py`, `axes.py`, `ticks.py`, `tickraw.py`, `rowprof.py`, `grid.py`, `geom.py`, `geom2.py`, `yscale.py`, `figlib.py`, `decode.py`, `summarize.py`, `inkcount.py`, `runs.py`, `floor.py`, `tops.py` (args: prefix, max row, min row), `colprof.py`, `sens.sh`.
Outputs: `paper_text.txt`, `img160.png/.rgb` (Fig. 3 native), `img195.png/.rgb` (Fig. 6 native), `f3_trades.tsv`, `f6_trades.tsv`, `summary_output.txt`, `floor_output_f3.txt`, `floor_output_f6.txt`, `checks_output.txt`.
Crops: `page_p8.png`, `page_p12.png`, `f3_zoom_left.png`, `f6_zoom_left.png`, `f6_zoom_right.png`, `f3_floor_mid.png`, `f6_floor_mid.png`, `f3_outlier_trade1057.png`, `f6_outlier_trade1002.png`, `f6_trade1057_gain.png`.
