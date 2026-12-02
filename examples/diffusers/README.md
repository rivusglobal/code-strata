# Diffusers: modular blocks that import the standard pipelines

`layers.json` here is for [huggingface/diffusers](https://github.com/huggingface/diffusers) at commit
`facc812ea3c686f9a3d5d0503a4650d3ed0ff432` (1,170 Python modules under `src/`, tests and examples excluded). Diffusers is Apache-2.0
licensed; nothing of its source is copied here, only module names and the import graph between them.

![Rings view for Diffusers: the modular pipeline blocks on top, the standard pipelines in the middle, the rest of the library at the bottom, the 25 imports from blocks into the standard pipelines in lime](rings-dark.png)

## The rule

Diffusers states it in its agent reference for modular pipelines,
[`.ai/references/modular.md`](https://github.com/huggingface/diffusers/blob/facc812ea3c686f9a3d5d0503a4650d3ed0ff432/.ai/references/modular.md#L317), under "Gotchas":
*"**Importing from standard pipelines.** The modular and standard pipeline systems are parallel — modular blocks must not import from
`diffusers.pipelines.*`. For shared utility methods (e.g. `_pack_latents`, `retrieve_timesteps`), either redefine as standalone functions or
use `# Copied from diffusers.pipelines.<model>...` headers."*

The layers here are that sentence. "Modular blocks" is the per-model packages under `diffusers.modular_pipelines` (28 of them: `flux`,
`wan`, `qwenimage`, `ltx2`, ...), one layer; `diffusers.pipelines` is another; the rest of the library (`models`, `schedulers`, `utils`,
`hooks`, ...) is a third that anything may import. The shared framework files at the top of `modular_pipelines` (`modular_pipeline`,
`modular_pipeline_utils`, `components_manager`, `mellon_node_utils`, `step_callback`) are not blocks, so they go with the rest; counting them
as blocks too adds 3 (`modular_pipeline` imports `pipelines.auto_pipeline`, `pipeline_loading_utils` and `pipeline_utils`), for 28.
I found no check for the rule in the repo (the ruff `banned-api` entry in `pyproject.toml` is about tests), so it is a written rule.

## What it finds

3,705 imports cross between the three layers; **25 go from a modular block into `diffusers.pipelines`**, from 19 modules. These are imports
that cross the rule as written, for the Diffusers maintainers to judge; they are not bugs, and no blame is meant.

- By model: `ltx2` 8, `cosmos` 4, `flux` 3, `hunyuan_video1_5` 3, `flux2` 2, `stable_diffusion_xl` 2, then `ideogram4`, `qwenimage` and `wan` (1 each).
- Most reach for a helper in the same model's standard pipeline: `image_processor` (5), `ltx2.utils` (3), `pipeline_cosmos3_omni` (3),
  `pipeline_utils` (2). Two import `FluxPipeline` itself from `diffusers.pipelines`.
- The code knows: a comment above the imports in `modular_pipelines/ltx2/encoders.py` cites the rule (*"modular.md gotcha #1"*) and lists where each
  imported name should move.
- The next gotcha in the same file, *"Don't import utilities from another model's modular pipeline"*, is not in this config (one layer per model
  makes no readable page). Counted separately on the same graph it has 3: `flux.inputs` imports `qwenimage.inputs`, and `p_h3_image` imports
  `p_image_oss` twice.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/diffusers/layers.json --modules examples/diffusers/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/diffusers/layers.json --out modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- No imports are unresolved. Diffusers loads many classes lazily through `_LazyModule` and `_import_structure` strings; those are not
  import statements, so they are not in the graph. An import of a package (`from ...pipelines import FluxPipeline`) counts as an import of
  `diffusers.pipelines`.
- Tests, examples, `utils/`, `scripts/` and `benchmarks/` are outside `src/` and are not scanned.

## The 25 imports

### blocks import pipelines (25)

- `diffusers.modular_pipelines.cosmos.before_denoise` -> `diffusers.pipelines.cosmos.pipeline_cosmos3_omni`
- `diffusers.modular_pipelines.cosmos.denoise` -> `diffusers.pipelines.cosmos.mixed_precision`
- `diffusers.modular_pipelines.cosmos.encoders` -> `diffusers.pipelines.cosmos.pipeline_cosmos3_omni`
- `diffusers.modular_pipelines.cosmos.modular_pipeline` -> `diffusers.pipelines.cosmos.pipeline_cosmos3_omni`
- `diffusers.modular_pipelines.flux.before_denoise` -> `diffusers.pipelines`
- `diffusers.modular_pipelines.flux.encoders` -> `diffusers.pipelines.flux.pipeline_flux_kontext`
- `diffusers.modular_pipelines.flux.inputs` -> `diffusers.pipelines`
- `diffusers.modular_pipelines.flux2.decoders` -> `diffusers.pipelines.flux2.image_processor`
- `diffusers.modular_pipelines.flux2.inputs` -> `diffusers.pipelines.flux2.image_processor`
- `diffusers.modular_pipelines.hunyuan_video1_5.before_denoise` -> `diffusers.pipelines.hunyuan_video1_5.image_processor`
- `diffusers.modular_pipelines.hunyuan_video1_5.decoders` -> `diffusers.pipelines.hunyuan_video1_5.image_processor`
- `diffusers.modular_pipelines.hunyuan_video1_5.encoders` -> `diffusers.pipelines.hunyuan_video1_5.image_processor`
- `diffusers.modular_pipelines.ideogram4.encoders` -> `diffusers.pipelines.ideogram4.prompt_enhancer`
- `diffusers.modular_pipelines.ltx2.before_denoise` -> `diffusers.pipelines.ltx2.pipeline_ltx2_ic_lora`
- `diffusers.modular_pipelines.ltx2.before_denoise` -> `diffusers.pipelines.ltx2.utils`
- `diffusers.modular_pipelines.ltx2.denoise` -> `diffusers.pipelines.ltx2.utils`
- `diffusers.modular_pipelines.ltx2.encoders` -> `diffusers.pipelines.ltx2.duration_head`
- `diffusers.modular_pipelines.ltx2.encoders` -> `diffusers.pipelines.ltx2.pipeline_ltx2_condition`
- `diffusers.modular_pipelines.ltx2.encoders` -> `diffusers.pipelines.ltx2.pipeline_ltx2_ic_lora`
- `diffusers.modular_pipelines.ltx2.encoders` -> `diffusers.pipelines.ltx2.prompt_enhancement`
- `diffusers.modular_pipelines.ltx2.encoders` -> `diffusers.pipelines.ltx2.utils`
- `diffusers.modular_pipelines.qwenimage.encoders` -> `diffusers.pipelines.qwenimage.pipeline_qwenimage_edit`
- `diffusers.modular_pipelines.stable_diffusion_xl.modular_pipeline` -> `diffusers.pipelines.pipeline_utils`
- `diffusers.modular_pipelines.stable_diffusion_xl.modular_pipeline` -> `diffusers.pipelines.stable_diffusion_xl.pipeline_output`
- `diffusers.modular_pipelines.wan.modular_pipeline` -> `diffusers.pipelines.pipeline_utils`
