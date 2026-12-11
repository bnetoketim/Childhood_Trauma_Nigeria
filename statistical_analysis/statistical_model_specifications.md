# Statistical model specifications

## Logistic regression

For participant \(i\), binary outcome \(Y_i\), contrast \(x_i\) and adjustment vector \(z_i\),

$$
Y_i\sim\mathrm{Bernoulli}(\pi_i), \qquad
\operatorname{logit}(\pi_i)=\beta_0+\beta_x x_i+\gamma^\top z_i.
$$

The contrast odds ratio is \(\exp(\beta_x)\). Case-status models adjust for age and sex; childhood circumstance models also adjust for clinical group. The mutually adjusted domain model includes all five indicators; the categorical burden model includes three indicators jointly, with zero domains as reference. Age is coded as (age − 35)/10 and the continuous CTQ total as (total_score − 25)/10.

## Firth penalisation

Ordinary logistic likelihood estimates may exhibit finite-sample bias and become nonfinite under separation. The adjusted analysis maximises the Jeffreys-penalised log likelihood

$$
\ell_F(\beta)=\ell(\beta)+\tfrac12\log\det I(\beta),
\qquad I(\beta)=X^\top W(\beta)X,
$$

where \(X\) is the full design matrix (including the intercept) and \(W\) has diagonal elements \(\pi_i(1-\pi_i)\). The implementation requires full column rank and uses a numerical weight floor of \(10^{-15}\). It minimises the negative penalised likelihood using BFGS with an analytic gradient, at most 1,000 iterations and requested gradient tolerance \(10^{-9}\). Acceptance requires both full and constrained maximum absolute gradients below \(10^{-4}\).

## Profile inference

With the target coefficient fixed at \(b\), maximise the penalised likelihood over the nuisance coefficients, retaining the full-model information penalty. The profile deviance is

$$
D(b)=2\{\ell_F(\hat\beta)-\ell_F(\hat\beta_b)\}.
$$

The pointwise 95% confidence limits are the two roots of \(D(b)=\chi^2_{1,0.95}\), exponentiated for the odds ratio. Roots are bracketed incrementally and located by Brent's method with tolerance \(10^{-8}\). The p-value is the upper-tail chi-squared probability with one degree of freedom at \(D(0)\). Independent R estimation uses logistf with profile inference enabled.

See the [common fit function](../code/profile_validation/profile_robustness.py) and [model construction](../scripts/refit_profiles_local.py). Penalisation does not resolve selection bias, measurement error or confounding.

## Descriptive proportions and crude estimates

For \(k\) positive observations among \(n\), \(\hat p=k/n\), and \(z=\Phi^{-1}(0.975)\), Wilson interval limits are \(c\pm h\), where

$$
c=\frac{\hat p+z^2/(2n)}{1+z^2/n},\qquad
h=\frac{z}{1+z^2/n}\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}.
$$

Percentage-point contrasts are 100 times the difference in category and reference proportions. Crude case-status odds ratios use ordinary binomial GLM with logit link and Wald limits \(\exp(\hat\beta\pm z\,SE(\hat\beta))\).

## Internal consistency

For a domain of \(k=5\) items, alpha is

$$
\alpha=\frac{k}{k-1}\left(1-\frac{\sum_{j=1}^{k}\operatorname{Var}(X_j)}
{\operatorname{Var}(\sum_{j=1}^{k}X_j)}\right).
$$

The reported bootstrap percentile limits are obtained using the R procedure defined in [preprocessing](data_preprocessing.md). Internal consistency is not evidence of diagnostic validity.

## Multiplicity

For ordered p-values \(p_{(1)}\le\cdots\le p_{(m)}\), the Benjamini–Hochberg adjusted values are

$$
q_{(i)}=\min\left\{1,\min_{j\ge i}\frac{m}{j}p_{(j)}\right\}.
$$

The five families have sizes 5, 5, 18, 90 and 18, corresponding to separate case-status domains, mutually adjusted domains, primary circumstance contrasts, exploratory circumstance-domain contrasts and four-domain circumstance sensitivity contrasts. Python uses statsmodels and R uses p.adjust(method = "BH"). Decisions use unrounded q-values strictly below 0.05. Confidence intervals remain pointwise, not simultaneous intervals.

See [statistical validation](statistical_validation.md) for numerical comparison rules.
