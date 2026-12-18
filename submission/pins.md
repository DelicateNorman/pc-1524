# A clean cube with arbitrary boundary

In a side-$R$ cube $\Lambda$ with **all internal bonds positive**, allow arbitrary exterior spins and arbitrary signs on the edges leaving it. Write $\nu$ for any mixture of the resulting interior Gibbs laws at $\beta$. We seek an odd observable $F$ on this cube, $|F|\le1$, with
$$
 \nu(F^2)\ge R^{-C},\qquad
 \sup_\sigma \sum_{i\in\Lambda}(F(\sigma^i)-F(\sigma))^2
 \le C R^{-\alpha}\nu(F^2). \tag{1}
$$
Here $\sigma^i$ flips site $i$; $\alpha$ is in the theorem. Constants may depend on $\beta,d$. All estimates are for sufficiently large sizes. We allow the choice of $F$ to depend on the mixture, but not on a sampled exterior.

## Edges and signs

For fixed exterior data replace every crossing edge by a positive edge ending in a separate leaf whose spin is the exterior spin times the edge sign. Given the spins, independently mark each edge open with probability $p=1-e^{-2\beta}$ on agreement, zero otherwise. This is only an auxiliary equilibrium experiment. Expanding each edge weight as $e^\beta[(1-p)+p\,1_{\rm agree}]$ gives the marginal weight
$$
 p^{\#\text{open}}(1-p)^{\#\text{closed}}2^{\#\text{components without a leaf}}
 \,1_{\text{no component sees both signs}}.
$$
Conditional on edges, unpinned components have independent fair spins. Without leaves this is the free FK-Ising law. Giving all leaves one sign gives the wired law (identify all leaves); opposing pins impose a decreasing conditioning on that law. The wired law is positively associated by the FK lattice condition: the conditional opening probabilities are $p$ for already connected endpoints and $p/(2-p)$ otherwise. Thus it dominates the conditioned law. The same probabilities and ordered single-edge resampling give monotonicity in extra edges and identifications for ordinary FK laws. Free two-point functions are connection probabilities, and with one pin color they count connections including the wiring.

Let $A,B$ be the vertex sets reached from positive and negative leaves respectively, including their starting leaves, **without** adding identifications. For $T\subset\Lambda$ put $S_T=\sum_{x\in T}\sigma_x$; write $G_T$ for the free two-point function on its induced graph. Then
$$
 \nu(S_T^2)\ge
 \max\{\Pr(A\cap T=\varnothing),\Pr(B\cap T=\varnothing)\}
 \sum_{x,y\in T}G_T(x,y). \tag{2}
$$
Indeed, first fix the exterior and reveal just $A$ and the edges incident to it. All cut edges are closed. The remaining law has only negative pins, so if $A$ misses $T$, the conditional second moment is at least the free one on $T$ by deleting outgoing edges. Otherwise use nonnegativity of the square. Average and repeat with the signs interchanged. Conditioning on **both** sets in this argument could lose the desired comparison.
