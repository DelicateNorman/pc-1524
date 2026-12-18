# A growing conditional box

Replace the conditional law inside $\Lambda$ under $\mu$, given all exterior spins, by the corresponding conditional Gibbs law of $\pi$, retaining the same exterior marginal. Call the resulting law $\widetilde\mu$. The key quantitative comparison is
$$
 \|\mu-\widetilde\mu\|_{\rm TV}\le 2 e^{C R^d}\sqrt{\mathcal E(w,w)} . \tag{9}
$$
The constant depends only on dimension and inverse temperature. No rapid relaxation in the clean region is assumed.

To check this, on a fixed exterior put $m=R^d$, and let $\eta$ be the interior Gibbs law. Every state has probability at least $\exp(-C_1 m)$ by the bounded number of incident edges. Each single-spin flip occurs at a rate at least $1/(1+\exp(4d\beta))$. A path of at most $m$ such flips between the minimum and maximum of a function $f$ gives
$$
 \operatorname{Var}_\eta(f)\le(\max f-\min f)^2\le e^{C_2m}\mathcal E_\eta(f,f)
$$
by Cauchy–Schwarz and the edge weights. The path can be chosen simple.

For the square root $f$ of the conditional density of $\mu$ relative to $\eta$, $\eta(f^2)=1$ and
$$
 \tfrac12\eta(|f^2-1|)\le\sqrt{\eta((f-1)^2)}
 \le\sqrt{2\operatorname{Var}_\eta(f)}.
$$
Indeed $\eta((f+1)^2)\le4$ and $0\le\eta(f)\le1$. Averaging the conditional energies against the exterior marginal of $\mu$ gives exactly the part of $\mathcal E(w,w)$ from interior updates: the exterior density ratio is constant on each such jump. Apply Cauchy–Schwarz to the averaged distances to get (9). Thus by (7) the error is exponentially small in $D(t)$ for large enough fixed $K$. This comparison is local; it says nothing about total variation to $\pi$ on the whole torus.

## Contradiction

For arbitrary $F$, split a jump of $wF$ into a jump of $w$ times an endpoint $F$ and a jump of $F$ times the other endpoint $w$. The edge-norm triangle inequality gives
$$
 \sqrt{\mathcal E(wF,wF)}
 \le\|F\|_\infty\sqrt{\mathcal E(w,w)}
 +\left(\tfrac12\sum_x\mu(x)\sum_y c(x,y)(F(y)-F(x))^2\right)^{1/2}
$$
for jump rates $c(x,y)$. The interior marginal of $\widetilde\mu$ is one of the mixtures covered by (3)–(5).

* Use the tile selected in (3) or (4). Only its $n_A$ sites contribute to the inner sum, with jumps of size at most two and rate at most one. By (9) the same second moment lower bound holds under $\mu$ with a halved constant. Hence $\mathcal E(wF_A,wF_A)/V$ is at most $C/k$ or $C/k^d$ respectively.
* For the line test $V=1$. A jump changing $F$ requires a near tie and a selected site in the line. The second term squared is bounded by twice $k$ times the near-tie probability. Apply (5), (9) and (7) to get $\mathcal E(wF,wF)\le C R^{-1/3}$.

The selected observables are odd. In all three cases $V\ge1$ for large $t$ and
$$
 t\mathcal E(wF,wF)/V\le C_* D(t)
$$
with $C_*$ independent of $K$ once the errors from (7) and (9) are exponentially small. Indeed $\log R\sim d^{-1}\log t$ in the first two cases and $R\sim t^{1/(d+1/3)}$ in the third. The chosen $R$ does not depend on $K$. Choose $K$ also larger than $3C_*$. This contradicts (8) and proves (6).
