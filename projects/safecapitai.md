# SafeCapitAI · What could the model know on decision day?

Our team built a monthly research workflow for a portfolio of ETFs. My part was to train the model and hand its scores to the portfolio component. Each score carried a decision time, a ticker and a model identifier so that a teammate could retrace an allocation.

### A month-end trap

A row can have a date in the past while its outcome is still in the future. Our signal used month-end information. The associated return ran from the next trading day's open to the next rebalance open. At a new month-end, the preceding signal's trade could still be open. Including its final return in training would give the model information it could not have had.

I checked when each label had matured, fitted preprocessing on the training observations and produced scores in chronological order. The final macro model pooled 20 ETFs. The portfolio component then combined its rankings with the team's relative-return strategy.

[Open a runnable Python example](../examples/label_cutoff.py) to see which trades are eligible as the decision date changes. This standalone portfolio illustration uses invented observations and the Python standard library.

### What the test showed

For the technology ETF XLK, the historical-mean forecast had a slightly lower prediction error than the Ridge model over the completed evaluation windows. A teammate could reproduce any score and inspect the resulting portfolio weight, but the XLK test gave us no basis to claim better return forecasts.

I also helped turn the workflow into an offline HTML demonstration and coordinated the presentation and recorded walkthrough.
