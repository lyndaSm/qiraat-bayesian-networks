# Numerical values in manuscript tables 1–4

| Configuration | Accuracy (%) | Macro-F1 (%) |
|---|---:|---:|
| TAN | 32.29 | 11.74 |
| Candidate-set logistic regression | 35.25 | 11.45 |
| MB naive Bayes | 32.67 | 10.63 |
| Learned BIC network | 34.71 | 10.14 |
| MB logistic regression | 35.28 | 10.03 |
| Naive Bayes | 21.59 | 8.95 |

| Configuration | Accuracy (%) | Macro-F1 (%) | Log loss | Brier | Mean confidence (%) | ECE |
|---|---:|---:|---:|---:|---:|---:|
| Training-fold class prior | 29.02 | 5.47 | 1.780 | 0.782 | 32.78 | 0.038 |
| Naive Bayes | 22.34 | 9.39 | 4.912 | 1.110 | 64.65 | 0.423 |
| TAN | 30.81 | 11.34 | 2.420 | 0.876 | 50.81 | 0.200 |
| BIC network | 32.50 | 9.96 | 2.074 | 0.831 | 44.82 | 0.146 |
| BDeu network | 33.66 | 10.82 | 2.179 | 0.823 | 47.07 | 0.145 |

| Outer fold | Candidate pairs | Blanket pairs | Candidate vs. full fit | Blanket vs. full fit |
|---|---:|---:|---:|---:|
| 1 | 0.196 | 0.105 | 0.261 | 0.161 |
| 2 | 0.211 | 0.104 | 0.307 | 0.176 |
| 3 | 0.242 | 0.116 | 0.340 | 0.202 |
| 4 | 0.209 | 0.130 | 0.326 | 0.211 |
| 5 | 0.278 | 0.109 | 0.415 | 0.125 |

| Observed (%) | TAN F1 | TAN log loss | TAN Brier | BIC F1 | BIC log loss | BIC Brier | BDeu F1 | BDeu log loss | BDeu Brier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 5.37 | 1.740 | 0.791 | 5.37 | 1.740 | 0.791 | 5.37 | 1.743 | 0.792 |
| 25 | 9.13 | 1.878 | 0.821 | 7.61 | 1.825 | 0.811 | 7.54 | 1.821 | 0.806 |
| 50 | 10.56 | 2.002 | 0.839 | 7.82 | 1.862 | 0.825 | 9.25 | 1.840 | 0.809 |
| 75 | 11.19 | 2.165 | 0.866 | 8.64 | 1.895 | 0.830 | 10.31 | 1.884 | 0.812 |
| 100 | 11.10 | 2.272 | 0.884 | 9.94 | 1.922 | 0.834 | 9.91 | 1.923 | 0.817 |
