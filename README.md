# A Gaussian superdiffusive limit for an unbalanced step-reinforced walk

**Zhouding Liu** · Research preprint · 6 pages

[Read the paper](Gaussian_Reinforced_Walk.pdf) · [LaTeX source](Gaussian_Reinforced_Walk.tex) · [Original conjecture (Remark 2, page 4)](https://arxiv.org/pdf/2504.14767v4#page=4)

## What the example answers

[Aguech, Ben Hariz, El Machkouri and Faouzi](https://doi.org/10.1016/j.spa.2026.105026) conjectured that positive variance of the innovation forces the superdiffusive limit to be non-Gaussian. Theorem 1.1 constructs a counterexample in the full-reinforcement case allowed by their model.

Take $\alpha=1$ and choose $a=2p-1<1$ sufficiently close to one. Every step copies or reverses a uniformly sampled earlier step. A symmetric, absolutely continuous initial step with all positive moments finite makes the almost sure limit of $n^{-a} T_n$ exactly standard normal.

The construction uses an unbounded initial magnitude. It leaves open the version with fresh innovations at positive frequency, $0<\alpha<1$. It does not change the known non-Gaussianity of the ordinary unit-step elephant limit.

## Proof and related result

- Section 2 obtains a positive representation of the normalized even coefficients near $a=1$ and rules out the full Hamburger moment representation for every $1/2<a<1$. See [Guérin, Laulin, Raschel and Simon, especially Remark 3.8](https://arxiv.org/abs/2409.06836).
- Section 3 removes the leading exponential tail before solving a convolution equation for a positive density.
- Section 4 constructs the initial law, checks all Gaussian moments and gives an independent Mittag–Leffler factorization of the absolute limit.

This is an AI-assisted, unrefereed proof. Independent checks, especially of the analytic continuation and the uniform tail estimates, are welcome.

Build with `latexmk -pdf Gaussian_Reinforced_Walk.tex` using TeX Live.

**Keywords** — elephant random walk, step reinforcement, superdiffusion, Gaussian product, stable law, deconvolution, Hausdorff moments, Hamburger moments.
