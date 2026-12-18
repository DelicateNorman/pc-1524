# Magnetization tests

Put $B=\lfloor R^{1/(2d)}\rfloor$. In each of the side-$B$ subcubes use the same relative placement of a side-$k$ tile $A$, where
$$
 k=\left\lfloor\frac{\log R}{16d^2(1+\log a_{\beta_{\rm F}})}\right\rfloor,\qquad n_A=k^d .
$$
We take $R$ sufficiently large throughout. Write $F_A=\sum_{x\in A}\sigma_x$. Estimate $F_A^2$ by summing the path products of the previous section over ordered pairs, choosing coordinate paths inside the tile. This has absolute value at most $n_A^2 a_\beta^{dk}$. For $\beta\ge\beta_{\rm F}$ we have $a_\beta^{dk}\le R^{1/(16d)}$, and the resulting error in (2) is
$$
 O_{\beta,d}(n_A^2 R^{-1/4+1/(16d)})=o(1).
$$
The conditional expectation required in (2) is bounded below by the free side-$B$ second moment on that tile.

## At and below the Curie temperature

For every finite $S$ containing $x$, use the [Duminil-Copin–Tassion criterion, Section 2 after Theorem 2.1](https://arxiv.org/abs/1502.03050):
$$
 \sum_{i\in S,j\notin S,\ i\sim j}\tanh(\beta)\langle\sigma_x\sigma_i\rangle_{S,\rm free}\ge1
 \qquad(\beta\ge\beta_{\rm F}).
$$
Indeed the supremum of inverse temperatures admitting a strict inequality in the other direction for some finite set is $\beta_{\rm F}$. Strict inequality for a fixed set would persist slightly to the right, so the endpoint is included. We use the convention of one factor $\exp(\beta\sigma_i\sigma_j)$ per undirected unit bond.

Take $x$ in the central half of $A$ and $S$ successively the centered cubes of integer radius 1 through $\lfloor k/5\rfloor$. Each inner shell contributes at least $1/(2d\tanh\beta)$ to the sum of free correlations from $x$ on the side-$B$ cube, by monotonicity and the bound on the number of outgoing bonds per site. The shells are disjoint. Summing over these $x$ and using (2), there exists a tile with
$$
 \nu(F_A^2)\ge c n_A k. \tag{3}
$$
Here and below positive constants may depend on $\beta,d$ and can change between uses. For a spin-flip symmetric $\nu$ the second moment is a variance.

## Strictly below the Curie temperature

We improve (3) to $c n_A^2$ for every $\beta>\beta_{\rm F}$. Choose fixed $\beta_{\rm F}<\beta_0<\beta_1<\beta$. On a side-$B$ cube compare the free law with the one pinning its inner vertex boundary to all plus. Equivalently for even observations identify all boundary sites, allowing either common sign.

At any $\lambda\in[\beta_0,\beta_1]$ the difference of the two log partition functions is $O(B^{d-1})$. Indeed changing the boundary pattern affects only $O(B^{d-1})$ edges, and there are at most $\exp(O(B^{d-1}))$ patterns. The derivative of wired minus free is the sum of the nearest-neighbor correlation differences, all nonnegative. Integrating, choose $\lambda_B$ in this interval at which this sum is $O(B^{d-1})$. The existence of a good parameter is sufficient; it need not be the target $\beta$.

Couple the two random-cluster edge configurations in order at $\lambda_B$. The total expected number of differing marks is $O(B^{d-1})$, since on each edge the probability of opening is $(1-e^{-2\lambda_B})(1+\langle\sigma_i\sigma_j\rangle)/2$. Pack disjoint side-$k$ tiles inside the cube. There is a tile whose internal marks differ with probability $O(k^d/B)$ by averaging. For every pair there, the correlation difference is therefore at most
$$
 O(a_{\beta_0}^{dk} k^d/B)=o(1)
$$
by the path estimator. There is no need for an open connection to stay inside the tile.

In the plus law each mean is at least the positive spontaneous magnetization at $\beta_0$. For instance the finite plus boundary dominates the restriction from larger volumes by the monotone spin update, and the inequality with the positive-field limit follows by first using the same small positive field, then taking it to zero on the fixed cube. Monotonicity in inverse temperature here follows from wired connections. The pair expectation is at least the product of the means by positive association, or by the probability that both sites connect to the wired vertex. It follows that all the free correlations in the selected tile are bounded below by a fixed positive constant at $\lambda_B$, hence also at $\beta$. Use this placement in each side-$B$ subcube in (2). For some tile,
$$
 \nu(F_A^2)\ge c n_A^2. \tag{4}
$$
