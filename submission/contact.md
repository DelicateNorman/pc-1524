# Controlling contacts of opposite pins

Work first with fixed exterior data, in the enlarged graph of the clean cube. Let $H$ count edges joining $A$ and $B$, **including leaf edges** (all these contacts are closed). Uniformly over these data,
$$
 \mathbb E H\le C R^{d-1/2}. \tag{5}
$$
The proof uses cluster exploration conditional on the spins as in [Pei, §§3–4](https://arxiv.org/abs/2612.12311), with a change to handle *opposite* pinned signs. An edge between these signs cannot itself take a Bernoulli opening trial. We change the spin law, recolor **only for a probability bound**, and use three explorations.

## Paying for the boundary

Write $b=2dR^{d-1}$ for the number of leaves and $m\le C_d R^d$ for the number of edges including leaf edges. Let $Q$ be the joint law of spins and marks with all leaves free. The prescribed leaf pattern under $Q$ has probability at least $(1+e^{2\beta})^{-b}$ by conditioning on the interior spins. Conditioning on it gives exactly the fixed-data experiment.

Keep the division of the leaves into two groups fixed even under $Q$. Define their reached sets by open edges as before. Let $E_h$ be the **edge** event that these sets are disjoint and have at least $h$ contact edges. Under $Q$, given edges, the probability that every leaf has spin plus is at least $2^{-b}$ since at most $b$ components touch leaves. Hence
$$
 \Pr(H\ge h\mid\text{prescribed leaves})
 \le [2(1+e^{2\beta})]^b\ Q(E_h,\ \text{all leaf spins plus}).
$$

## Three counts

Fix any spin configuration with all leaves plus. Call an edge eligible if its spins agree. For each of the two groups of leaves and then their union, explore all vertices reachable from that starting set. Test untested eligible edges incident to the growing set, including internal edges, until there are none. Use a fixed priority rule. For the resulting set $D$ write $k(D)$ for the number of eligible edges incident to it (each counted once), $o(D)$ for the number open among them, and $\Delta(D)=p k(D)-o(D)$.

The individual exploration reveals independent Bernoulli trials up to its stopping time since eligibility is already fixed and each next edge depends only on past outcomes. Continue with fresh trials to $m$ if necessary. A union bound over possible stopping lengths and Hoeffding's inequality give
$$
 Q(|\Delta(D)|\ge u\mid\text{spins})\le 2m e^{-2u^2/m}\qquad(u>0).
$$
On $E_h$, every edge between $A$ and $B$ is now eligible and closed. It is counted twice in $k(A)+k(B)$ and once in $k(A\cup B)$, with all other counts canceling. Therefore
$$
 \Delta(A)+\Delta(B)-\Delta(A\cup B)=pH\ge ph.
$$
A union bound gives $6m\exp(-2p^2 h^2/(9m))$ for the conditional probability of $E_h$. Independence **between** explorations is unnecessary. Taking $h=C_0 R^{d-1/2}$ with $C_0$ sufficiently large beats the boundary cost, leaving at most $\exp(-cR^{d-1})$. Since $H\le m$, this proves (5), also after mixing.
