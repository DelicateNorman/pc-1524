# A growing conditional box

Replace the conditional law inside $\Lambda$ under $\mu$, given all exterior spins, by the corresponding conditional Gibbs law of $\pi$, retaining the same exterior marginal. Call the resulting law $\widetilde\mu$. The key quantitative comparison is
$$
 \|\mu-\widetilde\mu\|_{\rm TV}\le 2 e^{C R^d}\sqrt{\mathcal E(w,w)} . \tag{10}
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
Indeed $\eta((f+1)^2)\le4$ and $0\le\eta(f)\le1$. Averaging the conditional energies against the exterior marginal of $\mu$ gives exactly the part of $\mathcal E(w,w)$ from interior updates: the exterior density ratio is constant on each such jump. Apply Cauchy–Schwarz to the averaged distances to get (10). Thus by (8) the error is exponentially small in $D(t)$ for large enough fixed $K$. This comparison is local; it says nothing about total variation to $\pi$ on the whole torus.

## Contradiction

For arbitrary $F$, split a jump of $wF$ into a jump of $w$ times an endpoint $F$ and a jump of $F$ times the other endpoint $w$. The edge-norm triangle inequality gives
$$
 \sqrt{\mathcal E(wF,wF)}
 \le\|F\|_\infty\sqrt{\mathcal E(w,w)}
 +\left(\tfrac12\sum_x\mu(x)\sum_y c(x,y)(F(y)-F(x))^2\right)^{1/2}
$$
for jump rates $c(x,y)$. The interior marginal of $\widetilde\mu$ is a mixture of the type considered in (1). Apply that estimate. By (10), $V=\mu(F^2)$ is at least half of $\widetilde\mu(F^2)$ and therefore at least an inverse polynomial in $t$. Since every flip rate is at most one, the squared second term is bounded by $C R^{-\alpha}V$. The first term is exponentially small by (8). Thus
$$
 t\mathcal E(wF,wF)/V\le C_* D(t)
$$
because $R\sim t^{1/(d+\alpha)}$. Here $C_*$ is independent of $K$ once the errors from (8) and (10) are exponentially small. The chosen $R$ does not depend on $K$. Choose $K$ also larger than $3C_*$. The polynomial lower bound on $V$ now gives a contradiction to (9), proving (7).
