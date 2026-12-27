# The scalar Aviles–Giga Γ-limit in dimensions three and higher

**Peiwei Wu and Qian Peng** · December 26, 2026

[Read the paper](main.pdf) · [LaTeX source](main.tex) · [Lean 4 companion](higher-dim-ag-lean4-v1.3.1.tar.xz) · [Exact arithmetic checks](verify.py) · [MIT license](LICENSE)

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

Theorems 1 and 2 of [Qian Peng and Peiwei Wu, *The Aviles–Giga Γ-limit on planar Lipschitz domains with free and clamped boundary conditions*](https://doi.org/10.5281/zenodo.25659805) give the $d=2$ counterpart. Together the papers give the dimensional dichotomy for the scalar free and exactly clamped problems in strong $W^{1,1}$ on bounded Lipschitz domains.

The planar paper uses $2I_\varepsilon$. In the normalization here, its finite free limit is the integral of the cubed jump size with coefficient $1/6$. Finiteness also requires the eikonal constraint and finite variation of the two entropy productions specified there. With the admissible clamp and zero scalar trace, an outward gradient trace adds $4/3$ per unit length. In $d\ge 3$ both costs vanish. The higher-dimensional proof is independent of the planar density theorem.

## Proof guide

- **Sections 2–4** — Lemma 3 replaces jumps inside the original gradient field, leaving the potential unchanged near the boundary of each replacement ball. The directional increment formula (11) turns small squared jump mass into a diffuse energy bound. Inward translations and interpolation on simplices give free recovery on Lipschitz domains.
- **Sections 5–7** — Proposition 4 constructs a bounded-gradient lift. For the boundary distance $\delta$, put $Q=D\delta$ and $S_r=\{r\le\delta<2r\}$. Lemma 5 controls both the squared jump mass on $S_r$ and the normalized increment below for $0<\varepsilon\le r/3$ and $\lvert h\rvert\le1$.

$$
\frac1{\varepsilon}\int_{S_r}
 \left|Q(x-\varepsilon h)-Q(x)\right|^2\,dx
 \le C r^{1/(2(d+1))}.
$$

The positive power makes the dyadic sum finite. Equation (23) follows by smoothing a fixed approximation before shrinking its distance collar.

- **Sections 8–10** — These sections treat state fluxes, distance singularities of different codimensions, and the change in the limit under convergence of the potentials alone.

## Lean 4 companion

**Lean proves the lower constraints and the one-dimensional wall minimum. The full Γ-limits remain conditional in Lean.** For the fold on the unit ball, the one-dimensional minimum is $4/3$ per unit area. The paper's vanishing cost uses multidimensional competitors.

| Result | What Lean proves | What the argument still needs |
| --- | --- | --- |
| Theorem 1 and Corollary 2 | On bounded open sets, finite liminf forces $\lvert Du\rvert=1$ under strong $W^{1,1}$ convergence and $\lvert Du\rvert\le1$ under strong $L^1$ convergence of potentials. Clamping preserves the scalar zero-extension condition. | General recovery requires sharp approximations and smoothing estimates. Free affine potentials with unit gradient have an explicit zero-cost recovery. |
| Lemma 3 | Vitali selection and finite truncation give disjoint balls. A separate numerical estimate proves decay given a local comparison. | The construction must identify the jump measure, select good levels, glue the fields without seams and control support and errors. |
| Proposition 4 and Lemma 6 | The clamped Green data imply the vector trace $-\nu$. Given chart and trace estimates, `Matching.matching_lift` derives both rates in the collar. | The geometric trace identification, fractional trace criterion and bounded-gradient lift require analytic proofs. |
| Cubic fluxes on the two-sphere | An integer certificate proves rank 42 on the 48 reduced coefficients. The kernel consists of translations and infinitesimal rotations. | Reduction of an arbitrary polynomial to this basis and rigidity for general smooth fluxes remain analytic. |

### The strip estimate in the recovery argument

In `HigherAG/Translations.lean`, `free_by_translations` and `clamp_by_translations` use a sharp family with decaying budgets and eventually admissible approximants converging in scalar $L^1$. Lean integrates the local bounds using directional domination and convergence, vanishing inner energy and strip estimates. The kernel route derives the local bound from supplied convolution identities. The clamped theorem assumes the trace theorem and requires recovery data for compatible normals.

The clamped criterion requires the increment estimate on strips starting at $7\varepsilon\le s<R$. The last partial strip is bounded by the full strip starting at $7\varepsilon$. Lemma 5 covers this range since $3\varepsilon\le s$. Choose $R$ small enough that all translated points stay in the distance collar. The geometric estimate remains analytic.

### Verification record

The 47 modules contain **297 theorems and lemmas** (250 theorems and 47 lemmas) among 484 named source declarations. The recorded `nanoda_bin` run checked **56,575 declarations** without errors, including 697 project declarations with generated constants and 55,878 dependencies. The source audit found no proof placeholders, custom axioms or uses of `native_decide`. The only axioms in the export are `propext`, `Classical.choice` and `Quot.sound`.

## Reproduction

Download the linked Lean archive into the manuscript directory if it is missing. Check the distributed files before rebuilding the PDF. These commands also verify the unpacked companion without running Lean.

~~~sh
shasum -a 256 -c SHA256SUMS.txt
tar -xJf higher-dim-ag-lean4-v1.3.1.tar.xz
python3 -IB LEAN_BUNDLE/check_hashes.py --paper . --manifest 4a29d179fa78002f82e3915a0e7046151dde6b1c1080905c51b39918ca50b028
~~~

Inside `LEAN_BUNDLE/`, see `SCOPE.md` for the theorem correspondence, `verification.json` for the audit record and `logs/04_nanoda.log` for the declaration count. The `--paper .` check compares the accompanying `main.tex` and `verify.py` with the recorded hashes. The [package checksums](SHA256SUMS.txt) cover the distributed files. For Section 8, Lean proves separate flux estimates and pairing continuity. The BV chain rule, limiting fold argument and extension to general jump costs remain analytic.

Run these commands in the directory containing the manuscript.

~~~sh
tectonic main.tex
python3 -B verify.py
~~~

The figure and bibliography are embedded in the LaTeX source. Tectonic may download missing TeX packages on its first run. The verifier uses only the Python standard library on macOS or Linux with Python 3.8 or later.

The script checks selected cone, line and ring calculations, 154 tilt and join cases including the limiting rims, simplex slopes and the powers in the strip and cutoff estimates. Exact elimination on 48 coefficients of cubic vector fields restricted to the two-sphere gives rank 7 for the planar sample and rank 42 after transverse tests. The six remaining directions are translations and infinitesimal rotations. The transverse residual for the planar cubic extended by zero is $432/625$.

These finite tests check algebraic identities. The covering, coarea, BV, trace and convergence arguments, as well as the classification for general continuously differentiable fluxes, are proved analytically in the paper.
