# A finite transfer through edge observations

Let $\Lambda$ be a cube of side $R$ with **all internal couplings positive**. Allow any exterior spin assignment and any signs on crossing edges; allow also a mixture of the corresponding Gibbs laws inside, at fixed inverse temperature $\beta$. Call its law $\nu$ and the free-boundary law $\nu_0$. With $b_\partial\le 2dR^{d-1}$ crossing edges, the boundary Boltzmann factor and its normalization each lie in $[\exp(-\beta b_\partial),\exp(\beta b_\partial)]$. Thus
$$
 D(\nu\Vert\nu_0)\le 2\beta b_\partial.
$$
This remains valid for a mixture by the same pointwise bound on the density ratio.

Conditionally on the spins, mark each internal edge open independently with probability $p=1-e^{-2\beta}$ if its spins agree, zero otherwise. For an observation $b_e\in\{0,1\}$ set $Y_e=2b_e/p-1$ and $a_\beta=2/p-1=\coth\beta$. Then
$$
 \mathbb E[Y_e\mid\sigma]=\sigma_i\sigma_j,\qquad
 |Y_e|\le a_\beta,\qquad
 \mathbb E\left[\prod_{e\in\gamma}Y_e\ \middle|\ \sigma\right]=\sigma_x\sigma_y
$$
on each simple path $\gamma:x\to y$, also with the empty product. This holds for any spin law. The estimator is signed.

## A useful direction of conditioning

Pack $M\ge c_d(R/B)^d$ disjoint subcubes of side $B\le R/2$. Expose their internal mark vectors in order. Write $\mathbb P,\mathbb Q$ for their laws from $\nu,\nu_0$ respectively. The chain rule, data processing, Pinsker and Cauchy–Schwarz give
$$
 \frac1M\sum_j \mathbb E_{\mathbb P}
 \|\mathbb P(b_j\mid b_{<j})-\mathbb Q(b_j\mid b_{<j})\|_{\rm TV}
 \le \sqrt{\beta b_\partial/M}.
 \tag{1}
$$

In the conditional **reference** law at any history of positive probability, a previously exposed closed bond deletes its interaction, since the product of its Gibbs and observation factors is the constant $e^{-\beta}$. A previously open bond imposes equality. The current subcube still has all its original interactions and no internal marks yet exposed. Conditional spin correlations of pairs there are at least their free subcube values.

Here and below, the needed ferromagnetic comparisons follow directly from the marking expansion. Summing spins gives the random-cluster measure with edge weights $p,1-p$ and factor two per unpinned component. Free components take independent fair signs, so free two-point functions are connection probabilities. A plus boundary can be represented by a single wired vertex of fixed plus sign. The opening probability conditional on all other edges is $p$ when connected already and $p/(2-p)=\tanh\beta$ otherwise. Hence it increases with the other edges, the parameter and additional identifications. Ordered single-edge resampling on finite graphs gives stochastic domination by taking its stationary limit; deterministic pins can equivalently be obtained by limits. This proves the comparison to a subcube isolated by deleting its outgoing edges. It also gives positive association by the random-cluster lattice condition (the conditional odds are increasing).

Consequently if a statistic $Z_j$ of just the current marks has $|Z_j|\le H$ and conditional expectation at least $b$ under the reference law for every past, then
$$
 M^{-1}\sum_j\mathbb E_{\mathbb P} Z_j\ge b-2H\sqrt{\beta b_\partial/M}.
 \tag{2}
$$
The upper-bound version follows by negation. No independence of the subcubes is required. In particular there is no comparison of signed correlations to positive ones in the wrong direction: we use the estimator identity under each spin law, but apply ferromagnetic comparisons only under the reference law.
