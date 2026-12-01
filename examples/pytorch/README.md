# PyTorch breaks its own documented rule

`layers.json` here is for [pytorch/pytorch](https://github.com/pytorch/pytorch) at commit
`dda1c907ad430a353606c7dfcd98e61c7b763f49` (2,606 Python modules of the `torch` package, tests and benchmarks excluded). PyTorch is BSD-3-licensed;
nothing of its source is copied here, only module names and the import graph between them.

![Rings view for PyTorch: the 31 imports from torch._inductor.runtime back into torch._inductor, in lime](rings-dark.png)

## The rule

PyTorch writes this one down itself, in `torch/_inductor/runtime/README.md`: the output code of Inductor *"will import `torch` and
`torch._inductor.runtime`, but should not import from other files in `torch._inductor.*`"*. One motivation it gives is that Triton compile
subprocesses can load the runtime while mocking out most of `torch`. The layers here are exactly that: `torch._inductor.runtime` may import
`torch` but not the rest of `torch._inductor`. Nothing else in `torch` is judged.

## What it finds

1,521 imports cross between the three layers; **31 go from `runtime` back into the rest of `torch._inductor`**, in 12 runtime modules:
`triton_heuristics` (9), `autotune_cache` (4), `compile_tasks` (4), `benchmarking` (2), `coordinate_descent_tuner` (2), `triton_lazy_compile` (2), the `caching`
package (6 across four modules) and `cache_dir_utils`, `static_triton_launcher` (1 each). They reach for `torch._inductor.config`, `utils`, `codecache`, `cache_key`
and `remote_cache`. Several are deferred imports inside a function, which keeps import time down but still ties the runtime to the compiler; one,
`runtime/benchmarking.py`, imports `torch._inductor.config` at the top of the module. The rule as written covers any import, so all 31 count.

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/pytorch/layers.json --modules examples/pytorch/modules.json`
(the source uses Python 3.14 syntax, so scanning it yourself needs Python 3.14).

Not fixed here: the code is PyTorch's, and some of these may have been judged worth the exception. The page turns "the runtime should stay independent"
into a list of 31 imports, which is also what a CI limit (`--max-breaks 31`, then lower) would hold.

## The 31 imports

### runtime imports inductor (31)

- `torch._inductor.runtime.autotune_cache` -> `torch._inductor.cache_key`
- `torch._inductor.runtime.autotune_cache` -> `torch._inductor.codecache`
- `torch._inductor.runtime.autotune_cache` -> `torch._inductor.config`
- `torch._inductor.runtime.autotune_cache` -> `torch._inductor.remote_cache`
- `torch._inductor.runtime.benchmarking` -> `torch._inductor.config`
- `torch._inductor.runtime.benchmarking` -> `torch._inductor.utils`
- `torch._inductor.runtime.cache_dir_utils` -> `torch._inductor.utils`
- `torch._inductor.runtime.caching.config` -> `torch._inductor.config`
- `torch._inductor.runtime.caching.context` -> `torch._inductor.codecache`
- `torch._inductor.runtime.caching.context` -> `torch._inductor.config`
- `torch._inductor.runtime.caching.encoders` -> `torch._inductor.fx_passes.pad_mm`
- `torch._inductor.runtime.caching.encoders` -> `torch._inductor.pattern_matcher`
- `torch._inductor.runtime.caching.interfaces` -> `torch._inductor.utils`
- `torch._inductor.runtime.compile_tasks` -> `torch._inductor.codecache`
- `torch._inductor.runtime.compile_tasks` -> `torch._inductor.compile_worker.watchdog`
- `torch._inductor.runtime.compile_tasks` -> `torch._inductor.config`
- `torch._inductor.runtime.compile_tasks` -> `torch._inductor.utils`
- `torch._inductor.runtime.coordinate_descent_tuner` -> `torch._inductor.config`
- `torch._inductor.runtime.coordinate_descent_tuner` -> `torch._inductor.utils`
- `torch._inductor.runtime.static_triton_launcher` -> `torch._inductor.utils`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.codecache`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.codegen.cuda.compile_utils`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.compile_fx`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.compile_worker.watchdog`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.config`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.heuristics.registry`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.metrics`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.triton_bundler`
- `torch._inductor.runtime.triton_heuristics` -> `torch._inductor.utils`
- `torch._inductor.runtime.triton_lazy_compile` -> `torch._inductor.async_compile`
- `torch._inductor.runtime.triton_lazy_compile` -> `torch._inductor.codecache`

