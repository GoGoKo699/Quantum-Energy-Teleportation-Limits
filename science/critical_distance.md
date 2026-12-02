# The optimal one-site protocol at criticality

[Model and energy accounting](model.md) · [Critical Ising stiffness](local_stiffness.md) · [Related work](../references/RELATED_WORK.md)

Consider the infinite, translation-invariant critical Ising ground state obtained from the periodic rings in [Local excitation stiffness](local_stiffness.md). In the Pauli normalization used there, the field and bond strength are both $`J>0`$. Alice measures the spin at site $`a`$ and Bob controls the spin at site $`b`$, at separation $`r=|a-b|\geq 2`$. Bob's energy neighborhood is $`C=\{b-1,b,b+1\}`$, with

```math
H_B=-J[Z_b+X_b(X_{b-1}+X_{b+1})].
```

Take the thermodynamic limit at fixed $`r`$ first. Then take $`r`$ large. The operations have the same one-way, no-evolution interface as in the [model](model.md). Alice may use any instrument on her spin, Bob any outcome-dependent local CPTP map, and the objective is average reduction of the system's energy with every outcome counted.

**Theorem.** For all sufficiently large $`r`$, the optimum equals

```math
\begin{gathered}
E_{\rm opt}(r)=\frac{\sqrt{\xi^2+4J^2 c_r^2}-\xi}{2},\\
\xi=\frac{4J}{\pi},\qquad c_r=\langle Y_aY_b\rangle.
\end{gathered}
```

