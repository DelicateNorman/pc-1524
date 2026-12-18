# A test with small single-site jumps

## Transfer of the block event

Let $P$ be the joint law of interior spins from $\nu$ and **internal** marks from the auxiliary experiment, and $Q$ the same experiment with no exterior interactions. The boundary weight and its normalization each lie between $\exp(-\beta b)$ and $\exp(\beta b)$, $b=2dR^{d-1}$. The same bound on the density ratio $dP/dQ\le\exp(2\beta b)$ holds after mixing exterior data and adding the common marking kernel.

Choose an allowed $s\sim \delta R$ for a small fixed $\delta>0$ and pack $M\ge c_d(R/s)^d$ vertex-disjoint tiles. Under $Q$, conditional on all edges of the cube outside the internal edge set of a given tile, the latter have ordinary FK law with the identifications induced by outside paths. This follows by counting free components; it uses **no conditioning on spins**. Thus the failure estimate still holds given failures on other tiles by averaging over the outside edges. For any specified set of $j$ tiles the chance they all fail is at most $\exp(-c j s^{d-1})$ under $Q$. Hence
$$
 P(\text{at least half fail})
 \le \exp(2\beta b + M\log 2 - c M s^{d-1}/2).
$$
Here $M s^{d-1}\ge c_d R^d/s$, while $M$ stays bounded for fixed $\delta$. Choose $\delta$ small enough and then $R$ large enough that this probability is below $1/4$. By averaging there is a fixed tile with success probability at least $3/8$ under $P$. This uses the surface exponent, and does not require independent tiles or a ferromagnetic comparison for the actual boundary mixture.

## Freezing the auxiliary randomness

Take independent Bernoulli variables $\omega_e$ of parameter $p$ in the selected tile, independent of the spins. Mark an edge open when $\omega_e=1$ and its endpoints agree. For fixed $\omega$, let $F_\omega$ be the average of the $m$ spins at the anchors chosen with these marks. These positions **still depend on the input spins**. They are unchanged by global reversal, so $F_\omega$ is odd. On success, more than three quarters of the anchor spins agree; hence $|F_\omega|\ge1/2$.

Averaging $\nu(F_\omega^2)$ over $\omega$ now gives at least $3/32$. Select a deterministic $\omega$ attaining at least this value. A single flip can change only the contributions of blocks containing the flipped site, since each choice depends solely on internal edges. Thus each jump is at most $C/m$, even on failure configurations. There are at most $s^d$ relevant sites, so the sum of squared jumps is $O(s^{-d})=O(R^{-d})$. This proves (1) for $\alpha=d$. No auxiliary randomness is added to the common heat-bath updates.
