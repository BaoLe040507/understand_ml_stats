# Practical Statistics for Data Scientists — syllabus & progress tracker

Reconstructed from the book's official code repository
([gedeck/practical-statistics-for-data-scientists](https://github.com/gedeck/practical-statistics-for-data-scientists))
plus general knowledge of the 2nd edition's structure — this is **not** a
verbatim table of contents (some purely conceptual subsections with no
accompanying code may be missing or slightly mis-titled). Correct it against
the actual book as discrepancies show up; treat it as a living document.

Check off a section when a notebook exists that exercises it, and add the
notebook filename next to the checked item so this doubles as an index.

## Status

- **Current:** Notebook 18 (bagging, random forest, permutation importance, OOB tuning) answered and reviewed (2026-12-26; all four sections filled in). Next: notebook 19 (boosting; install `xgboost` when building), with its exam starting R05.
- **Open review notebook:** none. R04 (`reviews/R04_forests-and-importance.ipynb`: Q1–Q3 from notebook 18) is closed (★Q1 answered and reviewed 2026-12-26; Q2 and Q3 are optional, for the April sprint). The next exam starts R05. R03 (`reviews/R03_knn-and-feature-engines.ipynb`: Q1–Q3 from notebook 16, Q4–Q6 from notebook 17) is closed (★Q1 and ★Q4 answered and reviewed 2026-12-06; its unstarred questions are optional, for the April sprint). R02 is closed (★Q3, ★Q4, ★Q6 answered and reviewed 2026-11-24; its unstarred questions are optional, for the April sprint). R01 is closed (★Q6, ★Q8 reviewed 2026-12-02; its unstarred questions are optional, for the April sprint).
- **Log:**
  - 2026-10-29: repo refactored to project mode (see CLAUDE.md)
  - 2026-11-02: notebook 10 exam Q1-Q5 reviewed (weakest: Q3 omitted-variable-bias direction, Q4 mediator vs. confounder, Q5 centering)
  - 2026-11-19: notebook 12 exercises finished (exam skipped). Notebook 13 built; the user now writes feature engineering (CLAUDE.md updated).
  - 2026-11-21: notebook 13 answered and reviewed (fixed `charge_drift` to divide by tenure; weakest: add-on curve rises before falling, Naive Bayes overconfidence). Features graduated to `mlstats.features.add_churn_features`. Notebook 14 and R02 built (advisor tool unavailable this session; plan self-reviewed against CLAUDE.md instead).
  - 2026-11-22: notebook 14 answered. Review load cut to 3 questions per notebook with one ★ (CLAUDE.md); R01/R02 core questions starred.
  - 2026-11-23: notebook 15 built (confusion matrix, AUC by hand, lift, up-weighting, cost-based cutoff); notebook-14 features graduated to `mlstats.features.add_logit_features`; exam R02 Q6–Q8 (★Q6).
  - 2026-11-24: R02 ★Q3, ★Q4, ★Q6 answered and reviewed (weakest: Q3 relative % vs percentage points, Q4 collinearity blamed for an OLS-vs-logistic gap). Q1, Q2, Q5, Q7, Q8 unanswered (optional).
  - 2026-11-24: notebook 16 built (feature step `add_knn_features`, KNN by hand + z-scores, choosing K by CV, leaky vs. out-of-fold KNN feature); exam R03 Q1–Q3 (★Q1). R02 closed. Advisor reviewed the plan; fixes folded in.
  - 2026-11-29: notebook 16 answered and reviewed (weakest: z-scoring undoes any shift/rescale of a column so the coding barely mattered; K = 1 in-sample is the row voting for itself; misread the stacking gain as 0.046 when it was 0.0046, and read the leaky coefficient as extra information when it is the leak). `add_knn_features` graduated to `mlstats.features`. Notebook 17 built (tree-specific feature step, Gini/entropy and `best_split` by hand with recursion, stopping by CV on `min_samples_leaf`, pruning table, leaf rules + winner's curse, ledger); new plumbing module `mlstats.design.tree_design`; exam appended to R03 as Q4–Q6 (★Q4). Advisor reviewed the plan (feature step, exam overlap and redundant dummies fixed).
  - 2026-12-02: R01 ★Q6, ★Q8 reviewed (weakest: Naive Bayes overshoot comes from within-class dependence, overconfident probabilities vs. good ranking; predictive weight is not a causal effect).
  - 2026-12-06: notebook 17 answered and reviewed (weakest: graded own predictions wrongly twice, mixing up `min_samples_leaf=100` with 100 leaves (35 leaves) and calling a 3.8-point train-to-test drop "within 2 points"; reasoned that close train and CV AUC protects the top-3 leaves, when the winner's curse comes from selecting by max rate; tree beat by logistic 0.8314 vs 0.8428, with only 34 distinct test probabilities). R03 ★Q1 and ★Q4 reviewed (weakest: Q1 z-scoring a rare binary column inflates its weight (SeniorCitizen flip = 2.7 SD, about 6.6x a 10-month tenure gap) and z-scoring dummies swamps numerics; Q4 choose leaf size by max CV AUC and not smallest train-CV gap, and a leaf of 3 churners is a selected result). R03 closed.
  - 2026-12-24: notebook 18 built (bagging by hand with OOB, random forest vs. bagging, permutation importance by hand, OOB sweep and the ledger); exam R04 Q1–Q3 (★Q1). Advisor tool unavailable this session; plan self-reviewed against CLAUDE.md.
  - 2026-12-26: notebook 18 answered and reviewed (weakest: a stale `oob` matrix from an earlier buggy loop produced wrong §1 numbers until cell 4 was re-run; impurity importance is total impurity reduction on training rows, not class mix; the joint shuffle of correlated columns exceeds the sum of single drops; forest +0.0015 AUC over the logistic is within noise, so check with a paired bootstrap). R04 ★Q1 reviewed (variance share at B = 1,000 is 0.68 + 0.32/1,000, the floor ρσ²). R04 closed.

## How this gets used

- **Start of every session:** read the Status block above, state where things left off in a line or two, and update it (and the log) at the end of the session.
- Before scaffolding a new notebook, Claude should skim this file to see
  what's already covered and avoid duplicating exercises.
- After a notebook is created/extended for a concept, mark the relevant
  section(s) `[x]` here and note the notebook filename.
- If the user's description of a concept doesn't match a listed section
  (because this outline is imperfect), add/fix the entry rather than forcing
  it into the wrong bucket.

---

## Ch 1 — Exploratory Data Analysis
- [x] Estimates of Location (mean, trimmed mean, median, weighted mean) — *(pending import: user-completed, notebook to be added to repo)*
- [x] Estimates of Variability (std dev, variance, MAD, range, IQR, percentiles) — *(pending import)*
- [x] Percentiles and Boxplots — *(pending import)*
- [x] Frequency Tables and Histograms — *(pending import)*
- [x] Density Estimates — *(pending import)*
- [x] Exploring Binary and Categorical Data (mode, expected value, bar charts) — *(pending import)*
- [x] Correlation (Pearson's r, correlation matrix, scatterplots) — *(pending import)*
- [x] Exploring Two or More Variables — *(pending import)*
  - [x] Hexagonal Binning and Contours (numeric vs numeric, large n) — *(pending import)*
  - [x] Two Categorical Variables (contingency tables) — *(pending import)*
  - [x] Categorical and Numeric Data (grouped boxplots/violin plots) — *(pending import)*
  - [x] Visualizing Multiple Variables (faceting/trellis) — *(pending import)*

## Ch 2 — Data and Sampling Distributions
- [x] Random Sampling and Sample Bias — *(pending import)*
- [x] Selection Bias — *(pending import)*
- [x] Sampling Distribution of a Statistic — *(pending import)*
- [x] The Bootstrap — *(pending import)*
- [x] Confidence Intervals — *(pending import)*
- [x] Normal Distribution — *(pending import)*
  - [x] Standard Normal and QQ-Plots — *(pending import)*
- [x] Long-Tailed Distributions — *(pending import)*
- [x] Student's t-Distribution — *(pending import)*
- [x] Binomial Distribution — `notebooks/ch02_sampling/04_binomial-and-reference-distributions.ipynb` · Ames (complete)
- [x] Chi-Square Distribution (as a reference distribution) — `notebooks/ch02_sampling/04_binomial-and-reference-distributions.ipynb` · Ames (in progress)
- [ ] F-Distribution (as a reference distribution) — *skipped by user judgment, not important to their goals*
- [x] Poisson and Related Distributions — `notebooks/ch02_sampling/04_binomial-and-reference-distributions.ipynb` · Ames (complete; last section of this notebook)
  - [x] Poisson Distribution — `notebooks/ch02_sampling/04_binomial-and-reference-distributions.ipynb` · Ames (complete)
  - [ ] Exponential Distribution — *skipped by user judgment, not important to their goals*
  - [ ] Weibull Distribution — *skipped by user judgment, not important to their goals*

## Ch 3 — Statistical Experiments and Significance Testing
- [x] A/B Testing and Hypothesis Tests (null/alternative hypothesis, one-way vs. two-way tests) — `notebooks/ch03_significance/05_ab-testing-and-t-tests.ipynb` · Ames (complete)
- [x] Resampling (permutation test, exhaustive vs. bootstrap permutation test) — `notebooks/ch03_significance/05_ab-testing-and-t-tests.ipynb` · Ames (complete)
- [x] Statistical Significance and P-Values — `notebooks/ch03_significance/05_ab-testing-and-t-tests.ipynb` · Ames (complete)
  - [x] Alpha, Type 1 and Type 2 Errors — `notebooks/ch03_significance/05_ab-testing-and-t-tests.ipynb` · Ames (complete)
- [x] t-Tests — `notebooks/ch03_significance/05_ab-testing-and-t-tests.ipynb` · Ames (complete)
- [x] Multiple Testing — `notebooks/ch03_significance/06_multiple-testing-dof-and-anova.ipynb` · Ames (scaffolded, not yet answered)
- [x] Degrees of Freedom — `notebooks/ch03_significance/06_multiple-testing-dof-and-anova.ipynb` · Ames (scaffolded, not yet answered)
- [x] ANOVA — `notebooks/ch03_significance/06_multiple-testing-dof-and-anova.ipynb` · Ames (scaffolded, not yet answered)
  - [x] F-Statistic — `notebooks/ch03_significance/06_multiple-testing-dof-and-anova.ipynb` · Ames (scaffolded, not yet answered)
  - [x] Two-Way ANOVA — `notebooks/ch03_significance/06_multiple-testing-dof-and-anova.ipynb` · Ames (scaffolded, not yet answered)
- [x] Chi-Square Test — `notebooks/ch03_significance/07_chi-square-bandits-and-power.ipynb` · Ames (scaffolded, not yet answered)
  - [x] Chi-Square Test: A Resampling Approach — `notebooks/ch03_significance/07_chi-square-bandits-and-power.ipynb` · Ames (scaffolded, not yet answered)
  - [x] Fisher's Exact Test — `notebooks/ch03_significance/07_chi-square-bandits-and-power.ipynb` · Ames (scaffolded, not yet answered)
  - [x] Relevance for Data Science — `notebooks/ch03_significance/07_chi-square-bandits-and-power.ipynb` · Ames (scaffolded, not yet answered)
- [x] Multi-Arm Bandit Algorithm — `notebooks/ch03_significance/07_chi-square-bandits-and-power.ipynb` · Ames (scaffolded, not yet answered)
- [x] Power and Sample Size — `notebooks/ch03_significance/07_chi-square-bandits-and-power.ipynb` · Ames (scaffolded, not yet answered)

## Ch 4 — Regression and Prediction
*(Sections below came from the reconstructed outline; flag any that don't match the book.)*
- [x] Simple Linear Regression (regression equation, fitted values, residuals) — `notebooks/ch04_regression/08_simple-and-multiple-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
- [x] Multiple Linear Regression — `notebooks/ch04_regression/08_simple-and-multiple-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Assessing the Model (RMSE, R², adjusted R²) — `notebooks/ch04_regression/08_simple-and-multiple-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Model Selection and Stepwise Regression — `notebooks/ch04_regression/08_simple-and-multiple-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Weighted Regression — `notebooks/ch04_regression/08_simple-and-multiple-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
- [x] Factor (Categorical) Variables in Regression — `notebooks/ch04_regression/09_factor-variables-in-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Dummy Variable Representation — `notebooks/ch04_regression/09_factor-variables-in-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Factor Variables with Many Levels — `notebooks/ch04_regression/09_factor-variables-in-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Ordered Factor Variables — `notebooks/ch04_regression/09_factor-variables-in-regression.ipynb` · Ames (scaffolded, not yet answered; exam included)
- [x] Interpreting the Regression Equation — `notebooks/ch04_regression/10_interpreting-the-regression-equation.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Correlated Predictors — `notebooks/ch04_regression/10_interpreting-the-regression-equation.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Multicollinearity — `notebooks/ch04_regression/10_interpreting-the-regression-equation.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Confounding Variables — `notebooks/ch04_regression/10_interpreting-the-regression-equation.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Interactions and Main Effects — `notebooks/ch04_regression/10_interpreting-the-regression-equation.ipynb` · Ames (scaffolded, not yet answered; exam included)
- [x] Testing the Assumptions: Regression Diagnostics — `notebooks/ch04_regression/11_regression-diagnostics.ipynb` · markets (built; markets rebuild: how much to trust a stock's beta; exam in `reviews/R01_regression-diagnostics.ipynb`)
  - [x] Outliers — `notebooks/ch04_regression/11_regression-diagnostics.ipynb` · markets (built; LOW influence by Cook's distance, March 2020)
  - [x] Influential Values — `notebooks/ch04_regression/11_regression-diagnostics.ipynb` · markets (built; leverage x residual, beta with vs. without influential days)
  - [x] Heteroskedasticity, Non-Normality, and Correlated Errors — `notebooks/ch04_regression/11_regression-diagnostics.ipynb` · markets (built; Breusch-Pagan, HC3; non-normality / fat tails are not exercised; exam in R01)
  - [x] Partial Residual Plots and Nonlinearity — `notebooks/ch04_regression/11_regression-diagnostics.ipynb` · markets (built; SPG three-factor model, down-market kink; exam in R01)
- [x] Polynomial and Spline Regression — `notebooks/ch04_regression/12_polynomial-spline-and-gam.ipynb` · Ames (scaffolded, not yet answered; exam included)
  - [x] Generalized Additive Models (GAM) — `notebooks/ch04_regression/12_polynomial-spline-and-gam.ipynb` · Ames (scaffolded, not yet answered; exam included)

Supplementary (not in the book, flagged in the notebooks): omitted-variable-bias identity and mediators / bad controls (`10`), uncorrelated vs. independent errors and overlapping-return autocorrelation / HAC (`11`), survivorship in the stock universe (R01 exam), target-encoding leakage (`09`).

## Ch 5 — Classification
- [x] Naive Bayes — `notebooks/ch05_classification/13_naive-bayes-and-lda.ipynb` · churn (exam R01 Q6–Q7)
- [x] Discriminant Analysis (LDA) — `notebooks/ch05_classification/13_naive-bayes-and-lda.ipynb` · churn (exam R01 Q8)
- [x] Logistic Regression — `notebooks/ch05_classification/14_logistic-regression.ipynb` · churn (answered 2026-11-22; exam R02 Q1–Q5)
  - [x] Logistic Response Function and Logit — `notebooks/ch05_classification/14_logistic-regression.ipynb` · churn §1
  - [x] Logistic Regression and the GLM — `notebooks/ch05_classification/14_logistic-regression.ipynb` · churn §2 (dummy trap)
  - [x] Predicted Values, Interpreting Coefficients, Odds Ratios — `notebooks/ch05_classification/14_logistic-regression.ipynb` · churn §3; odds ratio vs. risk ratio, causal reading in R02 Q1–Q3
  - [x] Assessing the Model — `notebooks/ch05_classification/14_logistic-regression.ipynb` · churn §4 (LR test, calibration); linear probability model and separation in R02 Q4–Q5
- [x] Evaluating Classification Models — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn (built, not yet answered; exam R02 Q6–Q7)
  - [x] Confusion Matrix — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn §1 (with the rare-class problem)
  - [x] Precision, Recall, Specificity — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn §1
  - [x] ROC Curve, AUC — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn §2 (AUC by hand as pairwise ranking)
  - [x] Lift — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn §3 (with cumulative gains)
- [x] Strategies for Imbalanced Data — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn (exam R02 Q8)
  - [x] Undersampling / Oversampling / Up-Down Weighting — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn §4 (up-weighting); undersampling + intercept correction in R02 Q8
  - [ ] Data Generation (e.g. SMOTE) — not exercised (imbalanced-learn not installed); concept only
  - [x] Cost-Based Classification — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn §4 (profit by cutoff; supplementary uplift caveat)
  - [x] Exploring the Predictions — `notebooks/ch05_classification/15_evaluating-classifiers.ipynb` · churn §2–3 (ROC and gains charts)

## Ch 6 — Statistical Machine Learning
- [x] K-Nearest Neighbors — `notebooks/ch06_statistical_ml/16_k-nearest-neighbors.ipynb` · churn §2–3 (distance by hand, choosing K by CV)
  - [x] Standardization (Z-Scores) — `notebooks/ch06_statistical_ml/16_k-nearest-neighbors.ipynb` · churn §2
  - [x] KNN as a Feature Engine — `notebooks/ch06_statistical_ml/16_k-nearest-neighbors.ipynb` · churn §4 (leaky vs. out-of-fold score stacked into the logistic model)
- [x] Tree Models — `notebooks/ch06_statistical_ml/17_decision-trees.ipynb` · churn (answered and reviewed 2026-12-06; exam R03 Q4–Q6, ★Q4 reviewed)
  - [x] Recursive Partitioning Algorithm — `notebooks/ch06_statistical_ml/17_decision-trees.ipynb` · churn §2 (`best_split` by hand, then the same search inside each child vs. sklearn depth 2)
  - [x] Measuring Homogeneity or Impurity — `notebooks/ch06_statistical_ml/17_decision-trees.ipynb` · churn §2 (Gini and entropy by hand once)
  - [x] Stopping the Tree from Growing — `notebooks/ch06_statistical_ml/17_decision-trees.ipynb` · churn §3 (full tree vs. CV, `min_samples_leaf` sweep, `ccp_alpha` pruning table; leaf rules and winner's curse in §4; impurity-importance bias on a noise column in R03 Q5)
- [x] Bagging and the Random Forest — `notebooks/ch06_statistical_ml/18_bagging-random-forest.ipynb` · churn §1–2 (answered and reviewed 2026-12-26; exam R04 Q1–Q3, ★Q1 reviewed; bootstrap loop and OOB by hand, forest vs. bagging via `max_features`)
  - [x] Variable Importance — `notebooks/ch06_statistical_ml/18_bagging-random-forest.ipynb` · churn §3 (`perm_drop` by hand, vs. impurity importance; duplicated-column importance in R04 Q2)
  - [x] Hyperparameters — `notebooks/ch06_statistical_ml/18_bagging-random-forest.ipynb` · churn §4 (`min_samples_leaf` × `max_features` by OOB AUC, number of trees, test-once ledger; OOB failing on repeated rows in R04 Q3)
- [ ] Boosting — *planned: notebook 19 · churn*
  - [ ] The Boosting Algorithm — *planned: notebook 19 · churn*
  - [ ] XGBoost — *planned: notebook 19 · churn*
  - [ ] Regularization: Avoiding Overfitting — *planned: notebook 19 · churn*
  - [ ] Hyperparameters and Cross-Validation — *planned: notebook 19 · churn*

## Ch 7 — Unsupervised Learning
- [ ] Principal Components Analysis (PCA) — *planned: notebook 20 · markets*
  - [ ] Interpreting Principal Components — *planned: notebook 20 · markets*
  - [ ] Correspondence Analysis — *planned: exam-only (churn categoricals)*
- [ ] K-Means Clustering — *planned: notebook 21 · markets*
  - [ ] K-Means Algorithm — *planned: notebook 21 · markets*
  - [ ] Interpreting the Clusters — *planned: notebook 21 · markets*
  - [ ] Selecting the Number of Clusters — *planned: notebook 21 · markets*
- [ ] Hierarchical Clustering — *planned: notebook 21 · markets*
  - [ ] The Dendrogram — *planned: notebook 21 · markets*
  - [ ] Measures of Dissimilarity — *planned: notebook 21 · markets*
- [ ] Model-Based Clustering — *planned: notebook 22 · churn*
  - [ ] Multivariate Normal Distribution — *planned: notebook 22 · churn*
  - [ ] Mixtures of Normals — *planned: notebook 22 · churn*
  - [ ] Selecting the Number of Clusters — *planned: notebook 22 · churn*
- [ ] Scaling and Categorical Variables — *planned: notebook 22 · churn*
  - [ ] Scaling the Variables — *planned: notebook 22 · churn*
  - [ ] Dominant Variables — *planned: notebook 22 · churn*
  - [ ] Categorical Data and Gower's Distance — *planned: notebook 22 · churn*
  - [ ] Problems with Clustering Mixed Data — *planned: notebook 22 · churn*

---

## What this book does *not* cover (known scope gaps)

Worth knowing so gaps don't get mistaken for something missed in this repo —
these are just outside the book's scope, not unfinished checklist items:

- **Bayesian inference** beyond Naive Bayes as a classifier — no priors/
  posteriors, MCMC, or Bayesian A/B testing.
- **Time series** — no forecasting, ARIMA, seasonality/trend decomposition.
- **Deep learning / neural networks** — not covered at all.
- **NLP / text and embeddings.**
- **Causal inference** beyond a brief mention of confounding — no
  propensity scores, DAGs, instrumental variables, diff-in-diff.
- **Survival analysis.**
- **Missing data / imputation** — treated lightly; the book mostly works
  with clean data.
- **Probability theory foundations** — the book is applied; it names
  distributions and uses them, but doesn't build up measure-theoretic or
  axiomatic probability.
- **Model deployment / MLOps.**

If a concept from outside this list comes up, it's fair game to still build
an Ames exercise for it — just flag that it's supplementary, not from the
book.
