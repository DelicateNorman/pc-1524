# A line-majority test at $\beta\ge2$

Let $k$ be the least odd integer at least $2\log R$. In each of a packing of side-$(6k+1)$ cubes use a coordinate square $[-3k,3k]^2$ and a central horizontal line $I$ of $k$ consecutive vertices. Put $F=\operatorname{sign}\sum_{i\in I}\sigma_i$. We claim that there is a placement with
$$
 k\,\nu\left(\left|\sum_{i\in I}\sigma_i\right|=1\right)\le C R^{-1/3}. \tag{5}
$$
This is an estimate under any of the boundary mixtures in (1). Only the eventual dynamical use requires the full law to be spin-flip symmetric.

## Conditional reference probability

Under the reference conditional on past marks, the fresh marks on the square dominate independent bond percolation of density $\tanh\beta$. We give a planar estimate for that independent process. Write $q=1-\tanh\beta$ and $a=3e q<59/200$.

Except with probability $O(k(3q)^k)$, there are horizontal open crossings of the top and bottom strips $[-2k,2k]\times[k,2k]$ and $[-2k,2k]\times[-2k,-k]$, and vertical open crossings of the corresponding left and right strips. Indeed failure of a horizontal crossing gives a dual top-to-bottom path of closed edges: take the interface between vertices reachable from the left and their complement. In each face the interface has even degree; on both top and bottom there are odd numbers of exits since the row starts reachable and ends unreachable, and neither side has exits. Thus some component connects the two sides in the dual direction. A simple such path has length at least $k$, with $O(k)$ possible first steps and at most three choices per further step. Sum over lengths and apply the same argument to each strip.

These crossings are connected, since in each corner square two crossings in perpendicular directions must intersect. Every open path from the central line to the boundary of the large square meets this connected frame: consider the side of first exit from the smaller square with coordinates bounded by $2k$, and its traversal of the corresponding strip.

Include every boundary vertex in the set of vertices that reach the large boundary by open paths in the square. Cut edges between this set and its complement are closed. Their duals have even degree everywhere (nothing exits at the boundary), so decompose them into edge-disjoint simple dual circuits. Each nonreaching line vertex lies inside at least one such circuit: a horizontal ray to the right boundary crosses the cut an odd number of times. A circuit of length $j$ contains at most $j$ line vertices in its interior.

If at least $(k-1)/2$ line vertices do not reach the boundary, there is therefore an edge-disjoint collection of closed circuits, each enclosing a line vertex, of total length at least $(k-1)/2$. The number of possible length-$j$ circuits of this kind is at most $2k j 3^j$: choose a vertex inside on the line, a crossing of its rightward ray within $j$ steps, an orientation, then continue without backtracking. Use the union bound on collections, independence on disjoint edges and the exponential weight for total length. Dropping disjointness only **after** replacing probabilities by products bounds the probability by
$$
 \exp\left\{-(k-1)/2+2k\sum_{j\ge4}j a^j\right\}
 \le e^{1/2-2k/5}
$$
since $2a^4(4-3a)/(1-a)^2<1/10$ for $a\le59/200$. Thus except with probability $O(e^{-k/3})$ a single cluster contains more than $(k+1)/2$ line sites. This last event is increasing in the open set. By domination and equality of spins on open edges, the conditional reference probability of a near tie is $O(e^{-k/3})$.

## Transferring the event

Do not assume domination for the actual boundary mixture. In line order write $s_i=\sigma_i\sigma_{i+1}$. The near-tie indicator is an even spin function and hence a function $f(s_1,\ldots,s_{k-1})$ with sup norm one. In each argument use the inverse observation transform
$$
 f\longmapsto Z,\quad Z(0)=f(-1),\qquad
 Z(1)=\frac{f(1)-(1-p)f(-1)}p .
$$
Its conditional expectation given the spin product is $f$, with norm cost at most $(2-p)/p=a_\beta$. The tensor product estimates the event using only line marks, with norm at most $a_\beta^{k-1}$. Apply (2) in its upper-bound direction, using the previous conditional probability estimate and $M\ge c(R/k)^d$. On some line,
$$
 \nu\left(\left|\sum_{i\in I}\sigma_i\right|=1\right)
 \le C e^{-k/3}+C a_\beta^{k-1}k^{d/2}R^{-1/2}.
$$
Here $2\log(\coth 2)<1/12$, so multiplication by $k$ still gives (5). For simple rational checks of both constants, $3e(1-\tanh 2)=6e/(e^4+1)$ decreases as a function of $e$ here, and $2\log(\coth 2)\le4/(e^4-1)$. Use $e>2.718$ in each.
