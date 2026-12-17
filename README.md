# Sharp Coding-Radius Exponents, Finite-Support Hyperuniformity, and ℓ¹-Closure for Finitary Factors of i.i.d.

**Preprint archive · v2.0.0**

The shared Two-Point Realizability repository hosts the maintained manuscript and Lean project. This repository archives individual releases for the paper's Zenodo record.

[Maintained paper](https://github.com/foundanotusedname/two-point-realizability/tree/main/papers/hyperuniform-ffiid) · [Versioned source](https://github.com/foundanotusedname/two-point-realizability/tree/v2.0.0/papers/hyperuniform-ffiid) · [v2.0.0 DOI](https://doi.org/10.5281/zenodo.25334365) · [Zenodo versions](https://doi.org/10.5281/zenodo.25257389)

[Read the PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [References](paper/refs.bib) · [Formal proofs](formalization/README.md)

Every finitary coding of a hyperuniform binary factor of i.i.d. on $\mathbb Z^d$ has infinite $d$th coding-radius moment. Finitary factors attain the critical tail $O(t^{-d})$ at every real density in $(0,1)$. Their covariance can have finite support at all planar densities and at half filling in $d\ge3$.

| Result | Statement |
| --- | --- |
| Theorem 1 | Vanishing lower variance per site forces divergence of the weighted optimal local prediction error series. At fixed density the infimum of variance per site over radius-$r$ block factors has order $(1+r)^{-d}$. |
| Theorem 2 | One field realizes both the critical radius tail and the absolute covariance tail in every dimension. The finite-support planar moments imply number rigidity for every stationary realization. At half filling in $d\ge3$, the construction realizes relatively open sets of covariances on finite symmetric enlargements. |
| Theorem 3 | At every real density in $d\ge2$, finitely supported covariances of hyperuniform finitary factors are dense in all summable realizable hyperuniform covariances in $\ell^1$ at the same density. The approximation has an explicit error bound. |
| Theorem 4 | The inverse-filter variance is at least $v/m$, with a positive gap under ergodicity of the $m$th power. Equality forces a cyclic factor. At rational densities a segment has finitary realizations precisely away from its cyclic endpoint, with fixed signs and support near that endpoint. |
| Box-law proposition | The displacement covariances of fixed-cardinality box laws have an explicit affine hull. Full-support laws characterize relative interior and admit finitary covariance realizations. |

## Formal proofs

The [Lean 4.19.0 / Mathlib4 v4.19.0 project](formalization/README.md) contains the declarations for all four theorems and the box-law proposition, with their transitive source dependencies. The proof index links the statements to their Lean definitions and records source hashes and axiom dependencies.

## Reproduction of the finite checks

Use Python 3.10 or later with assertions enabled and Lean 4.19.0. Place the matching `lean` and `lake` executables on PATH. The finite checks use only the Python standard library and Lean's bundled libraries. From the extracted root on Windows, run

```powershell
py -X utf8 verify.py
```

On Linux or macOS use `python3 -X utf8 verify.py`. The command builds fresh copies of all seven Lean modules with Lake, audits theorem dependencies, reruns five finite checks, and checks the paper's braces, environments, labels and bibliography. Temporary build products are removed on exit. Use a writable checkout. For Lean alone run `py -X utf8 lean/verify.py`. The release logs are [the axiom report](lean/logs/axioms.txt) and [Python results](scripts/verify.log). The Lean audit accepts only the standard logical dependencies `propext`, `Classical.choice` and `Quot.sound`.

To rebuild the PDF as well, put Tectonic on PATH and run `py -X utf8 verify.py --pdf`. Use `--paper-only --pdf` to rebuild just the paper. Tectonic includes BibTeX and needs a populated TeX bundle cache or network access on its first run. The supplied [bibliography style](paper/compact.bst) is local. With a cached bundle the paper can also be compiled in `paper/` by `tectonic -C --untrusted main.tex`. On Overleaf upload `main.tex`, `refs.bib` and `compact.bst` together and set XeLaTeX as the engine. For a local TeX distribution run XeLaTeX, BibTeX on `main`, then XeLaTeX twice.

## Citation and license

> foundanotusedname (2026). *Sharp Coding-Radius Exponents, Finite-Support Hyperuniformity, and ℓ¹-Closure for Finitary Factors of i.i.d.*. Preprint, version 2.0.0.

[Tagged paper archive](https://github.com/foundanotusedname/paper1-hyperuniform-ffiid/releases/tag/v2.0.0) · [Zenodo versions](https://doi.org/10.5281/zenodo.25257389) · [Citation metadata](CITATION.cff)

The manuscript uses CC BY 4.0, and the code uses MIT. [License](LICENSE)
