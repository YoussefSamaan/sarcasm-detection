# What gets lost when we clean up sarcasm?

**McGill University · Group course project · December 2024**

Consider “Oh great, another delay!” Removing *oh* and the exclamation mark leaves the event intact, but changes how a reader might hear it. We asked whether text cleaning helps a classifier recognize sarcasm in comments it has never seen.

[Original course report](research/writeup.pdf) · [Team notebook](research/original.ipynb) · [Chart data](results/accuracy.csv)

![Reported generalization accuracy, including the two matched raw and fully preprocessed comparisons](results/accuracy.svg)

## Read the paired bars first

For logistic regression, the full pipeline reduced accuracy from **71.24% to 68.94%**. For random forest, it fell from **64.59% to 59.67%**. Those drops of 2.30 and 4.92 percentage points compare each model with itself. The full pipeline changes several things together, so these pairs alone cannot tell us which step caused the loss.

The report found that simpler changes such as lowercasing often preserved accuracy. Removing stop words hurt most among the steps discussed in §5.3. An informative follow-up would keep the same comments and model fixed and test the effect of retaining negations like *never* and *not*.

## What the split tests

We held out the most recent Reddit comments before shuffling the remaining material from Reddit, headlines and tweets for an 80/20 split. The held-out set tests transfer to later comments from a single source. It does not establish how the model would perform on an entirely new platform.

The model scores have different evaluation budgets. The report describes a smaller 32,000-sentence evaluation for o1 and a BERT checkpoint previously tuned on headlines. Treat the bars as a record of these experiments, not a controlled ranking of architectures.

## Rebuild the figure

Run `python3 plot.py` with Python 3.10 or newer. It reads values transcribed from §§4.1–4.2 of the original report. Blank cells mean no paired value was transcribed. The script requires no model downloads or API access.

This revisit adds a new visualization and interpretation. The notebook and PDF preserve the group submission. The original models have not been retrained for this revisit.