Alice measures $`Y_a`$ and Bob rotates about $`X_b`$ with the angle chosen from her result. This is the protocol and achieved value of [Hotta](../references/RELATED_WORK.md#hotta2008). The theorem makes that achieved value optimal over the full local operation class at large separation. In particular,

```math
E_{\rm opt}(r)\sim \frac{\pi J}{4}c_r^2=\Theta(Jr^{-9/2}).
```

Hotta obtained the $`r^{-9/2}`$ law for the protocol using the exact $`Y`$ correlation. Here it limits every protocol in the specified class.

## 1. Weak steering makes unitary feedback sufficient

This step holds for any finite receiver neighborhood whose stationary reference marginal $`\omega_C`$ has positive all-operator stiffness and faithful Bob marginal. For any operator $`L`$ on Bob's system, write

```math
\mathcal D_L(H_B)=L^\dagger H_B L-\tfrac12\{L^\dagger L,H_B\}.
```

For a CPTP map $`\Phi`$, split each Kraus operator as $`K_j=c_jI+L_j`$, with $`\mathrm{Tr}(L_j)=0`$, and let $`G`$ be the Hermitian imaginary part of $`\sum_j\overline{c_j}L_j`$. Trace preservation gives the exact operator identity

```math
\Phi^\ast(H_B)-H_B=i[H_B,G]+\sum_j\mathcal D_{L_j}(H_B).
\qquad\text{(1)}
```

Indeed, the trace-preservation condition replaces the scalar and Hermitian cross terms by $`-\tfrac12\{\sum_j L_j^\dagger L_j,H_B\}`$. The anti-Hermitian cross terms give the commutator in (1).

Ground-state stationarity gives $`\langle[H_B,L^\dagger L]\rangle=0`$. Hence $`\mathrm{Tr}(\omega_C\mathcal D_L(H_B))=\langle L^\dagger[H_B,L]\rangle`$. For traceless $`L`$ this is at least $`d_\ast\lVert L\rVert_2^2`$, where $`\lVert\cdot\rVert_2`$ is the unnormalized Hilbert–Schmidt norm and $`d_\ast=\kappa_B\lambda_B>0`$. To see the norm bound, minimize $`\langle(L-zI)^\dagger(L-zI)\rangle`$ over $`z`$. Faithfulness bounds it below by $`\lambda_B\min_z\lVert L-zI\rVert_2^2=\lambda_B\lVert L\rVert_2^2`$. Since $`\lVert\mathcal D_L(H_B)\rVert\leq 2h_B\lVert L\rVert_2^2`$, strict positivity persists for all traceless $`L`$ at once on a trace-norm neighborhood of $`\omega_C`$.

Now minimize the energy over unitaries on $`B`$ for a conditional state $`\sigma`$ close to $`\omega_C`$, and call one minimizer $`U`$. In the reference state, a unitary costs at least $`d_\ast\lVert L\rVert_2^2`$ by (1), so only scalar unitaries minimize the reference cost. Compactness, modulo scalar phases, implies that every minimizing $`U`$ approaches the identity modulo phase as $`\sigma\to\omega_C`$. Thus $`\tau=U\sigma U^\dagger`$ lies in the same strict-positivity neighborhood for sufficiently small steering. Stationarity under all further local unitaries at $`\tau`$ gives $`\mathrm{Tr}(\tau\,i[H_B,G])=0`$ for every Hermitian $`G`$. By (1), all further local channels then have nonnegative energy cost. A competitor at $`\sigma`$ can be implemented at $`\tau`$ by prepending $`U^\dagger`$ to the competitor. Therefore $`U`$ minimizes the energy over **all** CPTP maps in the branch. Local operators in these expressions are tensored with identity outside their support.

## 2. Critical Ising response for arbitrary effects

Use a nonzero one-site effect $`q(I+xX_a+yY_a+zZ_a)`$, where $`q>0`$ and $`e=(x,y,z)`$ lies in the unit Bloch ball. Let $`m=2/\pi`$, the ground-state $`Z`$ polarization. The effect probability is $`q n(e)`$ with $`n(e)=1+mz`$. Write $`W_r(e)`$ for the conditional state on $`C`$ multiplied by $`n(e)`$. With centered cross-marginals $`T_j(r)`$ defined by

```math
\begin{aligned}
\mathrm{Tr}\bigl(T_j(r)O_C\bigr)
&=\langle \sigma_j^a O_C\rangle
-\langle\sigma_j^a\rangle\langle O_C\rangle,\\
W_r(e)&=n(e)\omega_C+\sum_j e_jT_j(r).\qquad\text{(2)}
\end{aligned}
```

the conditional state is $`W_r(e)/n(e)`$. Here $`\sigma_j^a`$ is one of $`X_a,Y_a,Z_a`$. The one-site connected $`XX`$, $`YY`$ and $`ZZ`$ autocorrelations all tend to zero in the critical ground state [Pfeuty](../references/RELATED_WORK.md#pfeuty1970).

These autocorrelation limits imply $`\lVert T_j(r)\rVert_1\to0`$ without requiring a decay rate for every operator on $`C`$. In the Hilbert-space representation of the translation-invariant state, apply translations to the vector of a centered one-site Pauli operator. Its overlap with every fixed translate of itself tends to zero by the autocorrelation limit. Finite linear combinations of those translates are dense in the cyclic subspace of this vector. Projection onto that subspace and norm approximation then show that the overlap with the vector of any fixed $`O_C`$ tends to zero. Since $`C`$ has fixed finite dimension, convergence for an operator basis implies trace-norm convergence in (2). The denominator $`n(e)\geq1-m`$ gives convergence of the normalized branch state uniformly over the ball, including effects with arbitrarily small $`q`$. Section 1 applies for every branch when $`r`$ is large enough.

For a local generator $`g\cdot\sigma^b`$ with real $`g`$, the energy derivative at the identity in the state $`W_r(e)`$ is

```math
2Jc_r(y,-x,0)\cdot g.
\qquad\text{(3)}
```

The derivative of $`X_b`$ is $`i[H_B,X_b]=2JY_b`$. The derivative of $`Y_b`$ is real and odd under spin parity, so it can correlate only with $`X_a`$ among the single-site Pauli effects. Stationarity of $`X_aY_b`$ makes that correlation equal to $`-\langle i[H,X_a]Y_b\rangle=-2Jc_r`$. The derivative of $`Z_b`$ is imaginary and even under spin parity. Every one-site Pauli effect has either the wrong parity or the wrong reality to correlate with it. The unconditioned derivatives vanish by stationarity. Together these facts give (3).

For $`U(g)=\exp(i g\cdot\sigma^b)`$, the quadratic energy cost in the reference state is $`g^{\mathsf T}Dg`$. The local means in the exact Ising solution, or the real part of the [local energy form](local_stiffness.md#exact-all-operator-stiffness), give

```math
D=\mathrm{diag}(d_x,d_y,d_z)
=\mathrm{diag}(4J/\pi,12J/\pi,8J/\pi).
\qquad\text{(4)}
```

The use of this real form for unitary rotations follows the all-channel argument in Section 1. That argument uses positivity of the full complex form.

## 3. The optimal measurement for all sufficiently large separations

Let $`F_r(e)`$ denote the optimal energy decrease evaluated on the unnormalized state $`W_r(e)`$. The total yield of a POVM with effects $`q_\ell(I+e_\ell\cdot\sigma^a)`$ is $`\sum_\ell q_\ell F_r(e_\ell)`$, with $`\sum_\ell q_\ell=1`$ and $`\sum_\ell q_\ell e_\ell=0`$. The same constraints hold as integrals for a continuous outcome space. Convexity of $`F_r`$ follows by maximizing a linear function of $`W_r(e)`$ over Bob's channels. Spin parity and complex conjugation preserve $`H_B`$ and the ground state. They make $`F_r`$ even in $`x`$ and in $`y`$ separately.

The unitaries minimizing the branch energy all lie near the identity modulo phase at large $`r`$, uniformly over the ball. In the real rotation coordinates $`g`$, the cost Hessian tends uniformly near $`g=0`$ to $`2n(e)D`$ at the identity. Its positivity gives a unique minimizer there. The minimum has the following expansion with convergence of its first two derivatives in $`e`$:

```math
\frac{F_r(e)}{c_r^2}\ \longrightarrow\
F_0(e)=\frac{J^2}{1+mz}
\left(\frac{y^2}{d_x}+\frac{x^2}{d_y}\right).
\qquad\text{(5)}
```

To justify dividing by $`c_r^2`$ even though other correlations in (2) can decay more slowly, denote the energy increase along $`U(g)`$ by $`f(e,g;T)`$. Solve its stationarity equation in the form

```math
\nabla_g f(e,g;T)-\nabla_g f(e,0;T)+s\,2J(y,-x,0)=0.
```

Treat $`s`$ and the finite tuple of matrices $`T`$ as independent parameters. At $`s=0`$ the small solution is $`g=0`$ for all small $`T`$. The implicit function theorem applies uniformly on a neighborhood of the compact Bloch ball since $`n(e)`$ is bounded away from zero and $`D`$ is positive. Smooth dependence therefore factors the solution as $`g=s\,v(e,T,s)`$, where

```math
v(e,0,0)=-\frac{J}{n(e)}D^{-1}(y,-x,0)^{\mathsf T}.
```

On the physical data set $`s=c_r`$ and $`T_j=T_j(r)`$. Taylor's formula for $`f`$ at $`g=0`$, with (3) as its linear term, factors its value at this solution as $`c_r^2`$ times a smooth function. Taking $`T\to0`$ and $`c_r\to0`$ gives (5) and its derivative convergence. The Ising correlation $`c_r`$ is nonzero for large $`r`$ by [Hotta's asymptotic](../references/RELATED_WORK.md#hotta2008).

On the unit sphere the affine function $`F_0(0,1,0)+b_0z`$, with $`b_0=-mJ^2/d_x`$, exceeds $`F_0(e)`$ by

```math
\frac{J^2}{1+mz}
\left[\frac{1-m^2}{d_x}z^2+
\left(\frac{1}{d_x}-\frac{1}{d_y}\right)x^2\right].
\qquad\text{(6)}
```

Both coefficients are positive. Equality holds exactly at the two $`Y`$ poles, and the difference has positive Hessian in the sphere coordinates $`(x,z)`$ near each pole.

For the exact $`F_r`$, let $`b_r`$ be its $`z`$ derivative at $`(0,1,0)`$ in the sphere chart $`y=\sqrt{1-x^2-z^2}`$. By (5), after normalizing by $`c_r^2`$, subtracting the affine function through that pole with slope $`b_r`$ preserves the strict gap outside fixed small pole neighborhoods. Inside each neighborhood, the Hessian of the difference remains positive definite by (5) and (6). The two poles are stationary and have the same value by the even symmetries and the choice of slope. This makes

```math
F_r(e)\leq F_r(0,1,0)+b_r z
```

on the sphere for every sufficiently large $`r`$. The inequality extends to the full ball by convexity. Averaging over any POVM cancels the slope term. The projective $`Y_a`$ measurement at the two poles attains the upper bound.

## 4. Evaluating the two optimal branches

At either $`Y`$ pole the state is invariant under the combined action of parity and complex conjugation. The unique near-identity rotation is therefore fixed by $`U\mapsto Z_b\overline U Z_b`$. In the $`g`$ coordinates this sends $`(g_x,g_y,g_z)`$ to $`(g_x,-g_y,-g_z)`$, so the optimum is a rotation about $`X_b`$. In either branch, $`X_bH_BX_b-H_B=2JZ_b`$ and $`\langle Z_b\rangle=2/\pi`$ by parity. The energy increase at angle $`\theta`$ is consequently

```math
\xi\sin^2\theta\ \pm\ 2Jc_r\sin\theta\cos\theta.
```

Minimizing it gives the displayed energy optimum. The expansion for small $`c_r`$ and the exact Ising $`c_r=\Theta(r^{-9/4})`$ give its stated distance law. This proof gives a sufficiently-large-separation result and leaves the first separation at which exact optimality holds undetermined. The [finite verifier](../verification/README.md#critical-ising-distance-protocol) checks the local response, channel certificate and measurement support inequality at sampled finite-ring data.
