# Sharp Coding-Radius Exponents, Finite-Support Hyperuniformity, and ℓ¹-Closure for Finitary Factors of i.i.d.

**Preprint and verification code, v1.0.0**  ·  [Read the PDF](paper/main.pdf)  ·  [LaTeX](paper/main.tex)  ·  [References](paper/refs.bib)

How far must a coding rule read into independent randomness to generate one bit of a hyperuniform lattice field? The paper derives a representation-wise lower bound and constructs examples attaining the critical tail even when all sufficiently distant pairs have zero covariance.

| Result | Statement and scope |
| --- | --- |
| Theorem 1 | Vanishing lower variance per unit volume in any dimension forces divergence of the weighted optimal local prediction error series. Every finitary representation has infinite dth radius moment. The infimum of variance per unit volume for radius-r block factors is of order (1+r)⁻ᵈ. |
| Theorem 2 | Tail O(t⁻ᵈ) at all real densities with summable covariance. With **finite covariance support**, the same tail holds at every density for d = 2, and at half filling for d ≥ 3, including a relatively open set on enlarged supports. |
| Theorem 3 | At each real density in (0,1) for d ≥ 2, masked flows give finitary fields with nonpositive off-diagonal covariances of finite support. Equation (1.1) bounds the absolute-sum approximation error for every summable realizable hyperuniform covariance at the same density. |
| Theorem 4 | The inverse-filter variance is at least v/m, with an explicit positive gap under ergodicity of the mth power. Equality forces a cyclic factor. Mixed-sign limits can lose every mixing realization, including at irrational density. A rational-density segment exhibits the transition at fixed support and signs near one endpoint. |

The input can contain a sequence of independent uniforms at each site. Radius measures spatial range. A finite covariance support bound does not imply finite dependence. The critical exponent is attained for the examples above, with no assertion that every prescribed kernel admits such a coding. Exact real parameters in the existence proofs may be noncomputable.

> **AI-assisted research disclosure.** Under the author's direction, large language model agents were used extensively for mathematical exploration, proof drafting, literature auditing, and generation of Lean 4 and Python verification code. Lean 4.19.0 checks the finite algebraic and combinatorial certificates identified in the verification table. Most of the proofs, including all analytic and infinite-volume arguments, remain pen-and-paper proofs. The author welcomes independent expert scrutiny and feedback.

## Reproduction

Use Python 3.10 or later with assertions enabled and Lean 4.19.0. Place the matching `lean` and `lake` executables on PATH. All checks use only the Python standard library and Lean's bundled libraries. From the extracted root on Windows, run

```powershell
py -X utf8 verify.py
```

On Linux or macOS use `python3 -X utf8 verify.py`. The command builds fresh copies of all seven Lean modules with Lake, audits theorem dependencies, reruns five finite checks, and checks the paper's braces, environments, labels and bibliography. Temporary build products are removed on exit. Use a writable checkout. For Lean alone run `py -X utf8 lean/verify.py`. The release logs are [the axiom report](lean/logs/axioms.txt) and [Python results](scripts/verify.log). The Lean audit accepts only the standard logical dependencies `propext`, `Classical.choice` and `Quot.sound`.

To rebuild the PDF as well, put Tectonic on PATH and run `py -X utf8 verify.py --pdf`. Use `--paper-only --pdf` to rebuild just the paper. Tectonic includes BibTeX and needs a populated TeX bundle cache or network access on its first run. The supplied [bibliography style](paper/compact.bst) is local. With a cached bundle the paper can also be compiled in `paper/` by `tectonic -C --untrusted main.tex`. On Overleaf upload `main.tex`, `refs.bib` and `compact.bst` together and set XeLaTeX as the engine. For a local TeX distribution run XeLaTeX, BibTeX on `main`, then XeLaTeX twice.

## Verification scope

| Lean modules under [lean/TwoPoint](lean/TwoPoint) | Machine-checked finite statements | Mathematical proof in the preprint |
| --- | --- | --- |
| Law, Block | Integer-weighted finite distributions and binary moments | Infinite field and conditional probability arguments |
| CriticalB | Count quantization, rectangular mixed differences and rational pivotal steps | Resampling, local prediction, martingale and tail arguments |
| QuartetB | Signed energy, finite output moments and cancellation given suitable intensities | Packing, dominance of prescribed intensities and spatial tail bounds |
| B2Endpoint | Cleared-denominator formulas for variance calibration, barycentric cancellation and representative sampling | Continuous integrals, random geometry, exact planar covariance and reading cost |
| FluxB1 | Divergence and curl, finite masks, count covariance and correction inequalities | Extinction, Haar masks, real densities, limits in absolute sum |
| ResidueB1 | Cost of residues, integer lattice constraints and box correction algebra | Spectral inversion, ergodicity, equality classification and full box construction |

The 131 checked theorems include finite-law prerequisites. The full four theorems are proved on paper. The [Python scripts](scripts) test finite instances and exact identities. They do not simulate the infinite constructions. The square-root example checks integrality and addition using integer square roots and discrete face data.

## Citation and licensing

> foundanotusedname (2026). *Sharp Coding-Radius Exponents, Finite-Support Hyperuniformity, and ℓ¹-Closure for Finitary Factors of i.i.d.*. Preprint and verification code, [version 1.0.0](https://github.com/foundanotusedname/paper1-hyperuniform-ffiid/releases/tag/v1.0.0).

[GitHub repository](https://github.com/foundanotusedname/paper1-hyperuniform-ffiid) · [Tagged release](https://github.com/foundanotusedname/paper1-hyperuniform-ffiid/releases/tag/v1.0.0) · [Citation metadata](CITATION.cff)

The code and documentation use the MIT license. The manuscript is available under CC BY 4.0. See [LICENSE](LICENSE).
