# The scalar Aviles–Giga Γ-limit in dimensions three and higher

**Peiwei Wu and Qian Peng** · December 26, 2026

[Read the paper](main.pdf) · [LaTeX source](main.tex) · [Lean 4 companion](higher-dim-aviles-giga-lean4-l93.tar.xz) · [Exact arithmetic checks](verify.py) · [MIT license](LICENSE)

[Zenodo concept DOI for all versions](https://doi.org/10.5281/zenodo.25665008) · [Citation metadata](CITATION.cff)

On the unit ball, the fold $u(x)=|x_d|$ has a jump of size two across its equator. A one-dimensional transition costs $4/3$ per unit area in the normalization below. In every dimension $d\ge 3$ the same fold admits smooth approximations with energy tending to zero. Figure 1 shows how the extra tangential direction makes this possible.

## The two limits

Let $\Omega$ be a bounded Lipschitz domain in $\mathbb R^d$, $d\ge 3$. The energy is

$$
I_\varepsilon(v)=\frac12\int_\Omega
\left(\varepsilon |D^2v|^2+\frac{(1-|Dv|^2)^2}{\varepsilon}\right)\,dx .
$$

The effective domain consists of $v\in W^{2,2}(\Omega)$ with $Dv\in L^4(\Omega)$. This last condition matters when $d>4$. The exact clamp prescribes both $v=0$ and $\partial_\nu v=-1$ in the Sobolev trace sense, with $\nu$ outward. There is no sign constraint on the potential.

Theorem 1 gives the Γ-limits in strong $W^{1,1}$. Each limit is zero on the class indicated below and infinite elsewhere.

| Boundary data | States of zero limiting cost |
| --- | --- |
| Free | All $u\in W^{1,1}(\Omega)$ with $\lvert Du\rvert=1$ almost everywhere |
| Exact clamp with $\nu\in H^{1/2}(\partial\Omega;\mathbb R^d)$ | The same eikonal potentials with zero scalar trace |
| Exact clamp with $\nu\notin H^{1/2}(\partial\Omega;\mathbb R^d)$ | None. The admissible class is empty for every $\varepsilon>0$. |

For an admissible clamp the limiting gradient may point outwards or have no boundary trace at all. Section 1.1 gives both examples on a ball. In strong $L^1$ of the potentials, Corollary 2 replaces the unit sphere by the closed unit ball. Recovery of the zero potential then shows that gradients can fail to be strongly precompact even at vanishing energy.

## Comparison with the plane

Theorems 1 and 2 of [Qian Peng and Peiwei Wu, *The Aviles–Giga Γ-limit on planar Lipschitz domains with free and clamped boundary conditions*](https://doi.org/10.5281/zenodo.25660176) give the $d=2$ counterpart. Together the papers give the dimensional dichotomy for the scalar free and exactly clamped problems in strong $W^{1,1}$ on bounded Lipschitz domains.

The planar paper uses $2I_\varepsilon$. In the normalization here, its finite free limit is the integral of the cubed jump size with coefficient $1/6$. Finiteness also requires the eikonal constraint and finite variation of the two entropy productions specified there. With the admissible clamp and zero scalar trace, an outward gradient trace adds $4/3$ per unit length. In $d\ge 3$ both costs vanish. The higher-dimensional proof is independent of the planar density theorem.

## Proof guide

- **Sections 2–4** — Lemma 3 replaces jumps inside the original gradient field, leaving the potential unchanged near the boundary of each replacement ball. The directional increment formula (11) turns small squared jump mass into a diffuse energy bound. Inward translations and interpolation on simplices give free recovery on Lipschitz domains.
- **Sections 5–7** — Proposition 4 constructs a bounded-gradient lift. For the boundary distance $\delta$, put $Q=D\delta$ and $S_r=\{r\le\delta<2r\}$. Lemma 5 controls both the squared jump mass on $S_r$ and the normalized increment below for $0<\varepsilon\le r/4$ and $\lvert h\rvert\le1$.

$$
\frac1{\varepsilon}\int_{S_r}
 \left|Q(x-\varepsilon h)-Q(x)\right|^2\,dx
 \le C r^{1/(2(d+1))}.
$$

The positive power makes the dyadic sum finite. Equation (23) follows by smoothing a fixed approximation before shrinking its distance collar.

- **Sections 8–10** — These sections treat state fluxes, distance singularities of different codimensions, and the change in the limit under convergence of the potentials alone.

## Lean 4 companion

**The formalization is partial.** Suppose the energies have finite liminf on a bounded open set. Lean proves that $|Du|=1$ almost everywhere under strong $W^{1,1}$ convergence and $|Du|\le 1$ almost everywhere under strong $L^1$ convergence of the potentials. Under clamping, the scalar zero-extension condition persists. Given the weak Green formula, zero scalar trace and the prescribed normal component, Lean also derives the vector trace $T=-\nu$.

The full Γ-limits in Theorem 1 and Corollary 2 remain conditional in Lean. In `HigherAG/Main.lean`, `free_limits` assumes `Sharp` and `Smoothing`. The clamped result `clamped_limits` assumes `TraceTheorem` and `RecoveryInputs`, which requires the recovery constructions when the normal is compatible. The identification of the geometric traces, the fractional trace criterion and the bounded-gradient lift remain analytic.

### Recovery hypotheses

- **P1.1 · Iteration of scalar mass bounds.** In `Replacement.lean`, `finite_replacement` iterates bounds on the mass captured and the cost of replacement. The predicate `Rounds` concerns pairs of real numbers and can encode the desired approximation directly. Selecting disjoint balls, gluing the BV fields, and proving compact support of the change and uniform error control in Lemma 3 remain analytic.
- **P1.2 · Fixed-field upper bound.** In `Collar.lean`, `LayerEstimate.eventual` gives $F(\varepsilon)<B+t$ for every $t>0$ and all sufficiently small positive $\varepsilon$. The converse follows on paper by taking an empty strip sum ($N=0$). Thus `Smoothing` already assumes a strongly convergent, eventually admissible family for each fixed sharp field $y$ with this bound for $B=C\,\mathrm{mass}(y)$ and a common $C$. The fixed-field bound, including the clamped collar estimates, remains analytic. Lean combines these families into one recovery family for each target.

### Verification record

The 18 modules contain **127 theorems** among 195 named source declarations. The remote `nanoda_bin` run checked **51,565 declarations** without errors. This total includes 260 project declarations, counting generated constants, and 51,305 dependencies. The source audit found **0 sorry**, 0 `admit`, 0 custom axioms and 0 uses of `native_decide`. The export uses only the standard axioms `propext`, `Classical.choice` and `Quot.sound`. The finite rank calculation below is a separate Python check.

## Reproduction

Check the distributed files before rebuilding the PDF. The following commands also unpack the companion and verify its internal manifest without running Lean.

~~~sh
shasum -a 256 -c SHA256SUMS.txt
tar -xJf higher-dim-aviles-giga-lean4-l93.tar.xz
(cd LEAN_BUNDLE && shasum -a 256 -c SHA256SUMS)
~~~

Inside `LEAN_BUNDLE/`, see `SCOPE.md` for the theorem correspondence, `verification.json` for the audit record and `logs/04_nanoda.log` for the declaration count. The manuscript hash in that record identifies the original source used in the audit. The [package checksums](SHA256SUMS.txt) cover the updated source and PDF. The mathematical statements, proofs and Python verifier are unchanged.

Run these commands in the directory containing the manuscript.

~~~sh
tectonic main.tex
python3 -B verify.py
~~~

The figure and bibliography are embedded in the LaTeX source. Tectonic may download missing TeX packages on its first run. The verifier uses only the Python standard library on macOS or Linux with Python 3.8 or later.

The script checks selected cone, line and ring calculations, 154 tilt and join cases including the limiting rims, simplex slopes and the powers in the strip and cutoff estimates. Exact elimination on 48 coefficients of cubic vector fields restricted to the two-sphere gives rank 7 for the planar sample and rank 42 after transverse tests. The six remaining directions are translations and infinitesimal rotations. The transverse residual for the planar cubic extended by zero is $432/625$.

These finite tests check algebraic identities. The covering, coarea, BV, trace and convergence arguments, as well as the classification for general continuously differentiable fluxes, are proved analytically in the paper.
