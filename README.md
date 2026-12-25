# Gaussian superdiffusion with fresh innovations and sign reversals

**Zhouding Liu** · Research preprint · 9 pages · Revised version

[Read the paper](Gaussian_Reinforced_Walk.pdf) · [LaTeX source](Gaussian_Reinforced_Walk.tex) · [Original conjecture (Remark 2, page 4)](https://arxiv.org/pdf/2504.14767v4#page=4)

## The conjecture and the counterexample

[Aguech, Ben Hariz, El Machkouri and Faouzi](https://doi.org/10.1016/j.spa.2026.105026) conjectured that positive variance of the innovations forces the superdiffusive limit to be non-Gaussian.

At each step a walk draws a fresh innovation with probability $1-\alpha$, copies a uniform earlier step with probability $\alpha p$, or reverses it with probability $\alpha(1-p)$. Put $r=2p-1$ and $a=\alpha r$.

Theorem 1.1 constructs a counterexample for every pair $(\alpha,r)$ sufficiently close to $(1,1)$ in the unit square except the corner itself. **All three probabilities can be strictly positive.** The centered innovation law giving a standard normal almost sure limit of $n^{-a}T_n$ is unique, symmetric and absolutely continuous, with all moments finite.

This revision extends the first version, which treated full reinforcement only. The proof gives a neighborhood without specifying its numerical width. The innovations must be unbounded. The usual unit-step elephant limit remains non-Gaussian.

## Proof

- Section 2 proves uniqueness by splitting the recursive tree at its first edge.
- Section 3 inverts a Cauchy transform to account for fresh draws. An estimate relative to the input density controls positivity in the tails.
- Section 4 proves a Hausdorff representation near full copying and rules out a Hamburger representation for the full moment coefficients for every $1/2<r<1$. See [Guérin, Laulin, Raschel and Simon, Remark 3.8](https://arxiv.org/abs/2409.06836).
- Section 5 removes the sign-reversal factor by convolution on the logarithmic scale and constructs the innovation law.

Build the manuscript with `latexmk -pdf Gaussian_Reinforced_Walk.tex` using TeX Live. Run [momcheck.py](momcheck.py) with Python 3 and mpmath to compare the two moment recursions through order 32 for five parameter pairs. The checks do not certify a parameter range.

This is an AI-assisted, unrefereed proof. Independent checks, especially of the analytic continuation and the uniform tail estimates, are welcome.

**Keywords** — elephant random walk, positive step reinforcement, Gaussian limit, superdiffusion, random recursive tree, positive stable law, deconvolution, Hausdorff moments, Hamburger moments.
