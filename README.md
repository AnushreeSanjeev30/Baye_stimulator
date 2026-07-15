# Bayes lab

A small toolkit for building intuition about Bayes' theorem, built around
Kahneman & Tversky's classic **"Steve the librarian"** experiment on
base-rate neglect.

## The experiment

Participants read a personality sketch:

> Steve is very shy and withdrawn, invariably helpful but with little
> interest in people or in the world of reality. A meek and tidy soul, he
> has a need for order and structure, and a passion for detail.

Then they're asked: is Steve more likely a **librarian** or a **farmer**?

Most people say librarian — the sketch matches the librarian *stereotype*
closely. But they ignore the **base rate**: farmers vastly outnumber male
librarians in the population. Even though the description fits a librarian
better, there are so many more farmers that Steve is still statistically
more likely to be a farmer. This is the **representativeness heuristic**
overriding correct probabilistic reasoning — and Bayes' theorem is exactly
the tool that corrects it.

```
P(H | E) = P(E | H) · P(H) / P(E)
```

## What's in this repo

| File | What it does |
|---|---|
| [`bayes_librarian_farmer.py`](./bayes_librarian_farmer.py) | Computes and plots the librarian/farmer case: base rate alone, the "intuitive" (base-rate-ignoring) guess, and the correct Bayesian posterior. |
| [`bayes_lab.html`](./bayes_lab.html) | An interactive, browser-based study tool. Three scenarios (librarian/farmer, a medical-test example, and a fully custom one), live sliders for the prior and likelihoods, a 100-cell natural-frequency grid, and a side-by-side of gut instinct vs. the correct posterior. No build step, no dependencies. |


## Running the Python script

Requires only `matplotlib`.

```bash
pip install matplotlib
python bayes_librarian_farmer.py
```

Edit the numbers in `main()` to try different base rates or likelihoods.
It prints the base rate, the intuitive (biased) guess, and the correct
Bayesian posterior, then saves a comparison bar chart.

## Using the interactive tool

Just open `bayes_lab.html` in any browser — it's a single self-contained
file. To publish it live via **GitHub Pages**:

1. Push this repo to GitHub
2. Go to **Settings → Pages**
3. Under "Source," pick your branch and root folder, then save
4. Your tool will be live at `https://<username>.github.io/<repo>/bayes_lab.html`

The "custom" tab lets you plug in any hypothesis-vs-evidence situation —
medical screening, spam filters, fraud detection, hiring pipelines — by
setting your own prior and likelihoods.

## Background

- Kahneman, D., & Tversky, A. (1973). *On the psychology of prediction.*
  Psychological Review, 80(4), 237–251.
- Kahneman, D. (2011). *Thinking, Fast and Slow.* (Chapter 16 covers this
  example directly.)
- The natural-frequency grid visualization is inspired by Gerd Gigerenzer's
  work on making Bayesian reasoning intuitive through frequency formats
  rather than raw probabilities.

Feel free to use, adapt, and extend for teaching or self-study.
