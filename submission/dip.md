# From early agreement to a finite Gibbs test

In continuous time use rate-one clocks at every site. Let $p(t)$ denote the annealed one-site disagreement probability on the infinite lattice at time $t$, with the two fair starts. The marks in the preceding sections are auxiliary equilibrium variables, not the uniforms of this dynamics.

In the three rows of the theorem respectively put
$$
 D(t)=\frac{t}{\log t},\qquad \frac{t}{(\log t)^d},\qquad
 t^{d/(d+1/3)}.
$$
We claim that for some finite $K$ and all sufficiently large $t$,
$$
 p(t)\ge e^{-K D(t)}. \tag{6}
$$
We give the details because the growing box and the last row's rare event require keeping costs exponential in its volume. The strategy and the estimates leading to (8) below are adapted from [Titov, §§2–5](https://github.com/DTitovAI/physics-commons-research/blob/c4c441fea21ee02b725a182aa7d97621f8ec8af8/pc-1524-spin-glass-coalescence/proof.md).

Suppose $p(t)<e^{-K D(t)}$ at arbitrarily large times, with $K$ a fixed sufficiently large number to be chosen. The probability of a backward path of length at least $r$ from one site is at most
$$
 \sum_{j\ge r}(2dt)^j/j!\le e^{2de t-r}.
$$
For a given walk, ordered distinct clock points have expected count $t^j/j!$ by the Poisson factorial moment formula, even when the walk revisits sites. This constructs the infinite process locally and lets us compare both starts using a single backward exploration.

Use an auxiliary torus of side $5r+5$ for $r=\lceil(2de+2)t\rceil$ and write $n=(5r+5)^d$. Take a fixed cube $\Lambda$ of side $R=\lfloor D(t)^{1/d}\rfloor$. It is embedded for large $t$. A union bound gives annealed full disagreement probability at most $n(p(t)+e^{-2t})$ on the auxiliary torus. The event that all internal bonds of $\Lambda$ are positive costs at most $d R^d\log 2$ in negative log probability. Since $D(t)=o(t)$ and $\log t=o(D(t))$, there exists a fixed such environment with
$$
 \varepsilon:=\Pr(\text{full configurations unequal at }t)\le e^{-KD(t)/2}
$$
for $K>4d\log 2$ and sufficiently large selected $t$. Full disagreement is nonincreasing, whether or not one-site disagreement is.

## Cost of shifting the input time

Write $\Phi_{a,b}$ for the update map, $\mu$ for the law at time $t$ from a fair vector, $\pi$ for the auxiliary Gibbs law, $P_s$ for the semigroup and $\mathcal E$ for its stationary Dirichlet form. Starting from the same fair vector $U$ at two different times,
$$
 \Pr(\Phi_{-v,t}(U)\ne\Phi_{0,t}(U))\le3nv\varepsilon \qquad (v\ge0).
$$
Partition the extra interval into small pieces of length $h$. A single extra update changes the fair input to one with density at most two relative to the fair law. Compare the two outputs to the output from an independent fair vector through the same later map. Each change costs at most $3\varepsilon$ conditional on one attempt; two or more attempts cost at most $(nh)^2/2$ unconditionally. Sum and let the mesh vanish at fixed $n,t,v$.

Differentiation of the law at time $t$ therefore gives $\|\dot\mu\|_1\le6n\varepsilon$. Set $w=\sqrt{\mu/\pi}$. Since $\mu(x)\ge 2^{-n}e^{-nt}$ by no attempts and $\pi(x)\ge2^{-n}e^{-2d\beta n}$,
$$
 4\mathcal E(w,w)\le -\frac{d}{dt}D(\mu\Vert\pi)
 \le6n^2(t+\log 2+2d\beta)\varepsilon . \tag{7}
$$
The first inequality follows by detailed balance and $(a-b)(\log a-\log b)\ge4(\sqrt a-\sqrt b)^2$ applied per jump; the second uses $\sum_x\dot\mu(x)=0$.

For any odd observable $F$ bounded by a polynomial in $t$, the comparison with $v=t$ shows
$$
 |\mu(FP_t F)|\le 2\|F\|_\infty^2(3nt+1)\varepsilon.
$$
Indeed start at $-t$ and compare the output at $t$ to a fresh independent fair input evolved from time 0 under the same updates after 0. The latter output is independent of the state at 0 and has mean zero under $F$ by spin-flip symmetry. The extra $\varepsilon$ compares two independent fair inputs. Reversibility gives
$$
 |\langle wF,P_t(wF)\rangle_\pi-\mu(FP_t F)|
 \le\|F\|_\infty^2\, t\mathcal E(w,w).
$$
The two expressions integrate $F(x)F(y)$ against the geometric and arithmetic symmetrizations of $\mu(x)P_t(x,y)$ respectively. The difference of measures is nonnegative in the latter minus former direction, with mass $1-\langle w,P_t w\rangle_\pi\le t\mathcal E(w,w)$ by spectral calculus.

For $V=\mu(F^2)>0$ the spectral theorem and Jensen's inequality now give
$$
 V\exp\{-t\mathcal E(wF,wF)/V\}
 \le\langle wF,P_t(wF)\rangle_\pi\le e^{-KD(t)/3}. \tag{8}
$$
The upper estimate absorbs polynomial prefactors. It applies uniformly to the block tests used here; these may be chosen after fixing the environment and $\mu$.
