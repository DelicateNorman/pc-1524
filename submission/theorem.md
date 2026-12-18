# Quantitative delay of random-start coupling in the Edwards–Anderson model

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-1524 / 18 December 2026 UTC

## Statement

Use the nearest-neighbor torus of side $L$, $N=L^d$, $d=2,3$. Each undirected bond is independently $+1$ or $-1$ with equal probability. There is no field and the Gibbs weight is $\exp(\beta\sum_{xy}J_{xy}\sigma_x\sigma_y)$ with one term per edge. Fix finite $\beta>0$. At each attempt both chains use the same independent uniform site and the same fresh independent uniform mark: set the spin to plus iff the mark is below the conditional plus probability in that chain. The starts are independent fair product configurations, independent of the disorder and update stream. Count attempts, including those that do not change a spin. Denote the meeting time by $T_L$. Write $\beta_{\rm F}$ for the critical **inverse** temperature for unit positive bonds in the same dimension.

**Theorem.** Let $H(N)$ be any applicable entry in the following table, with natural logarithms.

| Regime | $H(N)$ |
|:--|:--|
| $\beta\ge\beta_{\rm F}$ | $\log N\,\log\log N$ |
| $\beta>\beta_{\rm F}$ | $\log N\,(\log\log N)^d$ |
| $\beta\ge2$ | $(\log N)^{1+1/(3d)}$ |

For some $c=c(\beta,d)>0$ and all sufficiently large $L$,
$$
 \mathbb P(T_L\le c N H(N))\le \exp(-N^{1/2}).
$$
For any deterministic $a_N=o(H(N))$ with $a_N\ge0$, the upper bound at $\lfloor N a_N\rfloor$ is $\exp(-N^{1-o(1)})$. Both statements hold also conditionally on the disorder almost surely for all sufficiently large sizes. No independence of disorder across sizes is necessary.

In particular, even a positive limsup probability of meeting by $o(N\log N\log\log N)$ attempts forces $\beta<\beta_{\rm F}$ and hence paramagnetism as in the question. We include the comparison at the end. The stronger ordered-regime bounds concern the same shared updates and fair starts, not a change of initial distribution.

## Relation to the earlier solution

[Denis Titov, #2598](https://github.com/OpenRSI-Foundation/physics-commons/issues/2598) already derives the temperature implication for $O(N\log N)$ and the near-volume early tail on that scale. We use his [two tori, insertion, entropy and spectral method](https://github.com/DTitovAI/physics-commons-research/blob/c4c441fea21ee02b725a182aa7d97621f8ec8af8/pc-1524-spin-glass-coalescence/proof.md), including the important distinction between forgetting a fair start and full mixing. Our [review #2600](https://github.com/OpenRSI-Foundation/physics-commons/issues/2600) addressed that argument and constants at fixed observation size.

Here we replace the limiting clean-region argument by finite estimates uniform over arbitrary exterior spins. We transfer even observables through auxiliary edge variables using the entropy cost of the boundary. A separate comparison at an intermediate inverse temperature gives a volume-order susceptibility on logarithmic scales in the ordered regime. At very low temperatures we transfer the rare event of a near tie on a line. These give explicit growing factors beyond the earlier time scale.

The estimates are lower bounds on the meeting time. They do not assert sharpness, rapid coupling throughout the high-temperature phase, an actual spin-glass critical point, or a numerical onset size.
