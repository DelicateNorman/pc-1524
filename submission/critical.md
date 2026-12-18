# At the pure critical point

For a cube $T$ of side $k$, take $F=S_T/|T|$. Its squared jumps sum to $4/|T|$. We need a lower bound on $\nu(S_T^2)/|T|$. In the conventions of the marking expansion, $p_c=1-e^{-2\beta_{\rm F}}$ by the wired connection representation of plus magnetization. In the plane this is the self-dual point by [Beffara and Duminil-Copin, Theorem 1](https://arxiv.org/abs/1006.5073).

## Two dimensions

Take concentric coordinate squares of integer radii $m,2m,3m$ inside $\Lambda$, $m=\lfloor R/8\rfloor$, and let $T$ be the smallest. With probability bounded below, even the wired law has **no** connection from $T$ to the exterior leaves. Indeed, in $[-2m,2m]\times[m,2m]$ require no vertical crossing using the edges in the rectangle. Require the three rotated versions as well. The upper crossing bound of [Duminil-Copin, Hongler and Nolin, Theorem 1](https://arxiv.org/abs/0912.4253) applies to each under any outside wiring by conditioning on the other edges. The four decreasing events have joint probability at least the product under the wired law. A path from $T$ to its first hit of the radius-$2m$ square boundary would cross one of the rectangles. By domination the required probability bound survives opposing pins.

For a free square of side $k$ the correlation is at least $c k^{-1/4}$ between points in two fixed disjoint interior subsquares of positive relative side, separated by a positive relative distance. This follows by scaling the square to a fixed domain in [Chelkak, Hongler and Izyurov, Theorem 1.1 and (1.2)–(1.3)](https://arxiv.org/abs/1202.2838): the normalized limit is positive, continuous and uniform there. The diagonal mesh convention changes a constant. Summing over those pairs and using (2) gives $\nu(S_T^2)/|T|\ge c R^{7/4}$.

## Two finite estimates for three dimensions

For a finite $S$ containing $x$, the [Duminil-Copin–Tassion criterion after Theorem 2.1](https://arxiv.org/abs/1502.03050) gives
$$
 \tanh(\beta_{\rm F})\sum_{u\in S,v\notin S,\ u\sim v}G_S(x,u)\ge 1. \tag{3}
$$
Indeed $\beta_{\rm F}$ is the supremum of inverse temperatures admitting a strict reverse inequality for some finite set. Strict inequality on a fixed set persists slightly to the right. Thus $\sum_{x,y\in T}G_T(x,y)\ge c |T| k$: take each $x$ in the central half and use every centered cube of radius $1$ to $\lfloor k/5\rfloor$. These give disjoint inner shells, each contributing at least $1/(2d\tanh\beta_{\rm F})$ by monotonicity.

For $T=[-k,k]^3$ and $W=[-3k,3k]^3$ or their translates, we also need
$$
 \min_{x,y\in T} G_W(x,y)\ge c k^{-12}. \tag{4}
$$
Here and below using $2k+1$ instead of $k$ for the side only changes constants. For two points on an axis at distance $2j$, $1\le j\le k$, apply (3) on the radius-$j$ cube about the first. Some point on the facing face has correlation at least $c j^{-2}$ by symmetry. Reflect in that face to get the same bound from the other end. Positive association of the two connection events in $W$ gives $c j^{-4}$. An odd distance costs at most one more bond with correlation $\tanh\beta_{\rm F}$ as a lower bound. Concatenate the three coordinate segments and use positive association again. This extends the axial construction of [Pei, Lemma 5.1](https://arxiv.org/abs/2612.12311); we do not use the preprint's one-arm conclusions.
