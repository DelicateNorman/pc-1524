# From contacts to a three-dimensional test

Use the cubes $T\subset W\subset\Lambda$ of (4). Write $H_W$ for contacts counted inside $W$. We claim
$$
 \Pr(A\cap T\ne\varnothing,\ B\cap T\ne\varnothing)
 \le C k^{15}\mathbb E H_W. \tag{6}
$$
We adapt the complement and edge insertion argument of [Pei, Lemma 5.2 and Proposition 5.3](https://arxiv.org/abs/2612.12311) to two entire sets of opposite pins. Keep a sum rather than extracting one pair. First fix the exterior.

## Paths through the complement

When $H_W>0$ charge the event directly to $H_W$. Otherwise let $U=W\setminus(A\cup B)$ and suppose both sets hit $T$, say at $x\in A,y\in B$. Then
$$
 c k^{-12}\le G_W(x,y)
 \le \sum_{\substack{a\in A\cap W,\ u\in U\\ a\sim u}}
      \sum_{\substack{b\in B\cap W,\ v\in U\\ b\sim v}} G_U(u,v).
$$
Indeed the finite zero-field Simon–Lieb inequality for $i\in S\subset D$, $j\in D\setminus S$ gives
$$
 G_D(i,j)\le\sum_{r\in S,s\in D\setminus S,\ r\sim s}G_S(i,r)G_D(s,j),
$$
dropping a factor $\tanh\beta\le1$ (see the finite-volume step in the [proof of Lemma 2.7](https://arxiv.org/abs/1502.03050), with $h=0$). Apply it from $y$ in $W$ with $S=W\setminus A$; every exit starts in $U$ since there is no contact. Then apply it from each $u$ in $W\setminus A$ with $S=U$. Bound the last factors by one. The lower bound is (4).

Given the sets $A,B$ and the marks incident to either, all remaining edges have free FK law in the remaining graph: their components have no pins and all outgoing edges are closed. In particular $G_U(u,v)$ is bounded above by the conditional probability of $u\leftrightarrow v$ by a path in $U$, by removing the other edges. This includes $u=v$.

## Counting preimages

In each such connected realization, open the edge $vb$. It attaches a free component to the negative pins; it never joins unlike pins. The configuration weight is multiplied by $p/[2(1-p)]$ (possibly below one), and $au$ is now a contact in $W$. For each ordered pair of oriented edges $(au,vb)$ this change is injective: close $vb$ to recover the input. In any output the first edge has at most $H_W$ choices oriented from positive to negative, and the second has at most $2d|W|$ choices. Thus the expected sum of the indicated connection indicators is at most $C k^3\mathbb E H_W$. Together with the direct case this proves (6). Averaging allows any mixture.

Pack disjoint $W$'s. By (5) some placement satisfies $\mathbb E H_W\le C k^3 R^{-1/2}$, as there are at least $c(R/k)^3$ choices. Take $k=\lfloor\delta R^{1/36}\rfloor$ for fixed small enough $\delta>0$. Then (6) is at most $C k^{18}R^{-1/2}\le1/2$. At least one of the two miss probabilities in (2) is at least $1/4$. By (3) and its shell consequence, $\nu(S_T^2)/|T|\ge c k$. This proves (1) with $\alpha=1/36$.
