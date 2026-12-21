# From shapes to a finite SU(3) Hamiltonian

**shape-su3-r1 · Research draft for review.** This supplements the [shape programme](KTO_SHAPE_OPERATORS_SU3_INTEGRATION_PROGRAM_2026-09-30.md) and the [v6.2 ledger](V6_2_RESEARCH_STATUS.md). No archived claim is upgraded. The interacting estimate below is an argument to audit. Neither numerical checks nor the cited background papers certify it.

## What information survives?

Take the raw input as given. No distribution on it is needed here. Choosing an incidence graph, local SU(3) action, Haar reference measure, metric and Hamiltonian adds assumptions. They do not follow from randomness or the absence of memory.

A regular centred m-gon has $3/\gcd(m,3)$ distinct images under rotations by multiples of 120°. On a single loop the vertex gauge quotient leaves a holonomy U up to conjugation. Set $z=\mathrm{Tr}(U)/3$. Its characteristic polynomial is

$$
t^3-3zt^2+3\bar z t-1.
$$

Thus z determines the unordered eigenvalues and hence the conjugacy class. The two-angle parametrisation is $(e^{ia}+e^{ib}+e^{-i(a+b)})/3$. Repeated eigenvalues give the deltoid boundary. Multiplying U by a central cube root of unity rotates z. Passing to $w=z^3$ identifies exactly these orbits, with a singleton at zero.

This is an extra identification. For two loops based at the same point, take $U=\mathrm{diag}(1,i,-i)$ and choose $V=U$ or $U^{-1}$. Both individual traces stay 1, while $\mathrm{Tr}(UV)$ is respectively −1 or 3. Joint conjugation preserves this mixed trace. Single-loop shapes alone miss the relative alignment. We therefore keep shared edge variables.

## Electric benchmark

Use a finite connected simple graph, one copy of SU(3) per unoriented edge with inverses for reverse traversal. Gauge transformations act by $U_{ab}\mapsto g_a U_{ab}g_b^{-1}$. Work in the invariant sector of product Haar space. Use the bi-invariant metric $-2\mathrm{Tr}(XY)$ on anti-Hermitian generators, $\Delta\le0$ and $c>0$. The one-edge Casimir is

$$
C(p,q)=(p^2+pq+q^2+3p+3q)/3.
$$

By Peter–Weyl, edge energies add. A vertex with only one incident nontrivial representation cannot support a singlet. Every nonempty support therefore contains a cycle. If the girth is $\ell$, the least nonconstant energy of $-c\Delta$ is exactly $4c\ell/3$. The trace around a shortest cycle attains it and integrates to zero. A tree has only constants in this sector.

On an isolated cycle the characters diagonalise the class functions with energies $c\ell C(p,q)$. Centre neutrality requires $p-q=0$ modulo 3. Among nontrivial neutral labels the minimum is $(1,1)$ with Casimir 3, since labels of total degree at least 3 already exceed 3. Its character is $9|w|^{2/3}-1$. Here functions of w use the pushforward measure and operator domain inherited from the loop. The apparent increase from $16c/3$ to $12c$ on a square is entirely due to discarding observables. A single plaquette potential containing $\Re z$ breaks this extra symmetry.

## Interacting estimate to check

Use simple square plaquettes, counted once, with at most q plaquettes per edge (q ≤ 4 in open three-dimensional cubic boxes). Set

$$
H/c=-\Delta+V,\qquad V=\lambda\sum_p(1-\Re z_p),\qquad \lambda\ge0.
$$

Here $z_p$ is the normalised trace of the ordered product around p. Put

$$
k=3/4,\quad R=k/4,\quad x=q\lambda,\quad F=x/\sqrt6,\quad B=x/2,\quad A=\pi/(2\sqrt k),
$$

$$
\Phi(y)=AF(1+2y/k)+(B+2y^2)/(2k).
$$

**Proposed sufficient condition.** If $\Phi(R)<R$, the gap above the simple ground state is at least $3c/8$, uniformly over these finite graphs. The bound applies also after restriction to the gauge-invariant subspace with excitations.

1. **Local derivatives.** Ricci on each factor is k times the metric by the negative quarter Killing form formula. A unit tangent insertion has Hilbert–Schmidt norm $1/\sqrt2$ even on an inverted edge. Cauchy–Schwarz in a normalised trace bounds one derivative by $1/\sqrt6$ and a mixed derivative on distinct edges by $1/6$. Each square has three other edges. Thus $\|\nabla_i V\|_\infty\le F$ and $\sum_{j\ne i}\|V_{ij}\|_\infty\le B$ in block operator norm.

2. **Ground state.** On the compact connected product the scalar elliptic ground state $\Omega$ is strictly positive and simple, hence gauge invariant by normalisation. Write $u=-\log\Omega$, $L=\Delta-2\nabla u\cdot\nabla$, $S_{ij}=\nabla_i\nabla_j u$, $M_{ij}=\sup\|S_{ij}\|_{\rm op}$ and $K=\max_i\sum_j M_{ij}$. The ground equation is $\Delta u=|\nabla u|^2+E_0/c-V$. Partial Bochner gives

$$
\tfrac12 L|\nabla_i u|^2=\sum_j\|S_{ij}\|_{\rm HS}^2+k|\nabla_i u|^2-\langle\nabla_i u,\nabla_i V\rangle .
$$

At a maximum this yields $\|\nabla_i u\|_\infty\le F/k$.

3. **Distinct factors.** Differentiate the scalar equation once on each factor $i\ne j$. Each covector contributes one Ricci term. Derivatives on distinct factors commute, so the third derivatives from the squared gradient give the drift and there is no mixed curvature term. With the rough covariant Laplacian in the drift operator,

$$
L^\nabla S_{ij}=2k S_{ij}+2\sum_l S_{il}S_{lj}-V_{ij}.
$$

Choose a maximising point and two unit singular vectors with positive contraction. Extend by radial parallel transport. Their first and pure radial second covariant derivatives vanish at the point, so the contracted scalar maximum gives $2kM_{ij}\le2(M^2)_{ij}+\|V_{ij}\|_\infty$. Summing off-diagonal entries gives at most $(2K^2+B)/(2k)$ for each off-diagonal row sum.

4. **Diagonal blocks.** Let X be a unit left-invariant field on factor i. It is Killing with geodesic flow. For $h=Xu$, commutation with the scalar Laplacian gives $\Delta h=2S(X,\nabla u)-XV$, hence $\|\Delta h\|_\infty\le 2KF/k+F$. For the unweighted heat semigroup $T_t$, Bochner implies

$$
|\nabla T_t f|^2\le k(T_t f^2-(T_t f)^2)/(e^{2kt}-1).
$$

Indeed integrate $2T_s|\nabla T_{t-s} f|^2$ from zero to t using the gradient contraction with exponent k. Integrating $\nabla T_t\Delta h$ to infinity then gives $\|\nabla h\|_\infty\le A\|\Delta h\|_\infty$ since the integral of $\sqrt{k/(e^{2kt}-1)}$ equals A. Now $Xh=S(X,X)$ and every unit tangent direction on i occurs this way. Thus $M_{ii}\le A(2KF/k+F)$.

5. **Continuation and spectrum.** Together these yield $K\le\Phi(K)$. This inequality alone allows a large branch. Scale V by $\tau\in[0,1]$. On each fixed finite graph simplicity and elliptic regularity give continuous dependence of u in the twice continuously differentiable norm. Starting from zero, K cannot first reach R because the same upper estimates apply throughout and $\Phi(R)<R$. Symmetry of M gives $\|S\|_{\rm op}\le K$ by the row and column sum bound. The weighted Ricci tensor is therefore at least $(k-2R)g$. Integrating weighted Bochner against $\Omega^2$ times Haar yields $\|Lf\|_2^2\ge(k-2R)\|\nabla f\|_2^2$. Conjugation by multiplication by $\Omega$ identifies $-L$ with $(H-E_0)/c$, giving the proposed bound.

## Reproduction and limits

The margin is $9/64-x(3\pi/(2\sqrt{18})+1/3)$. With q = 4, λ = 0.024 passes and 0.025 is inconclusive. At zero the UI switches to the sharper exact benchmark. Run **node scripts/test-shape-space.cjs** for geometry, Casimir and margin checks. These tests do not compute the interacting spectrum.

The ground-state transform supplies a present-state Markov semigroup. Its stationary measure and gap depend on the operator. Even with a fixed invariant law and accessibility, scaling a generator by any positive constant scales its gap. For physical time t the proposed estimate would give centred norm contraction at most $\exp(-3ct/8)$. No fundamental time interpretation is assumed.

The estimate concerns a small magnetic coefficient relative to the electric term. Extending it requires control along a physical scaling trajectory, construction of the limiting theory, nontrivial observables and transfer of the bound in fixed physical units. A continuum solution for all compact simple gauge groups remains open.

Background: [deltoid geometry](https://arxiv.org/abs/1503.07123), [Hamiltonian conventions](https://arxiv.org/abs/hep-lat/0311014), [related strong-coupling curvature work on a different measure](https://arxiv.org/abs/2204.12737), [Clay problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).
