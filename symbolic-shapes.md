# Symbolic shapes in functional graphs

59 saved artifacts inspected; 6 contain symbolic dimensions or scalars, affecting 379 nodes.

Generated from the hash-bound `models/**/models/model.json` files. This includes forward, encoder, vision, connector, prefill and decode artifacts present under `models/`. Symbols are local to each artifact: the same name in two graphs does not connect their dimensions. Export hints are examples, not fixed sizes. A static input contract can still contain data-dependent internal dimensions.

A node is included when an input/output tensor dimension or scalar contains a symbol. This catches tensor operations such as `matmul` as well as explicit SymInt arguments and symbolic guard predicates. Fixed SymInt-typed values alone do not qualify a node. Included nodes retain every serialized argument by name, including fixed settings and complete mixed lists such as `size=[1,4,(s15+1),16]`. Symbolic references are resolved to expressions; constants remain literal. Shape-reading nodes supply scalar sizes at runtime; the input tensors carry the actual dimensions. Symbolic strides alone are outside this report.

The operator catalog in [ops-func.md](ops-func.md) describes the core forward population; this report describes the saved functional artifacts. It does not measure FLOPs or count inference steps.

| Artifact | Graph nodes | Affected nodes | Symbols |
| --- | ---: | ---: | --- |
| [`albert-base/text-encoder/tiny/forward/fp32/dynamo/static`](models/albert-base/text-encoder/tiny/forward/fp32/dynamo/static/models/model.json) | 108 | 0 | — |
| [`ast-audioset/audio-classification/tiny/forward/fp32/dynamo/static`](models/ast-audioset/audio-classification/tiny/forward/fp32/dynamo/static/models/model.json) | 56 | 0 | — |
| [`bart-base/text-encoder-decoder/tiny/forward/fp32/dynamo/static`](models/bart-base/text-encoder-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 388 | 0 | — |
| [`bert-tiny/text-encoder/tiny/forward/fp32/dynamo/static`](models/bert-tiny/text-encoder/tiny/forward/fp32/dynamo/static/models/model.json) | 95 | 0 | — |
| [`clap-htsat/audio-text-embeddings/tiny/forward/fp32/dynamo/static`](models/clap-htsat/audio-text-embeddings/tiny/forward/fp32/dynamo/static/models/model.json) | 347 | 0 | — |
| [`convnextv2-tiny/image-classification/tiny/forward/fp32/dynamo/static`](models/convnextv2-tiny/image-classification/tiny/forward/fp32/dynamo/static/models/model.json) | 83 | 0 | — |
| [`depth-anything-small/depth-estimation/tiny/forward/fp32/dynamo/static`](models/depth-anything-small/depth-estimation/tiny/forward/fp32/dynamo/static/models/model.json) | 218 | 0 | — |
| [`dinov2-small/image-embeddings/tiny/forward/fp32/dynamo/static`](models/dinov2-small/image-embeddings/tiny/forward/fp32/dynamo/static/models/model.json) | 77 | 0 | — |
| [`distilbert-base/text-encoder/tiny/forward/fp32/dynamo/static`](models/distilbert-base/text-encoder/tiny/forward/fp32/dynamo/static/models/model.json) | 88 | 0 | — |
| [`esm2-8m/protein-encoder/tiny/forward/fp32/dynamo/static`](models/esm2-8m/protein-encoder/tiny/forward/fp32/dynamo/static/models/model.json) | 182 | 0 | — |
| [`gpt2/text-decoder/tiny/forward/fp32/dynamo/static`](models/gpt2/text-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 128 | 0 | — |
| [`layoutlmv3-base/document-layout/tiny/forward/fp32/dynamo/static`](models/layoutlmv3-base/document-layout/tiny/forward/fp32/dynamo/static/models/model.json) | 233 | 0 | — |
| [`mamba-130m/state-space-decoder/tiny/forward/fp32/dynamo/static`](models/mamba-130m/state-space-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 226 | 0 | — |
| [`marian-fr-en/text-encoder-decoder/tiny/forward/fp32/dynamo/static`](models/marian-fr-en/text-encoder-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 326 | 0 | — |
| [`minilm-l6-v2/sentence-embeddings/tiny/forward/fp32/dynamo/static`](models/minilm-l6-v2/sentence-embeddings/tiny/forward/fp32/dynamo/static/models/model.json) | 104 | 0 | — |
| [`mobilevit-xxs/image-classification/tiny/forward/fp32/dynamo/static`](models/mobilevit-xxs/image-classification/tiny/forward/fp32/dynamo/static/models/model.json) | 394 | 0 | — |
| [`modernbert-embed/sentence-embeddings/tiny/forward/fp32/dynamo/static`](models/modernbert-embed/sentence-embeddings/tiny/forward/fp32/dynamo/static/models/model.json) | 201 | 0 | — |
| [`mpnet-base/sentence-embeddings/tiny/forward/fp32/dynamo/static`](models/mpnet-base/sentence-embeddings/tiny/forward/fp32/dynamo/static/models/model.json) | 143 | 0 | — |
| [`nomic-embed/sentence-embeddings/tiny/forward/fp32/dynamo/static`](models/nomic-embed/sentence-embeddings/tiny/forward/fp32/dynamo/static/models/model.json) | 152 | 0 | — |
| [`owlv2-base/text-conditioned-detection/tiny/forward/fp32/dynamo/static`](models/owlv2-base/text-conditioned-detection/tiny/forward/fp32/dynamo/static/models/model.json) | 154 | 0 | — |
| [`pythia-160m/text-decoder/tiny/forward/fp32/dynamo/static`](models/pythia-160m/text-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 140 | 0 | — |
| [`qwen2-05b/text-decoder/tiny/forward/fp32/dynamo/static`](models/qwen2-05b/text-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 188 | 0 | — |
| [`resnet-18/image-classification/tiny/forward/fp32/dynamo/static`](models/resnet-18/image-classification/tiny/forward/fp32/dynamo/static/models/model.json) | 41 | 0 | — |
| [`roberta-base/text-encoder/tiny/forward/fp32/dynamo/static`](models/roberta-base/text-encoder/tiny/forward/fp32/dynamo/static/models/model.json) | 108 | 0 | — |
| [`sam-vit-base/prompted-segmentation/tiny/forward/fp32/dynamo/static`](models/sam-vit-base/prompted-segmentation/tiny/forward/fp32/dynamo/static/models/model.json) | 449 | 0 | — |
| [`segformer-b0/semantic-segmentation/tiny/forward/fp32/dynamo/static`](models/segformer-b0/semantic-segmentation/tiny/forward/fp32/dynamo/static/models/model.json) | 218 | 0 | — |
| [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) | 249 | 100 | `s15` |
| [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/static-h4`](models/smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/static-h4/models/model.json) | 198 | 0 | — |
| [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/static-h8`](models/smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/static-h8/models/model.json) | 198 | 0 | — |
| [`smollm2-135m/text-decoder/tiny/forward/fp32/dynamo/static`](models/smollm2-135m/text-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 188 | 0 | — |
| [`smollm2-135m/text-decoder/tiny/prefill/fp32/dynamo/static`](models/smollm2-135m/text-decoder/tiny/prefill/fp32/dynamo/static/models/model.json) | 196 | 0 | — |
| [`smolvlm-256m/image-text-generation/tiny/connector/fp32/dynamo/static`](models/smolvlm-256m/image-text-generation/tiny/connector/fp32/dynamo/static/models/model.json) | 9 | 0 | — |
| [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) | 137 | 44 | `s15` |
| [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/static-h11`](models/smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/static-h11/models/model.json) | 124 | 0 | — |
| [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/static-h16`](models/smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/static-h16/models/model.json) | 124 | 0 | — |
| [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) | 278 | 123 | `true`, `u0`, `u1`, `u8` |
| [`smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static`](#artifact-37) | 148 | 14 | `true`, `u2` |
| [`smolvlm-256m/image-text-generation/tiny/vision/fp32/dynamo/static`](models/smolvlm-256m/image-text-generation/tiny/vision/fp32/dynamo/static/models/model.json) | 89 | 0 | — |
| [`swin-tiny/image-classification/tiny/forward/fp32/dynamo/static`](models/swin-tiny/image-classification/tiny/forward/fp32/dynamo/static/models/model.json) | 237 | 0 | — |
| [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) | 179 | 61 | `s0` |
| [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/static-h4`](models/t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/static-h4/models/model.json) | 166 | 0 | — |
| [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/static-h8`](models/t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/static-h8/models/model.json) | 166 | 0 | — |
| [`t5-small/text-encoder-decoder/tiny/encoder/fp32/dynamo/static`](models/t5-small/text-encoder-decoder/tiny/encoder/fp32/dynamo/static/models/model.json) | 108 | 0 | — |
| [`t5-small/text-encoder-decoder/tiny/forward/fp32/dynamo/static`](models/t5-small/text-encoder-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 272 | 0 | — |
| [`t5-small/text-encoder-decoder/tiny/prefill/fp32/dynamo/static`](models/t5-small/text-encoder-decoder/tiny/prefill/fp32/dynamo/static/models/model.json) | 172 | 0 | — |
| [`time-series-small/time-series/tiny/forward/fp32/dynamo/static`](models/time-series-small/time-series/tiny/forward/fp32/dynamo/static/models/model.json) | 259 | 0 | — |
| [`tinyclip/image-text-embeddings/tiny/forward/fp32/dynamo/static`](models/tinyclip/image-text-embeddings/tiny/forward/fp32/dynamo/static/models/model.json) | 124 | 0 | — |
| [`tinyclip/image-text-embeddings/tiny/image-encoder/fp32/dynamo/static`](models/tinyclip/image-text-embeddings/tiny/image-encoder/fp32/dynamo/static/models/model.json) | 41 | 0 | — |
| [`tinyclip/image-text-embeddings/tiny/text-encoder/fp32/dynamo/static`](models/tinyclip/image-text-embeddings/tiny/text-encoder/fp32/dynamo/static/models/model.json) | 68 | 0 | — |
| [`videomae-small/video-classification/tiny/forward/fp32/dynamo/static`](models/videomae-small/video-classification/tiny/forward/fp32/dynamo/static/models/model.json) | 40 | 0 | — |
| [`vit-base/image-classification/tiny/forward/fp32/dynamo/static`](models/vit-base/image-classification/tiny/forward/fp32/dynamo/static/models/model.json) | 79 | 0 | — |
| [`wav2vec2-base/audio-ctc/tiny/forward/fp32/dynamo/static`](models/wav2vec2-base/audio-ctc/tiny/forward/fp32/dynamo/static/models/model.json) | 63 | 0 | — |
| [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) | 106 | 37 | `s0` |
| [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/static-h4`](models/whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/static-h4/models/model.json) | 93 | 0 | — |
| [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/static-h8`](models/whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/static-h8/models/model.json) | 93 | 0 | — |
| [`whisper-tiny/audio-encoder-decoder/tiny/encoder/fp32/dynamo/static`](models/whisper-tiny/audio-encoder-decoder/tiny/encoder/fp32/dynamo/static/models/model.json) | 43 | 0 | — |
| [`whisper-tiny/audio-encoder-decoder/tiny/forward/fp32/dynamo/static`](models/whisper-tiny/audio-encoder-decoder/tiny/forward/fp32/dynamo/static/models/model.json) | 148 | 0 | — |
| [`whisper-tiny/audio-encoder-decoder/tiny/prefill/fp32/dynamo/static`](models/whisper-tiny/audio-encoder-decoder/tiny/prefill/fp32/dynamo/static/models/model.json) | 105 | 0 | — |
| [`yolos-tiny/object-detection/tiny/forward/fp32/dynamo/static`](models/yolos-tiny/object-detection/tiny/forward/fp32/dynamo/static/models/model.json) | 59 | 0 | — |

## Operators using symbolic shapes or scalars

| Operator | Affected nodes | Model artifacts (node counts) |
| --- | ---: | --- |
| `_operator.add` | 12 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (9), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `_operator.eq` | 21 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (10), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (2), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (4), [`smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static`](#artifact-37) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (2) |
| `_operator.ge` | 8 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (5), [`smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static`](#artifact-37) (3) |
| `_operator.le` | 14 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (2), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (2), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (4), [`smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static`](#artifact-37) (2), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (2) |
| `_operator.mul` | 9 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (8), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.__and__.Tensor` | 9 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (2), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (2), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (2) |
| `aten._assert_scalar.default` | 20 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (4), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (11), [`smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static`](#artifact-37) (5) |
| `aten._assert_tensor_metadata.default` | 23 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (5), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (4), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (6), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (5), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (3) |
| `aten._to_copy.default` | 6 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (1), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (3), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten._unsafe_view.default` | 6 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (4), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2) |
| `aten.add.Tensor` | 25 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (5), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (4), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (5), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (7), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (4) |
| `aten.arange.default` | 6 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (1), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.bucketize.Tensor` | 2 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2) |
| `aten.cat.default` | 21 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (8), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (4), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (4), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (4) |
| `aten.clamp.default` | 2 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2) |
| `aten.clone.default` | 13 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (6), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (4), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.conv2d.padding` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.div.Tensor` | 2 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2) |
| `aten.embedding.default` | 2 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.eq.Scalar` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.expand.default` | 11 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (5), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (3), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.full.default` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.full_like.default` | 1 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.gelu.default` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.gt.Scalar` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.index.Tensor` | 7 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (1), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (3), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.item.default` | 3 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2), [`smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static`](#artifact-37) (1) |
| `aten.layer_norm.default` | 3 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (3) |
| `aten.le.Tensor` | 4 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (1), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.linear.default` | 7 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (7) |
| `aten.log.default` | 1 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.lt.Scalar` | 1 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.masked_scatter.default` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.matmul.default` | 12 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (4), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (2), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (2) |
| `aten.min.other` | 2 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2) |
| `aten.mul.Tensor` | 12 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (2), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (6), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (2), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.neg.default` | 1 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.permute.default` | 3 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.reciprocal.default` | 2 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2) |
| `aten.select.int` | 2 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2) |
| `aten.softmax.int` | 6 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (2), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.split_with_sizes.default` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |
| `aten.sub.Tensor` | 1 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.sum.dim_IntList` | 3 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (3) |
| `aten.sym_size.int` | 19 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (6), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (4), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (4), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (4) |
| `aten.transpose.int` | 11 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (2), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (6), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.unfold.default` | 2 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2) |
| `aten.unsqueeze.default` | 27 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (7), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (5), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (7), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (5), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (3) |
| `aten.view.default` | 13 | [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (2), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (11) |
| `aten.where.ScalarOther` | 5 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (1), [`smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic`](#artifact-33) (1), [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1), [`whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-53) (1) |
| `aten.where.self` | 2 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1), [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `aten.zeros_like.default` | 1 | [`t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-40) (1) |
| `torch.sym_ite` | 4 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (2), [`smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static`](#artifact-37) (2) |
| `torch.sym_min` | 4 | [`smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic`](#artifact-27) (4) |
| `torch.sym_not` | 1 | [`smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static`](#artifact-36) (1) |

<a id="artifact-27"></a>

## smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic

[Saved graph](models/smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic/models/model.json) · [Contract](models/smollm2-135m/text-decoder/tiny/decode/fp32/dynamo/dynamic/contract.json)

Graph SHA256: `e6f97ec4699c1a3bd6345b4800d8259369f988ff121e9bd8c4bffe4fc3742bd6`.

| Symbol or expression | Minimum | Maximum |
| --- | ---: | ---: |
| `s15` | `1` | `8` |
| `s15 + 1` | `2` | `9` |

| Operator | Affected nodes | Symbols | Example node |
| --- | ---: | --- | --- |
| `_operator.add` | 9 | `s15` | `add_209` |
| `_operator.eq` | 10 | `s15` | `eq_119` |
| `_operator.le` | 2 | `s15` | `le_4` |
| `_operator.mul` | 8 | `s15` | `mul_292` |
| `aten.__and__.Tensor` | 2 | `s15` | `and_1` |
| `aten._assert_scalar.default` | 4 | `s15` | `nodes[15]` |
| `aten._assert_tensor_metadata.default` | 5 | `s15` | `nodes[63]` |
| `aten._to_copy.default` | 1 | `s15` | `_to_copy` |
| `aten._unsafe_view.default` | 4 | `s15` | `_unsafe_view` |
| `aten.add.Tensor` | 5 | `s15` | `add_26` |
| `aten.arange.default` | 1 | `s15` | `arange_4` |
| `aten.cat.default` | 8 | `s15` | `cat` |
| `aten.clone.default` | 6 | `s15` | `clone_4` |
| `aten.expand.default` | 5 | `s15` | `expand` |
| `aten.index.Tensor` | 1 | `s15` | `index` |
| `aten.le.Tensor` | 1 | `s15` | `le_3` |
| `aten.matmul.default` | 4 | `s15` | `matmul` |
| `aten.mul.Tensor` | 2 | `s15` | `mul_152` |
| `aten.softmax.int` | 2 | `s15` | `softmax` |
| `aten.sym_size.int` | 6 | `s15` | `sym_size_int_14` |
| `aten.transpose.int` | 2 | `s15` | `transpose_3` |
| `aten.unsqueeze.default` | 7 | `s15` | `unsqueeze_10` |
| `aten.where.ScalarOther` | 1 | `s15` | `where` |
| `torch.sym_min` | 4 | `s15` | `sym_min_4` |

<details>
<summary>Every affected node: tensor shapes and named argument configurations</summary>

| Node | Operator | Inputs and argument configurations | Outputs | Symbols |
| --- | --- | --- | --- | --- |
| `sym_size_int_14` | `aten.sym_size.int` | `self=attention_mask:[1,(s15+1)], dim=1` | `sym_size_int_14=(s15+1)` | `s15` |
| `sym_size_int_15` | `aten.sym_size.int` | `self=past_0_key:[1,2,s15,16], dim=2` | `sym_size_int_15=s15` | `s15` |
| `sym_size_int_16` | `aten.sym_size.int` | `self=past_0_value:[1,2,s15,16], dim=2` | `sym_size_int_16=s15` | `s15` |
| `sym_size_int_17` | `aten.sym_size.int` | `self=past_1_key:[1,2,s15,16], dim=2` | `sym_size_int_17=s15` | `s15` |
| `sym_size_int_18` | `aten.sym_size.int` | `self=past_1_value:[1,2,s15,16], dim=2` | `sym_size_int_18=s15` | `s15` |
| `sym_size_int` | `aten.sym_size.int` | `self=attention_mask:[1,(s15+1)], dim=1` | `sym_size_int=(s15+1)` | `s15` |
| `add_209` | `_operator.add` | `a=1, b=s15` | `add_209=(s15+1)` | `s15` |
| `le_4` | `_operator.le` | `a=(s15+1), b=(s15+1)` | `le_4=True` | `s15` |
| `mul_292` | `_operator.mul` | `a=16, b=s15` | `mul_292=(16*s15)` | `s15` |
| `add_210` | `_operator.add` | `a=16, b=(16*s15)` | `add_210=((16*s15)+16)` | `s15` |
| `mul_293` | `_operator.mul` | `a=32, b=s15` | `mul_293=(32*s15)` | `s15` |
| `add_211` | `_operator.add` | `a=32, b=(32*s15)` | `add_211=((32*s15)+32)` | `s15` |
| `sym_min_4` | `torch.sym_min` | `a=((16*s15)+16), b=((32*s15)+32)` | `sym_min_4=Min(((16*s15)+16),((32*s15)+32))` | `s15` |
| `eq_119` | `_operator.eq` | `a=Min(((16*s15)+16),((32*s15)+32)), b=((16*s15)+16)` | `eq_119=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16))` | `s15` |
| `nodes[15]` | `aten._assert_scalar.default` | `self=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16)), assert_msg="Runtime assertion failed for expression Eq(Min(16*s59 + 16, 32*s59 + 32), 16*s59 + 16) on node 'eq_119'"` | `—` | `s15` |
| `mul_294` | `_operator.mul` | `a=16, b=s15` | `mul_294=(16*s15)` | `s15` |
| `add_212` | `_operator.add` | `a=16, b=(16*s15)` | `add_212=((16*s15)+16)` | `s15` |
| `mul_295` | `_operator.mul` | `a=32, b=s15` | `mul_295=(32*s15)` | `s15` |
| `add_213` | `_operator.add` | `a=32, b=(32*s15)` | `add_213=((32*s15)+32)` | `s15` |
| `sym_min_5` | `torch.sym_min` | `a=((16*s15)+16), b=((32*s15)+32)` | `sym_min_5=Min(((16*s15)+16),((32*s15)+32))` | `s15` |
| `eq_120` | `_operator.eq` | `a=Min(((16*s15)+16),((32*s15)+32)), b=((16*s15)+16)` | `eq_120=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16))` | `s15` |
| `nodes[22]` | `aten._assert_scalar.default` | `self=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16)), assert_msg="Runtime assertion failed for expression Eq(Min(16*s15 + 16, 32*s15 + 32), 16*s15 + 16) on node 'eq_120'"` | `—` | `s15` |
| `eq_121` | `_operator.eq` | `a=s15, b=s15` | `eq_121=True` | `s15` |
| `mul_296` | `_operator.mul` | `a=16, b=s15` | `mul_296=(16*s15)` | `s15` |
| `add_214` | `_operator.add` | `a=16, b=(16*s15)` | `add_214=((16*s15)+16)` | `s15` |
| `mul_297` | `_operator.mul` | `a=32, b=s15` | `mul_297=(32*s15)` | `s15` |
| `add_215` | `_operator.add` | `a=32, b=(32*s15)` | `add_215=((32*s15)+32)` | `s15` |
| `sym_min_6` | `torch.sym_min` | `a=((16*s15)+16), b=((32*s15)+32)` | `sym_min_6=Min(((16*s15)+16),((32*s15)+32))` | `s15` |
| `eq_122` | `_operator.eq` | `a=Min(((16*s15)+16),((32*s15)+32)), b=((16*s15)+16)` | `eq_122=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16))` | `s15` |
| `nodes[31]` | `aten._assert_scalar.default` | `self=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16)), assert_msg="Runtime assertion failed for expression Eq(Min(16*s54 + 16, 32*s54 + 32), 16*s54 + 16) on node 'eq_122'"` | `—` | `s15` |
| `mul_298` | `_operator.mul` | `a=16, b=s15` | `mul_298=(16*s15)` | `s15` |
| `add_216` | `_operator.add` | `a=16, b=(16*s15)` | `add_216=((16*s15)+16)` | `s15` |
| `mul_299` | `_operator.mul` | `a=32, b=s15` | `mul_299=(32*s15)` | `s15` |
| `add_217` | `_operator.add` | `a=32, b=(32*s15)` | `add_217=((32*s15)+32)` | `s15` |
| `sym_min_7` | `torch.sym_min` | `a=((16*s15)+16), b=((32*s15)+32)` | `sym_min_7=Min(((16*s15)+16),((32*s15)+32))` | `s15` |
| `eq_123` | `_operator.eq` | `a=Min(((16*s15)+16),((32*s15)+32)), b=((16*s15)+16)` | `eq_123=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16))` | `s15` |
| `nodes[38]` | `aten._assert_scalar.default` | `self=Equality(Min(((16*s15)+16),((32*s15)+32)),((16*s15)+16)), assert_msg="Runtime assertion failed for expression Eq(Min(16*s45 + 16, 32*s45 + 32), 16*s45 + 16) on node 'eq_123'"` | `—` | `s15` |
| `eq_124` | `_operator.eq` | `a=s15, b=s15` | `eq_124=True` | `s15` |
| `eq_125` | `_operator.eq` | `a=s15, b=s15` | `eq_125=True` | `s15` |
| `le_2` | `_operator.le` | `a=(s15+1), b=(s15+1)` | `le_2=True` | `s15` |
| `eq_6` | `_operator.eq` | `a=s15, b=s15` | `eq_6=True` | `s15` |
| `eq_9` | `_operator.eq` | `a=s15, b=s15` | `eq_9=True` | `s15` |
| `eq_10` | `_operator.eq` | `a=s15, b=s15` | `eq_10=True` | `s15` |
| `cat` | `aten.cat.default` | `tensors=[clone:[0],past_0_key:[1,2,s15,16]], dim=-2` | `cat:[1,2,s15,16]` | `s15` |
| `cat_1` | `aten.cat.default` | `tensors=[clone_1:[0],past_0_value:[1,2,s15,16]], dim=-2` | `cat_1:[1,2,s15,16]` | `s15` |
| `cat_2` | `aten.cat.default` | `tensors=[clone_2:[0],past_1_key:[1,2,s15,16]], dim=-2` | `cat_2:[1,2,s15,16]` | `s15` |
| `cat_3` | `aten.cat.default` | `tensors=[clone_3:[0],past_1_value:[1,2,s15,16]], dim=-2` | `cat_3:[1,2,s15,16]` | `s15` |
| `add_26` | `aten.add.Tensor` | `self=arange:[1], other=s15` | `add_26:[1]` | `s15` |
| `nodes[63]` | `aten._assert_tensor_metadata.default` | `a=attention_mask:[1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":5}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `_to_copy` | `aten._to_copy.default` | `self=attention_mask:[1,(s15+1)], dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}` | `_to_copy:[1,(s15+1)]` | `s15` |
| `add_30` | `aten.add.Tensor` | `self=arange_3:[1], other=s15` | `add_30:[1]` | `s15` |
| `arange_4` | `aten.arange.default` | `end=(s15+1), device={"as_device":{"index":null,"type":"cpu"}}, pin_memory=False` | `arange_4:[(s15+1)]` | `s15` |
| `add_33` | `aten.add.Tensor` | `self=arange_4:[(s15+1)], other=0` | `add_33:[(s15+1)]` | `s15` |
| `unsqueeze_10` | `aten.unsqueeze.default` | `self=add_33:[(s15+1)], dim=0` | `unsqueeze_10:[1,(s15+1)]` | `s15` |
| `unsqueeze_11` | `aten.unsqueeze.default` | `self=unsqueeze_10:[1,(s15+1)], dim=1` | `unsqueeze_11:[1,1,(s15+1)]` | `s15` |
| `unsqueeze_12` | `aten.unsqueeze.default` | `self=unsqueeze_11:[1,1,(s15+1)], dim=2` | `unsqueeze_12:[1,1,1,(s15+1)]` | `s15` |
| `le_3` | `aten.le.Tensor` | `self=unsqueeze_12:[1,1,1,(s15+1)], other=unsqueeze_9:[1,1,1,1]` | `le_3:[1,1,1,(s15+1)]` | `s15` |
| `nodes[81]` | `aten._assert_tensor_metadata.default` | `a=le_3:[1,1,1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `and_1` | `aten.__and__.Tensor` | `self=new_ones:[], other=le_3:[1,1,1,(s15+1)]` | `and_1:[1,1,1,(s15+1)]` | `s15` |
| `index` | `aten.index.Tensor` | `self=_to_copy:[1,(s15+1)], indices=[unsqueeze_3:[1,1,1,1],unsqueeze_12:[1,1,1,(s15+1)]]` | `index:[1,1,1,(s15+1)]` | `s15` |
| `nodes[84]` | `aten._assert_tensor_metadata.default` | `a=index:[1,1,1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `and_2` | `aten.__and__.Tensor` | `self=and_1:[1,1,1,(s15+1)], other=index:[1,1,1,(s15+1)]` | `and_2:[1,1,1,(s15+1)]` | `s15` |
| `expand` | `aten.expand.default` | `self=and_2:[1,1,1,(s15+1)], size=[1,-1,1,(s15+1)]` | `expand:[1,1,1,(s15+1)]` | `s15` |
| `where` | `aten.where.ScalarOther` | `condition=expand:[1,1,1,(s15+1)], self=zeros:[], other=-3.4028234663852886e+38` | `where:[1,1,1,(s15+1)]` | `s15` |
| `cat_7` | `aten.cat.default` | `tensors=[cat:[1,2,s15,16],add_56:[1,2,1,16]], dim=-2` | `cat_7:[1,2,(s15+1),16]` | `s15` |
| `cat_8` | `aten.cat.default` | `tensors=[cat_1:[1,2,s15,16],transpose_2:[1,2,1,16]], dim=-2` | `cat_8:[1,2,(s15+1),16]` | `s15` |
| `unsqueeze_16` | `aten.unsqueeze.default` | `self=cat_7:[1,2,(s15+1),16], dim=2` | `unsqueeze_16:[1,2,1,(s15+1),16]` | `s15` |
| `expand_1` | `aten.expand.default` | `self=unsqueeze_16:[1,2,1,(s15+1),16], size=[1,2,2,(s15+1),16]` | `expand_1:[1,2,2,(s15+1),16]` | `s15` |
| `clone_4` | `aten.clone.default` | `self=expand_1:[1,2,2,(s15+1),16], memory_format={"as_memory_format":1}` | `clone_4:[1,2,2,(s15+1),16]` | `s15` |
| `_unsafe_view` | `aten._unsafe_view.default` | `self=clone_4:[1,2,2,(s15+1),16], size=[1,4,(s15+1),16]` | `_unsafe_view:[1,4,(s15+1),16]` | `s15` |
| `unsqueeze_17` | `aten.unsqueeze.default` | `self=cat_8:[1,2,(s15+1),16], dim=2` | `unsqueeze_17:[1,2,1,(s15+1),16]` | `s15` |
| `expand_2` | `aten.expand.default` | `self=unsqueeze_17:[1,2,1,(s15+1),16], size=[1,2,2,(s15+1),16]` | `expand_2:[1,2,2,(s15+1),16]` | `s15` |
| `clone_5` | `aten.clone.default` | `self=expand_2:[1,2,2,(s15+1),16], memory_format={"as_memory_format":1}` | `clone_5:[1,2,2,(s15+1),16]` | `s15` |
| `_unsafe_view_1` | `aten._unsafe_view.default` | `self=clone_5:[1,2,2,(s15+1),16], size=[1,4,(s15+1),16]` | `_unsafe_view_1:[1,4,(s15+1),16]` | `s15` |
| `transpose_3` | `aten.transpose.int` | `self=_unsafe_view:[1,4,(s15+1),16], dim0=2, dim1=3` | `transpose_3:[1,4,16,(s15+1)]` | `s15` |
| `matmul` | `aten.matmul.default` | `self=add_55:[1,4,1,16], other=transpose_3:[1,4,16,(s15+1)]` | `matmul:[1,4,1,(s15+1)]` | `s15` |
| `mul_152` | `aten.mul.Tensor` | `self=matmul:[1,4,1,(s15+1)], other=0.25` | `mul_152:[1,4,1,(s15+1)]` | `s15` |
| `add_115` | `aten.add.Tensor` | `self=mul_152:[1,4,1,(s15+1)], other=where:[1,1,1,(s15+1)]` | `add_115:[1,4,1,(s15+1)]` | `s15` |
| `softmax` | `aten.softmax.int` | `self=add_115:[1,4,1,(s15+1)], dim=-1, dtype={"as_scalar_type":7}` | `softmax:[1,4,1,(s15+1)]` | `s15` |
| `nodes[149]` | `aten._assert_tensor_metadata.default` | `a=softmax:[1,4,1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":7}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `clone_6` | `aten.clone.default` | `self=softmax:[1,4,1,(s15+1)]` | `clone_6:[1,4,1,(s15+1)]` | `s15` |
| `matmul_1` | `aten.matmul.default` | `self=clone_6:[1,4,1,(s15+1)], other=_unsafe_view_1:[1,4,(s15+1),16]` | `matmul_1:[1,4,1,16]` | `s15` |
| `cat_11` | `aten.cat.default` | `tensors=[cat_2:[1,2,s15,16],add_133:[1,2,1,16]], dim=-2` | `cat_11:[1,2,(s15+1),16]` | `s15` |
| `cat_12` | `aten.cat.default` | `tensors=[cat_3:[1,2,s15,16],transpose_7:[1,2,1,16]], dim=-2` | `cat_12:[1,2,(s15+1),16]` | `s15` |
| `unsqueeze_20` | `aten.unsqueeze.default` | `self=cat_11:[1,2,(s15+1),16], dim=2` | `unsqueeze_20:[1,2,1,(s15+1),16]` | `s15` |
| `expand_3` | `aten.expand.default` | `self=unsqueeze_20:[1,2,1,(s15+1),16], size=[1,2,2,(s15+1),16]` | `expand_3:[1,2,2,(s15+1),16]` | `s15` |
| `clone_7` | `aten.clone.default` | `self=expand_3:[1,2,2,(s15+1),16], memory_format={"as_memory_format":1}` | `clone_7:[1,2,2,(s15+1),16]` | `s15` |
| `_unsafe_view_2` | `aten._unsafe_view.default` | `self=clone_7:[1,2,2,(s15+1),16], size=[1,4,(s15+1),16]` | `_unsafe_view_2:[1,4,(s15+1),16]` | `s15` |
| `unsqueeze_21` | `aten.unsqueeze.default` | `self=cat_12:[1,2,(s15+1),16], dim=2` | `unsqueeze_21:[1,2,1,(s15+1),16]` | `s15` |
| `expand_4` | `aten.expand.default` | `self=unsqueeze_21:[1,2,1,(s15+1),16], size=[1,2,2,(s15+1),16]` | `expand_4:[1,2,2,(s15+1),16]` | `s15` |
| `clone_8` | `aten.clone.default` | `self=expand_4:[1,2,2,(s15+1),16], memory_format={"as_memory_format":1}` | `clone_8:[1,2,2,(s15+1),16]` | `s15` |
| `_unsafe_view_3` | `aten._unsafe_view.default` | `self=clone_8:[1,2,2,(s15+1),16], size=[1,4,(s15+1),16]` | `_unsafe_view_3:[1,4,(s15+1),16]` | `s15` |
| `transpose_8` | `aten.transpose.int` | `self=_unsafe_view_2:[1,4,(s15+1),16], dim0=2, dim1=3` | `transpose_8:[1,4,16,(s15+1)]` | `s15` |
| `matmul_2` | `aten.matmul.default` | `self=add_132:[1,4,1,16], other=transpose_8:[1,4,16,(s15+1)]` | `matmul_2:[1,4,1,(s15+1)]` | `s15` |
| `mul_270` | `aten.mul.Tensor` | `self=matmul_2:[1,4,1,(s15+1)], other=0.25` | `mul_270:[1,4,1,(s15+1)]` | `s15` |
| `add_192` | `aten.add.Tensor` | `self=mul_270:[1,4,1,(s15+1)], other=where:[1,1,1,(s15+1)]` | `add_192:[1,4,1,(s15+1)]` | `s15` |
| `softmax_1` | `aten.softmax.int` | `self=add_192:[1,4,1,(s15+1)], dim=-1, dtype={"as_scalar_type":7}` | `softmax_1:[1,4,1,(s15+1)]` | `s15` |
| `nodes[218]` | `aten._assert_tensor_metadata.default` | `a=softmax_1:[1,4,1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":7}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `clone_9` | `aten.clone.default` | `self=softmax_1:[1,4,1,(s15+1)]` | `clone_9:[1,4,1,(s15+1)]` | `s15` |
| `matmul_3` | `aten.matmul.default` | `self=clone_9:[1,4,1,(s15+1)], other=_unsafe_view_3:[1,4,(s15+1),16]` | `matmul_3:[1,4,1,16]` | `s15` |

</details>

<a id="artifact-33"></a>

## smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic

[Saved graph](models/smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic/models/model.json) · [Contract](models/smolvlm-256m/image-text-generation/tiny/decode/fp32/dynamo/dynamic/contract.json)

Graph SHA256: `c1fa0ccdc71613115a3b2ccd6d6661cb9b133efe3123ce92219bba8005c30a13`.

| Symbol or expression | Minimum | Maximum |
| --- | ---: | ---: |
| `s15` | `1` | `16` |
| `s15 + 1` | `2` | `17` |

| Operator | Affected nodes | Symbols | Example node |
| --- | ---: | --- | --- |
| `_operator.add` | 1 | `s15` | `add_90` |
| `_operator.eq` | 2 | `s15` | `eq_55` |
| `_operator.le` | 2 | `s15` | `le_4` |
| `aten.__and__.Tensor` | 2 | `s15` | `and_1` |
| `aten._assert_tensor_metadata.default` | 4 | `s15` | `nodes[22]` |
| `aten._to_copy.default` | 1 | `s15` | `_to_copy` |
| `aten.add.Tensor` | 4 | `s15` | `add_8` |
| `aten.arange.default` | 1 | `s15` | `arange_4` |
| `aten.cat.default` | 4 | `s15` | `cat` |
| `aten.clone.default` | 1 | `s15` | `clone_2` |
| `aten.expand.default` | 3 | `s15` | `expand` |
| `aten.index.Tensor` | 1 | `s15` | `index` |
| `aten.le.Tensor` | 1 | `s15` | `le_3` |
| `aten.matmul.default` | 2 | `s15` | `matmul` |
| `aten.mul.Tensor` | 1 | `s15` | `mul_112` |
| `aten.softmax.int` | 1 | `s15` | `softmax` |
| `aten.sym_size.int` | 4 | `s15` | `sym_size_int_8` |
| `aten.transpose.int` | 1 | `s15` | `transpose_3` |
| `aten.unsqueeze.default` | 5 | `s15` | `unsqueeze_10` |
| `aten.view.default` | 2 | `s15` | `view_3` |
| `aten.where.ScalarOther` | 1 | `s15` | `where` |

<details>
<summary>Every affected node: tensor shapes and named argument configurations</summary>

| Node | Operator | Inputs and argument configurations | Outputs | Symbols |
| --- | --- | --- | --- | --- |
| `sym_size_int_8` | `aten.sym_size.int` | `self=attention_mask:[1,(s15+1)], dim=1` | `sym_size_int_8=(s15+1)` | `s15` |
| `sym_size_int_9` | `aten.sym_size.int` | `self=past_0_key:[1,1,s15,32], dim=2` | `sym_size_int_9=s15` | `s15` |
| `sym_size_int_10` | `aten.sym_size.int` | `self=past_0_value:[1,1,s15,32], dim=2` | `sym_size_int_10=s15` | `s15` |
| `sym_size_int` | `aten.sym_size.int` | `self=attention_mask:[1,(s15+1)], dim=1` | `sym_size_int=(s15+1)` | `s15` |
| `add_90` | `_operator.add` | `a=1, b=s15` | `add_90=(s15+1)` | `s15` |
| `le_4` | `_operator.le` | `a=(s15+1), b=(s15+1)` | `le_4=True` | `s15` |
| `eq_55` | `_operator.eq` | `a=s15, b=s15` | `eq_55=True` | `s15` |
| `le_2` | `_operator.le` | `a=(s15+1), b=(s15+1)` | `le_2=True` | `s15` |
| `eq_2` | `_operator.eq` | `a=s15, b=s15` | `eq_2=True` | `s15` |
| `cat` | `aten.cat.default` | `tensors=[clone:[0],past_0_key:[1,1,s15,32]], dim=-2` | `cat:[1,1,s15,32]` | `s15` |
| `cat_1` | `aten.cat.default` | `tensors=[clone_1:[0],past_0_value:[1,1,s15,32]], dim=-2` | `cat_1:[1,1,s15,32]` | `s15` |
| `add_8` | `aten.add.Tensor` | `self=arange:[1], other=s15` | `add_8:[1]` | `s15` |
| `nodes[22]` | `aten._assert_tensor_metadata.default` | `a=attention_mask:[1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":5}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `_to_copy` | `aten._to_copy.default` | `self=attention_mask:[1,(s15+1)], dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}` | `_to_copy:[1,(s15+1)]` | `s15` |
| `add_12` | `aten.add.Tensor` | `self=arange_3:[1], other=s15` | `add_12:[1]` | `s15` |
| `arange_4` | `aten.arange.default` | `end=(s15+1), device={"as_device":{"index":null,"type":"cpu"}}, pin_memory=False` | `arange_4:[(s15+1)]` | `s15` |
| `add_15` | `aten.add.Tensor` | `self=arange_4:[(s15+1)], other=0` | `add_15:[(s15+1)]` | `s15` |
| `unsqueeze_10` | `aten.unsqueeze.default` | `self=add_15:[(s15+1)], dim=0` | `unsqueeze_10:[1,(s15+1)]` | `s15` |
| `unsqueeze_11` | `aten.unsqueeze.default` | `self=unsqueeze_10:[1,(s15+1)], dim=1` | `unsqueeze_11:[1,1,(s15+1)]` | `s15` |
| `unsqueeze_12` | `aten.unsqueeze.default` | `self=unsqueeze_11:[1,1,(s15+1)], dim=2` | `unsqueeze_12:[1,1,1,(s15+1)]` | `s15` |
| `le_3` | `aten.le.Tensor` | `self=unsqueeze_12:[1,1,1,(s15+1)], other=unsqueeze_9:[1,1,1,1]` | `le_3:[1,1,1,(s15+1)]` | `s15` |
| `nodes[40]` | `aten._assert_tensor_metadata.default` | `a=le_3:[1,1,1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `and_1` | `aten.__and__.Tensor` | `self=new_ones:[], other=le_3:[1,1,1,(s15+1)]` | `and_1:[1,1,1,(s15+1)]` | `s15` |
| `index` | `aten.index.Tensor` | `self=_to_copy:[1,(s15+1)], indices=[unsqueeze_3:[1,1,1,1],unsqueeze_12:[1,1,1,(s15+1)]]` | `index:[1,1,1,(s15+1)]` | `s15` |
| `nodes[43]` | `aten._assert_tensor_metadata.default` | `a=index:[1,1,1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `and_2` | `aten.__and__.Tensor` | `self=and_1:[1,1,1,(s15+1)], other=index:[1,1,1,(s15+1)]` | `and_2:[1,1,1,(s15+1)]` | `s15` |
| `expand` | `aten.expand.default` | `self=and_2:[1,1,1,(s15+1)], size=[1,-1,1,(s15+1)]` | `expand:[1,1,1,(s15+1)]` | `s15` |
| `where` | `aten.where.ScalarOther` | `condition=expand:[1,1,1,(s15+1)], self=zeros:[], other=-3.4028234663852886e+38` | `where:[1,1,1,(s15+1)]` | `s15` |
| `cat_5` | `aten.cat.default` | `tensors=[cat:[1,1,s15,32],add_38:[1,1,1,32]], dim=-2` | `cat_5:[1,1,(s15+1),32]` | `s15` |
| `cat_6` | `aten.cat.default` | `tensors=[cat_1:[1,1,s15,32],transpose_2:[1,1,1,32]], dim=-2` | `cat_6:[1,1,(s15+1),32]` | `s15` |
| `unsqueeze_16` | `aten.unsqueeze.default` | `self=cat_5:[1,1,(s15+1),32], dim=2` | `unsqueeze_16:[1,1,1,(s15+1),32]` | `s15` |
| `expand_1` | `aten.expand.default` | `self=unsqueeze_16:[1,1,1,(s15+1),32], size=[1,1,2,(s15+1),32]` | `expand_1:[1,1,2,(s15+1),32]` | `s15` |
| `view_3` | `aten.view.default` | `self=expand_1:[1,1,2,(s15+1),32], size=[1,2,(s15+1),32]` | `view_3:[1,2,(s15+1),32]` | `s15` |
| `unsqueeze_17` | `aten.unsqueeze.default` | `self=cat_6:[1,1,(s15+1),32], dim=2` | `unsqueeze_17:[1,1,1,(s15+1),32]` | `s15` |
| `expand_2` | `aten.expand.default` | `self=unsqueeze_17:[1,1,1,(s15+1),32], size=[1,1,2,(s15+1),32]` | `expand_2:[1,1,2,(s15+1),32]` | `s15` |
| `view_4` | `aten.view.default` | `self=expand_2:[1,1,2,(s15+1),32], size=[1,2,(s15+1),32]` | `view_4:[1,2,(s15+1),32]` | `s15` |
| `transpose_3` | `aten.transpose.int` | `self=view_3:[1,2,(s15+1),32], dim0=2, dim1=3` | `transpose_3:[1,2,32,(s15+1)]` | `s15` |
| `matmul` | `aten.matmul.default` | `self=add_37:[1,2,1,32], other=transpose_3:[1,2,32,(s15+1)]` | `matmul:[1,2,1,(s15+1)]` | `s15` |
| `mul_112` | `aten.mul.Tensor` | `self=matmul:[1,2,1,(s15+1)], other=0.1767766952966369` | `mul_112:[1,2,1,(s15+1)]` | `s15` |
| `add_73` | `aten.add.Tensor` | `self=mul_112:[1,2,1,(s15+1)], other=where:[1,1,1,(s15+1)]` | `add_73:[1,2,1,(s15+1)]` | `s15` |
| `softmax` | `aten.softmax.int` | `self=add_73:[1,2,1,(s15+1)], dim=-1, dtype={"as_scalar_type":7}` | `softmax:[1,2,1,(s15+1)]` | `s15` |
| `nodes[106]` | `aten._assert_tensor_metadata.default` | `a=softmax:[1,2,1,(s15+1)], size=None, stride=None, dtype={"as_scalar_type":7}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s15` |
| `clone_2` | `aten.clone.default` | `self=softmax:[1,2,1,(s15+1)]` | `clone_2:[1,2,1,(s15+1)]` | `s15` |
| `matmul_1` | `aten.matmul.default` | `self=clone_2:[1,2,1,(s15+1)], other=view_4:[1,2,(s15+1),32]` | `matmul_1:[1,2,1,32]` | `s15` |

</details>

<a id="artifact-36"></a>

## smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static

[Saved graph](models/smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static/models/model.json) · [Contract](models/smolvlm-256m/image-text-generation/tiny/forward/fp32/dynamo/static/contract.json)

Graph SHA256: `d157748013b924d75b1d47184915f1233c6f1a77207865ef5de4e807109f9d02`.

| Symbol or expression | Minimum | Maximum |
| --- | ---: | ---: |
| `u0` | `0` | `1` |
| `u1` | `0` | `1` |
| `u5` | `0` | `1` |
| `u8` | `0` | `1` |

| Operator | Affected nodes | Symbols | Example node |
| --- | ---: | --- | --- |
| `_operator.eq` | 4 | `true`, `u0`, `u1`, `u8` | `eq_122` |
| `_operator.ge` | 5 | `true`, `u0`, `u1`, `u8` | `ge_6` |
| `_operator.le` | 4 | `true`, `u0`, `u1`, `u8` | `le_4` |
| `_operator.mul` | 1 | `u1` | `mul_222` |
| `aten.__and__.Tensor` | 1 | `u0` | `and_2` |
| `aten._assert_scalar.default` | 11 | `true`, `u0`, `u1`, `u8` | `nodes[12]` |
| `aten._assert_tensor_metadata.default` | 6 | `u0`, `u1` | `nodes[25]` |
| `aten._unsafe_view.default` | 2 | `u0` | `_unsafe_view` |
| `aten.add.Tensor` | 5 | `u0` | `add_98` |
| `aten.arange.default` | 1 | `u0` | `arange_3` |
| `aten.bucketize.Tensor` | 2 | `u0` | `bucketize` |
| `aten.cat.default` | 1 | `u1` | `cat` |
| `aten.clamp.default` | 2 | `u0` | `clamp` |
| `aten.clone.default` | 4 | `u0` | `clone` |
| `aten.conv2d.padding` | 1 | `u0` | `conv2d` |
| `aten.embedding.default` | 1 | `u0` | `embedding_1` |
| `aten.eq.Scalar` | 1 | `u1` | `eq_120` |
| `aten.expand.default` | 1 | `u0` | `expand` |
| `aten.full.default` | 1 | `u0` | `full` |
| `aten.gelu.default` | 1 | `u0` | `gelu` |
| `aten.gt.Scalar` | 1 | `u0` | `gt` |
| `aten.index.Tensor` | 3 | `u0` | `index` |
| `aten.item.default` | 2 | `u1`, `u8` | `item` |
| `aten.layer_norm.default` | 3 | `u0` | `layer_norm` |
| `aten.linear.default` | 7 | `u0` | `linear` |
| `aten.masked_scatter.default` | 1 | `u1` | `masked_scatter` |
| `aten.matmul.default` | 2 | `u0` | `matmul` |
| `aten.mul.Tensor` | 6 | `u0` | `mul_29` |
| `aten.permute.default` | 2 | `u0` | `permute` |
| `aten.reciprocal.default` | 2 | `u0` | `reciprocal` |
| `aten.select.int` | 2 | `u0` | `select` |
| `aten.softmax.int` | 1 | `u0` | `softmax` |
| `aten.split_with_sizes.default` | 1 | `u0`, `u1` | `getitem_1` |
| `aten.sum.dim_IntList` | 3 | `u0` | `sum_3` |
| `aten.sym_size.int` | 1 | `u0` | `sym_size_int_4` |
| `aten.transpose.int` | 6 | `u0` | `transpose` |
| `aten.unfold.default` | 2 | `u0` | `unfold` |
| `aten.unsqueeze.default` | 7 | `u0` | `unsqueeze_1` |
| `aten.view.default` | 11 | `u0`, `u1` | `view_3` |
| `aten.where.ScalarOther` | 1 | `u0` | `where_1` |
| `aten.where.self` | 1 | `u0` | `where` |
| `torch.sym_ite` | 2 | `true`, `u8` | `sym_ite_1` |
| `torch.sym_not` | 1 | `u0` | `sym_not_1` |

<details>
<summary>Every affected node: tensor shapes and named argument configurations</summary>

| Node | Operator | Inputs and argument configurations | Outputs | Symbols |
| --- | --- | --- | --- | --- |
| `index` | `aten.index.Tensor` | `self=view:[1,3,32,32], indices=[ne:[1]]` | `index:[u0,3,32,32]` | `u0` |
| `sym_size_int_4` | `aten.sym_size.int` | `self=index:[u0,3,32,32], dim=0` | `sym_size_int_4=u0` | `u0` |
| `ge_6` | `_operator.ge` | `a=u0, b=0` | `ge_6=GreaterThan(u0,0)` | `u0` |
| `nodes[12]` | `aten._assert_scalar.default` | `self=GreaterThan(u0,0), assert_msg="Runtime assertion failed for expression u0 >= 0 on node 'ge_6'"` | `—` | `u0` |
| `le_4` | `_operator.le` | `a=u0, b=1` | `le_4=LessThan(u0,1)` | `u0` |
| `nodes[14]` | `aten._assert_scalar.default` | `self=LessThan(u0,1), assert_msg="Runtime assertion failed for expression u0 <= 1 on node 'le_4'"` | `—` | `u0` |
| `eq_122` | `_operator.eq` | `a=u0, b=0` | `eq_122=Equality(u0,0)` | `u0` |
| `sym_not_1` | `torch.sym_not` | `a=Equality(u0,0)` | `sym_not_1=Unequality(u0,0)` | `u0` |
| `nodes[17]` | `aten._assert_scalar.default` | `self=Unequality(u0,0), assert_msg="Runtime assertion failed for expression Ne(u0, 0) on node 'sym_not_1'"` | `—` | `u0` |
| `eq_2` | `_operator.eq` | `a=u0, b=0` | `eq_2=Equality(u0,0)` | `u0` |
| `index_1` | `aten.index.Tensor` | `self=view_2:[1,32,32], indices=[ne:[1]]` | `index_1:[u0,32,32]` | `u0` |
| `unfold` | `aten.unfold.default` | `self=index_1:[u0,32,32], dimension=1, size=8, step=8` | `unfold:[u0,4,32,8]` | `u0` |
| `unfold_1` | `aten.unfold.default` | `self=unfold:[u0,4,32,8], dimension=2, size=8, step=8` | `unfold_1:[u0,4,4,8,8]` | `u0` |
| `sum_3` | `aten.sum.dim_IntList` | `self=unfold_1:[u0,4,4,8,8], dim=[-1,-2]` | `sum_3:[u0,4,4]` | `u0` |
| `gt` | `aten.gt.Scalar` | `self=sum_3:[u0,4,4], other=0` | `gt:[u0,4,4]` | `u0` |
| `nodes[25]` | `aten._assert_tensor_metadata.default` | `a=gt:[u0,4,4], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `u0` |
| `conv2d` | `aten.conv2d.padding` | `input=index:[u0,3,32,32], weight=p_model_model_vision_model_embeddings_patch_embedding_weight:[32,3,8,8], bias=p_model_model_vision_model_embeddings_patch_embedding_bias:[32], stride=[8,8]` | `conv2d:[u0,32,4,4]` | `u0` |
| `view_3` | `aten.view.default` | `self=conv2d:[u0,32,4,4], size=[u0,32,16]` | `view_3:[u0,32,16]` | `u0` |
| `transpose` | `aten.transpose.int` | `self=view_3:[u0,32,16], dim0=1, dim1=2` | `transpose:[u0,16,32]` | `u0` |
| `full` | `aten.full.default` | `size=[u0,16], fill_value=0, device={"as_device":{"index":null,"type":"cpu"}}, pin_memory=False` | `full:[u0,16]` | `u0` |
| `select` | `aten.select.int` | `self=gt:[u0,4,4], dim=2, index=0` | `select:[u0,4]` | `u0` |
| `sum_4` | `aten.sum.dim_IntList` | `self=select:[u0,4], dim=[1]` | `sum_4:[u0]` | `u0` |
| `select_1` | `aten.select.int` | `self=gt:[u0,4,4], dim=1, index=0` | `select_1:[u0,4]` | `u0` |
| `sum_5` | `aten.sum.dim_IntList` | `self=select_1:[u0,4], dim=[1]` | `sum_5:[u0]` | `u0` |
| `reciprocal` | `aten.reciprocal.default` | `self=sum_4:[u0]` | `reciprocal:[u0]` | `u0` |
| `mul_29` | `aten.mul.Tensor` | `self=reciprocal:[u0], other=1.0` | `mul_29:[u0]` | `u0` |
| `reciprocal_1` | `aten.reciprocal.default` | `self=sum_5:[u0]` | `reciprocal_1:[u0]` | `u0` |
| `mul_32` | `aten.mul.Tensor` | `self=reciprocal_1:[u0], other=1.0` | `mul_32:[u0]` | `u0` |
| `unsqueeze_1` | `aten.unsqueeze.default` | `self=mul_29:[u0], dim=1` | `unsqueeze_1:[u0,1]` | `u0` |
| `mul_35` | `aten.mul.Tensor` | `self=unsqueeze:[1,4], other=unsqueeze_1:[u0,1]` | `mul_35:[u0,4]` | `u0` |
| `unsqueeze_3` | `aten.unsqueeze.default` | `self=mul_32:[u0], dim=1` | `unsqueeze_3:[u0,1]` | `u0` |
| `mul_39` | `aten.mul.Tensor` | `self=unsqueeze_2:[1,4], other=unsqueeze_3:[u0,1]` | `mul_39:[u0,4]` | `u0` |
| `clamp` | `aten.clamp.default` | `self=mul_35:[u0,4], min=None, max=0.999999` | `clamp:[u0,4]` | `u0` |
| `clamp_1` | `aten.clamp.default` | `self=mul_39:[u0,4], min=None, max=0.999999` | `clamp_1:[u0,4]` | `u0` |
| `bucketize` | `aten.bucketize.Tensor` | `self=clamp:[u0,4], boundaries=arange:[3], right=True` | `bucketize:[u0,4]` | `u0` |
| `bucketize_1` | `aten.bucketize.Tensor` | `self=clamp_1:[u0,4], boundaries=arange:[3], right=True` | `bucketize_1:[u0,4]` | `u0` |
| `unsqueeze_4` | `aten.unsqueeze.default` | `self=bucketize:[u0,4], dim=2` | `unsqueeze_4:[u0,4,1]` | `u0` |
| `mul_52` | `aten.mul.Tensor` | `self=unsqueeze_4:[u0,4,1], other=4` | `mul_52:[u0,4,1]` | `u0` |
| `unsqueeze_5` | `aten.unsqueeze.default` | `self=bucketize_1:[u0,4], dim=1` | `unsqueeze_5:[u0,1,4]` | `u0` |
| `add_98` | `aten.add.Tensor` | `self=mul_52:[u0,4,1], other=unsqueeze_5:[u0,1,4]` | `add_98:[u0,4,4]` | `u0` |
| `view_4` | `aten.view.default` | `self=add_98:[u0,4,4], size=[u0,-1]` | `view_4:[u0,16]` | `u0` |
| `view_5` | `aten.view.default` | `self=gt:[u0,4,4], size=[u0,-1]` | `view_5:[u0,16]` | `u0` |
| `where` | `aten.where.self` | `condition=view_5:[u0,16], self=view_4:[u0,16], other=full:[u0,16]` | `where:[u0,16]` | `u0` |
| `embedding_1` | `aten.embedding.default` | `weight=p_model_model_vision_model_embeddings_position_embedding_weight:[16,32], indices=where:[u0,16]` | `embedding_1:[u0,16,32]` | `u0` |
| `add_116` | `aten.add.Tensor` | `self=transpose:[u0,16,32], other=embedding_1:[u0,16,32]` | `add_116:[u0,16,32]` | `u0` |
| `view_6` | `aten.view.default` | `self=gt:[u0,4,4], size=[u0,-1]` | `view_6:[u0,16]` | `u0` |
| `nodes[61]` | `aten._assert_tensor_metadata.default` | `a=view_6:[u0,16], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `u0` |
| `arange_3` | `aten.arange.default` | `end=u0, device={"as_device":{"index":null,"type":"cpu"}}, pin_memory=False` | `arange_3:[u0]` | `u0` |
| `unsqueeze_6` | `aten.unsqueeze.default` | `self=arange_3:[u0], dim=1` | `unsqueeze_6:[u0,1]` | `u0` |
| `unsqueeze_7` | `aten.unsqueeze.default` | `self=unsqueeze_6:[u0,1], dim=2` | `unsqueeze_7:[u0,1,1]` | `u0` |
| `unsqueeze_8` | `aten.unsqueeze.default` | `self=unsqueeze_7:[u0,1,1], dim=3` | `unsqueeze_8:[u0,1,1,1]` | `u0` |
| `index_2` | `aten.index.Tensor` | `self=view_6:[u0,16], indices=[unsqueeze_8:[u0,1,1,1],unsqueeze_17:[1,1,1,16]]` | `index_2:[u0,1,1,16]` | `u0` |
| `nodes[81]` | `aten._assert_tensor_metadata.default` | `a=index_2:[u0,1,1,16], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `u0` |
| `and_2` | `aten.__and__.Tensor` | `self=and_1:[1,1,16,1], other=index_2:[u0,1,1,16]` | `and_2:[u0,1,16,16]` | `u0` |
| `expand` | `aten.expand.default` | `self=and_2:[u0,1,16,16], size=[u0,-1,16,16]` | `expand:[u0,1,16,16]` | `u0` |
| `where_1` | `aten.where.ScalarOther` | `condition=expand:[u0,1,16,16], self=zeros:[], other=-3.4028234663852886e+38` | `where_1:[u0,1,16,16]` | `u0` |
| `layer_norm` | `aten.layer_norm.default` | `input=add_116:[u0,16,32], normalized_shape=[32], weight=p_model_model_vision_model_encoder_layers_0_layer_norm1_weight:[32], bias=p_model_model_vision_model_encoder_layers_0_layer_norm1_bias:[32], eps=1e-06, cudnn_enable=False` | `layer_norm:[u0,16,32]` | `u0` |
| `linear` | `aten.linear.default` | `input=layer_norm:[u0,16,32], weight=p_model_model_vision_model_encoder_layers_0_self_attn_q_proj_weight:[32,32], bias=p_model_model_vision_model_encoder_layers_0_self_attn_q_proj_bias:[32]` | `linear:[u0,16,32]` | `u0` |
| `view_7` | `aten.view.default` | `self=linear:[u0,16,32], size=[u0,16,-1,16]` | `view_7:[u0,16,2,16]` | `u0` |
| `transpose_1` | `aten.transpose.int` | `self=view_7:[u0,16,2,16], dim0=1, dim1=2` | `transpose_1:[u0,2,16,16]` | `u0` |
| `linear_1` | `aten.linear.default` | `input=layer_norm:[u0,16,32], weight=p_model_model_vision_model_encoder_layers_0_self_attn_k_proj_weight:[32,32], bias=p_model_model_vision_model_encoder_layers_0_self_attn_k_proj_bias:[32]` | `linear_1:[u0,16,32]` | `u0` |
| `view_8` | `aten.view.default` | `self=linear_1:[u0,16,32], size=[u0,16,-1,16]` | `view_8:[u0,16,2,16]` | `u0` |
| `transpose_2` | `aten.transpose.int` | `self=view_8:[u0,16,2,16], dim0=1, dim1=2` | `transpose_2:[u0,2,16,16]` | `u0` |
| `linear_2` | `aten.linear.default` | `input=layer_norm:[u0,16,32], weight=p_model_model_vision_model_encoder_layers_0_self_attn_v_proj_weight:[32,32], bias=p_model_model_vision_model_encoder_layers_0_self_attn_v_proj_bias:[32]` | `linear_2:[u0,16,32]` | `u0` |
| `view_9` | `aten.view.default` | `self=linear_2:[u0,16,32], size=[u0,16,-1,16]` | `view_9:[u0,16,2,16]` | `u0` |
| `transpose_3` | `aten.transpose.int` | `self=view_9:[u0,16,2,16], dim0=1, dim1=2` | `transpose_3:[u0,2,16,16]` | `u0` |
| `transpose_4` | `aten.transpose.int` | `self=transpose_2:[u0,2,16,16], dim0=-1, dim1=-2` | `transpose_4:[u0,2,16,16]` | `u0` |
| `matmul` | `aten.matmul.default` | `self=transpose_1:[u0,2,16,16], other=transpose_4:[u0,2,16,16]` | `matmul:[u0,2,16,16]` | `u0` |
| `mul_106` | `aten.mul.Tensor` | `self=matmul:[u0,2,16,16], other=0.25` | `mul_106:[u0,2,16,16]` | `u0` |
| `add_221` | `aten.add.Tensor` | `self=mul_106:[u0,2,16,16], other=where_1:[u0,1,16,16]` | `add_221:[u0,2,16,16]` | `u0` |
| `softmax` | `aten.softmax.int` | `self=add_221:[u0,2,16,16], dim=-1, dtype={"as_scalar_type":7}` | `softmax:[u0,2,16,16]` | `u0` |
| `nodes[101]` | `aten._assert_tensor_metadata.default` | `a=softmax:[u0,2,16,16], size=None, stride=None, dtype={"as_scalar_type":7}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `u0` |
| `clone` | `aten.clone.default` | `self=softmax:[u0,2,16,16]` | `clone:[u0,2,16,16]` | `u0` |
| `matmul_1` | `aten.matmul.default` | `self=clone:[u0,2,16,16], other=transpose_3:[u0,2,16,16]` | `matmul_1:[u0,2,16,16]` | `u0` |
| `transpose_5` | `aten.transpose.int` | `self=matmul_1:[u0,2,16,16], dim0=1, dim1=2` | `transpose_5:[u0,16,2,16]` | `u0` |
| `clone_1` | `aten.clone.default` | `self=transpose_5:[u0,16,2,16], memory_format={"as_memory_format":1}` | `clone_1:[u0,16,2,16]` | `u0` |
| `view_10` | `aten.view.default` | `self=clone_1:[u0,16,2,16], size=[u0,16,-1]` | `view_10:[u0,16,32]` | `u0` |
| `linear_3` | `aten.linear.default` | `input=view_10:[u0,16,32], weight=p_model_model_vision_model_encoder_layers_0_self_attn_out_proj_weight:[32,32], bias=p_model_model_vision_model_encoder_layers_0_self_attn_out_proj_bias:[32]` | `linear_3:[u0,16,32]` | `u0` |
| `add_260` | `aten.add.Tensor` | `self=add_116:[u0,16,32], other=linear_3:[u0,16,32]` | `add_260:[u0,16,32]` | `u0` |
| `layer_norm_1` | `aten.layer_norm.default` | `input=add_260:[u0,16,32], normalized_shape=[32], weight=p_model_model_vision_model_encoder_layers_0_layer_norm2_weight:[32], bias=p_model_model_vision_model_encoder_layers_0_layer_norm2_bias:[32], eps=1e-06, cudnn_enable=False` | `layer_norm_1:[u0,16,32]` | `u0` |
| `linear_4` | `aten.linear.default` | `input=layer_norm_1:[u0,16,32], weight=p_model_model_vision_model_encoder_layers_0_mlp_fc1_weight:[64,32], bias=p_model_model_vision_model_encoder_layers_0_mlp_fc1_bias:[64]` | `linear_4:[u0,16,64]` | `u0` |
| `gelu` | `aten.gelu.default` | `self=linear_4:[u0,16,64], approximate="tanh"` | `gelu:[u0,16,64]` | `u0` |
| `linear_5` | `aten.linear.default` | `input=gelu:[u0,16,64], weight=p_model_model_vision_model_encoder_layers_0_mlp_fc2_weight:[32,64], bias=p_model_model_vision_model_encoder_layers_0_mlp_fc2_bias:[32]` | `linear_5:[u0,16,32]` | `u0` |
| `add_281` | `aten.add.Tensor` | `self=add_260:[u0,16,32], other=linear_5:[u0,16,32]` | `add_281:[u0,16,32]` | `u0` |
| `layer_norm_2` | `aten.layer_norm.default` | `input=add_281:[u0,16,32], normalized_shape=[32], weight=p_model_model_vision_model_post_layernorm_weight:[32], bias=p_model_model_vision_model_post_layernorm_bias:[32], eps=1e-06, cudnn_enable=False` | `layer_norm_2:[u0,16,32]` | `u0` |
| `view_11` | `aten.view.default` | `self=layer_norm_2:[u0,16,32], size=[u0,4,4,32]` | `view_11:[u0,4,4,32]` | `u0` |
| `view_12` | `aten.view.default` | `self=view_11:[u0,4,4,32], size=[u0,4,2,64]` | `view_12:[u0,4,2,64]` | `u0` |
| `permute` | `aten.permute.default` | `self=view_12:[u0,4,2,64], dims=[0,2,1,3]` | `permute:[u0,2,4,64]` | `u0` |
| `clone_2` | `aten.clone.default` | `self=permute:[u0,2,4,64], memory_format={"as_memory_format":1}` | `clone_2:[u0,2,4,64]` | `u0` |
| `_unsafe_view` | `aten._unsafe_view.default` | `self=clone_2:[u0,2,4,64], size=[u0,2,2,128]` | `_unsafe_view:[u0,2,2,128]` | `u0` |
| `permute_1` | `aten.permute.default` | `self=_unsafe_view:[u0,2,2,128], dims=[0,2,1,3]` | `permute_1:[u0,2,2,128]` | `u0` |
| `clone_3` | `aten.clone.default` | `self=permute_1:[u0,2,2,128], memory_format={"as_memory_format":1}` | `clone_3:[u0,2,2,128]` | `u0` |
| `_unsafe_view_1` | `aten._unsafe_view.default` | `self=clone_3:[u0,2,2,128], size=[u0,4,128]` | `_unsafe_view_1:[u0,4,128]` | `u0` |
| `linear_6` | `aten.linear.default` | `input=_unsafe_view_1:[u0,4,128], weight=p_model_model_connector_modality_projection_proj_weight:[64,128]` | `linear_6:[u0,4,64]` | `u0` |
| `item` | `aten.item.default` | `self=getitem:[]` | `item=u1` | `u1` |
| `ge_7` | `_operator.ge` | `a=u1, b=0` | `ge_7=GreaterThan(u1,0)` | `u1` |
| `nodes[127]` | `aten._assert_scalar.default` | `self=GreaterThan(u1,0), assert_msg="Runtime assertion failed for expression u1 >= 0 on node 'ge_7'"` | `—` | `u1` |
| `le_5` | `_operator.le` | `a=u1, b=1` | `le_5=LessThan(u1,1)` | `u1` |
| `nodes[129]` | `aten._assert_scalar.default` | `self=LessThan(u1,1), assert_msg="Runtime assertion failed for expression u1 <= 1 on node 'le_5'"` | `—` | `u1` |
| `eq_123` | `_operator.eq` | `a=u1, b=u0` | `eq_123=Equality(u1,u0)` | `u0`, `u1` |
| `nodes[131]` | `aten._assert_scalar.default` | `self=Equality(u1,u0), assert_msg="Runtime assertion failed for expression Eq(u1, u0) on node 'eq_123'"` | `—` | `u0`, `u1` |
| `getitem_1` | `aten.split_with_sizes.default` | `self=linear_6:[u0,4,64], split_sizes=[u1]` | `[getitem_1:[u1,4,64]]` | `u0`, `u1` |
| `view_13` | `aten.view.default` | `self=getitem_1:[u1,4,64], size=[-1,64]` | `view_13:[(4*u1),64]` | `u1` |
| `cat` | `aten.cat.default` | `tensors=[view_13:[(4*u1),64]]` | `cat:[(4*u1),64]` | `u1` |
| `nodes[135]` | `aten._assert_tensor_metadata.default` | `a=cat:[(4*u1),64], size=None, stride=None, dtype={"as_scalar_type":7}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `u1` |
| `nodes[139]` | `aten._assert_tensor_metadata.default` | `a=cat:[(4*u1),64], size=None, stride=None, dtype={"as_scalar_type":7}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `u1` |
| `mul_222` | `_operator.mul` | `a=256, b=u1` | `mul_222=(256*u1)` | `u1` |
| `eq_120` | `aten.eq.Scalar` | `self=mul_221:[], other=(256*u1)` | `eq_120:[]` | `u1` |
| `item_1` | `aten.item.default` | `self=_is_all_true:[]` | `item_1=Equality(u8,1)` | `u8` |
| `sym_ite_1` | `torch.sym_ite` | `b=Equality(u8,1), t=1, f=0` | `sym_ite_1=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true))` | `true`, `u8` |
| `ge_8` | `_operator.ge` | `a=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)), b=0` | `ge_8=True` | `true`, `u8` |
| `le_6` | `_operator.le` | `a=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)), b=1` | `le_6=LessThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1)` | `true`, `u8` |
| `nodes[150]` | `aten._assert_scalar.default` | `self=LessThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression u8 <= 1 on node 'le_6'"` | `—` | `true`, `u8` |
| `sym_ite_2` | `torch.sym_ite` | `b=Equality(u8,1), t=1, f=0` | `sym_ite_2=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true))` | `true`, `u8` |
| `ge_9` | `_operator.ge` | `a=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)), b=1` | `ge_9=GreaterThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1)` | `true`, `u8` |
| `nodes[153]` | `aten._assert_scalar.default` | `self=GreaterThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression 1 <= Piecewise((1, Eq(u8, 1)), (0, True)) on node 'ge_9'"` | `—` | `true`, `u8` |
| `eq_124` | `_operator.eq` | `a=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)), b=1` | `eq_124=Equality(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1)` | `true`, `u8` |
| `nodes[155]` | `aten._assert_scalar.default` | `self=Equality(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression Eq(Piecewise((1, Eq(u8, 1)), (0, True)), 1) on node 'eq_124'"` | `—` | `true`, `u8` |
| `ge_5` | `_operator.ge` | `a=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)), b=1` | `ge_5=GreaterThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1)` | `true`, `u8` |
| `nodes[157]` | `aten._assert_scalar.default` | `self=GreaterThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression u2 >= 1 on node 'ge_3'"` | `—` | `true`, `u8` |
| `le_2` | `_operator.le` | `a=Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)), b=1` | `le_2=LessThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1)` | `true`, `u8` |
| `nodes[159]` | `aten._assert_scalar.default` | `self=LessThan(Piecewise(ExprCondPair(1,Equality(u8,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression u2 <= 1 on node 'le_10'"` | `—` | `true`, `u8` |
| `masked_scatter` | `aten.masked_scatter.default` | `self=embedding:[1,11,64], mask=unsqueeze_18:[1,11,1], source=cat:[(4*u1),64]` | `masked_scatter:[1,11,64]` | `u1` |

</details>

<a id="artifact-37"></a>

## smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static

[Saved graph](models/smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static/models/model.json) · [Contract](models/smolvlm-256m/image-text-generation/tiny/prefill/fp32/dynamo/static/contract.json)

Graph SHA256: `66e95af080a97668ed25501d58e46937e617b81e38db7fe2c7ae954748d6b9d2`.

| Symbol or expression | Minimum | Maximum |
| --- | ---: | ---: |
| `u1` | `0` | `1` |
| `u2` | `0` | `1` |

| Operator | Affected nodes | Symbols | Example node |
| --- | ---: | --- | --- |
| `_operator.eq` | 1 | `true`, `u2` | `eq_3` |
| `_operator.ge` | 3 | `true`, `u2` | `ge_1` |
| `_operator.le` | 2 | `true`, `u2` | `le_2` |
| `aten._assert_scalar.default` | 5 | `true`, `u2` | `nodes[16]` |
| `aten.item.default` | 1 | `u2` | `item` |
| `torch.sym_ite` | 2 | `true`, `u2` | `sym_ite_1` |

<details>
<summary>Every affected node: tensor shapes and named argument configurations</summary>

| Node | Operator | Inputs and argument configurations | Outputs | Symbols |
| --- | --- | --- | --- | --- |
| `item` | `aten.item.default` | `self=_is_all_true:[]` | `item=Equality(u2,1)` | `u2` |
| `sym_ite_1` | `torch.sym_ite` | `b=Equality(u2,1), t=1, f=0` | `sym_ite_1=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true))` | `true`, `u2` |
| `ge_1` | `_operator.ge` | `a=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)), b=0` | `ge_1=True` | `true`, `u2` |
| `le_2` | `_operator.le` | `a=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)), b=1` | `le_2=LessThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1)` | `true`, `u2` |
| `nodes[16]` | `aten._assert_scalar.default` | `self=LessThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression u2 <= 1 on node 'le_2'"` | `—` | `true`, `u2` |
| `sym_ite_2` | `torch.sym_ite` | `b=Equality(u2,1), t=1, f=0` | `sym_ite_2=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true))` | `true`, `u2` |
| `ge_2` | `_operator.ge` | `a=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)), b=1` | `ge_2=GreaterThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1)` | `true`, `u2` |
| `nodes[19]` | `aten._assert_scalar.default` | `self=GreaterThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression 1 <= Piecewise((1, Eq(u2, 1)), (0, True)) on node 'ge_2'"` | `—` | `true`, `u2` |
| `eq_3` | `_operator.eq` | `a=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)), b=1` | `eq_3=Equality(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1)` | `true`, `u2` |
| `nodes[21]` | `aten._assert_scalar.default` | `self=Equality(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression Eq(Piecewise((1, Eq(u2, 1)), (0, True)), 1) on node 'eq_3'"` | `—` | `true`, `u2` |
| `ge` | `_operator.ge` | `a=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)), b=1` | `ge=GreaterThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1)` | `true`, `u2` |
| `nodes[23]` | `aten._assert_scalar.default` | `self=GreaterThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression u0 >= 1 on node 'ge'"` | `—` | `true`, `u2` |
| `le` | `_operator.le` | `a=Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)), b=1` | `le=LessThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1)` | `true`, `u2` |
| `nodes[25]` | `aten._assert_scalar.default` | `self=LessThan(Piecewise(ExprCondPair(1,Equality(u2,1)),ExprCondPair(0,true)),1), assert_msg="Runtime assertion failed for expression u0 <= 1 on node 'le_1'"` | `—` | `true`, `u2` |

</details>

<a id="artifact-40"></a>

## t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic

[Saved graph](models/t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic/models/model.json) · [Contract](models/t5-small/text-encoder-decoder/tiny/decode/fp32/dynamo/dynamic/contract.json)

Graph SHA256: `99a555fd258ba0c5c71fe2c9d8eee19a3b0ce2864af0e2a5dc323a3c74ccf3fc`.

| Symbol or expression | Minimum | Maximum |
| --- | ---: | ---: |
| `s0` | `1` | `8` |
| `s0 + 1` | `2` | `9` |

| Operator | Affected nodes | Symbols | Example node |
| --- | ---: | --- | --- |
| `_operator.add` | 1 | `s0` | `add_132` |
| `_operator.eq` | 2 | `s0` | `eq_47` |
| `_operator.le` | 2 | `s0` | `le_4` |
| `aten.__and__.Tensor` | 2 | `s0` | `and_1` |
| `aten._assert_tensor_metadata.default` | 5 | `s0` | `nodes[22]` |
| `aten._to_copy.default` | 3 | `s0` | `_to_copy` |
| `aten.add.Tensor` | 7 | `s0` | `add_13` |
| `aten.arange.default` | 2 | `s0` | `arange_3` |
| `aten.cat.default` | 4 | `s0` | `cat` |
| `aten.clone.default` | 1 | `s0` | `clone_5` |
| `aten.div.Tensor` | 2 | `s0` | `div` |
| `aten.embedding.default` | 1 | `s0` | `embedding_1` |
| `aten.expand.default` | 1 | `s0` | `expand` |
| `aten.full_like.default` | 1 | `s0` | `full_like` |
| `aten.index.Tensor` | 1 | `s0` | `index` |
| `aten.le.Tensor` | 1 | `s0` | `le_3` |
| `aten.log.default` | 1 | `s0` | `log` |
| `aten.lt.Scalar` | 1 | `s0` | `lt` |
| `aten.matmul.default` | 2 | `s0` | `matmul` |
| `aten.min.other` | 2 | `s0` | `min_1` |
| `aten.mul.Tensor` | 2 | `s0` | `mul_65` |
| `aten.neg.default` | 1 | `s0` | `neg` |
| `aten.permute.default` | 1 | `s0` | `permute` |
| `aten.softmax.int` | 1 | `s0` | `softmax` |
| `aten.sub.Tensor` | 1 | `s0` | `sub_18` |
| `aten.sym_size.int` | 4 | `s0` | `sym_size_int_9` |
| `aten.transpose.int` | 1 | `s0` | `transpose_3` |
| `aten.unsqueeze.default` | 5 | `s0` | `unsqueeze_9` |
| `aten.where.ScalarOther` | 1 | `s0` | `where` |
| `aten.where.self` | 1 | `s0` | `where_2` |
| `aten.zeros_like.default` | 1 | `s0` | `zeros_like` |

<details>
<summary>Every affected node: tensor shapes and named argument configurations</summary>

| Node | Operator | Inputs and argument configurations | Outputs | Symbols |
| --- | --- | --- | --- | --- |
| `sym_size_int_9` | `aten.sym_size.int` | `self=decoder_attention_mask:[1,(s0+1)], dim=1` | `sym_size_int_9=(s0+1)` | `s0` |
| `sym_size_int_10` | `aten.sym_size.int` | `self=past_0_self_key:[1,2,s0,32], dim=2` | `sym_size_int_10=s0` | `s0` |
| `sym_size_int_11` | `aten.sym_size.int` | `self=past_0_self_value:[1,2,s0,32], dim=2` | `sym_size_int_11=s0` | `s0` |
| `sym_size_int` | `aten.sym_size.int` | `self=decoder_attention_mask:[1,(s0+1)], dim=1` | `sym_size_int=(s0+1)` | `s0` |
| `add_132` | `_operator.add` | `a=1, b=s0` | `add_132=(s0+1)` | `s0` |
| `le_4` | `_operator.le` | `a=(s0+1), b=(s0+1)` | `le_4=True` | `s0` |
| `eq_47` | `_operator.eq` | `a=s0, b=s0` | `eq_47=True` | `s0` |
| `le_2` | `_operator.le` | `a=(s0+1), b=(s0+1)` | `le_2=True` | `s0` |
| `eq_2` | `_operator.eq` | `a=s0, b=s0` | `eq_2=True` | `s0` |
| `cat` | `aten.cat.default` | `tensors=[clone:[0],past_0_self_key:[1,2,s0,32]], dim=-2` | `cat:[1,2,s0,32]` | `s0` |
| `cat_1` | `aten.cat.default` | `tensors=[clone_1:[0],past_0_self_value:[1,2,s0,32]], dim=-2` | `cat_1:[1,2,s0,32]` | `s0` |
| `nodes[22]` | `aten._assert_tensor_metadata.default` | `a=decoder_attention_mask:[1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":5}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `_to_copy` | `aten._to_copy.default` | `self=decoder_attention_mask:[1,(s0+1)], dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}` | `_to_copy:[1,(s0+1)]` | `s0` |
| `add_13` | `aten.add.Tensor` | `self=arange_2:[1], other=s0` | `add_13:[1]` | `s0` |
| `arange_3` | `aten.arange.default` | `end=(s0+1), device={"as_device":{"index":null,"type":"cpu"}}, pin_memory=False` | `arange_3:[(s0+1)]` | `s0` |
| `add_16` | `aten.add.Tensor` | `self=arange_3:[(s0+1)], other=0` | `add_16:[(s0+1)]` | `s0` |
| `unsqueeze_9` | `aten.unsqueeze.default` | `self=add_16:[(s0+1)], dim=0` | `unsqueeze_9:[1,(s0+1)]` | `s0` |
| `unsqueeze_10` | `aten.unsqueeze.default` | `self=unsqueeze_9:[1,(s0+1)], dim=1` | `unsqueeze_10:[1,1,(s0+1)]` | `s0` |
| `unsqueeze_11` | `aten.unsqueeze.default` | `self=unsqueeze_10:[1,1,(s0+1)], dim=2` | `unsqueeze_11:[1,1,1,(s0+1)]` | `s0` |
| `le_3` | `aten.le.Tensor` | `self=unsqueeze_11:[1,1,1,(s0+1)], other=unsqueeze_8:[1,1,1,1]` | `le_3:[1,1,1,(s0+1)]` | `s0` |
| `nodes[40]` | `aten._assert_tensor_metadata.default` | `a=le_3:[1,1,1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `and_1` | `aten.__and__.Tensor` | `self=new_ones:[], other=le_3:[1,1,1,(s0+1)]` | `and_1:[1,1,1,(s0+1)]` | `s0` |
| `index` | `aten.index.Tensor` | `self=_to_copy:[1,(s0+1)], indices=[unsqueeze_2:[1,1,1,1],unsqueeze_11:[1,1,1,(s0+1)]]` | `index:[1,1,1,(s0+1)]` | `s0` |
| `nodes[43]` | `aten._assert_tensor_metadata.default` | `a=index:[1,1,1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `and_2` | `aten.__and__.Tensor` | `self=and_1:[1,1,1,(s0+1)], other=index:[1,1,1,(s0+1)]` | `and_2:[1,1,1,(s0+1)]` | `s0` |
| `expand` | `aten.expand.default` | `self=and_2:[1,1,1,(s0+1)], size=[1,-1,1,(s0+1)]` | `expand:[1,1,1,(s0+1)]` | `s0` |
| `where` | `aten.where.ScalarOther` | `condition=expand:[1,1,1,(s0+1)], self=zeros:[], other=-3.4028234663852886e+38` | `where:[1,1,1,(s0+1)]` | `s0` |
| `cat_4` | `aten.cat.default` | `tensors=[cat:[1,2,s0,32],transpose_1:[1,2,1,32]], dim=-2` | `cat_4:[1,2,(s0+1),32]` | `s0` |
| `cat_5` | `aten.cat.default` | `tensors=[cat_1:[1,2,s0,32],transpose_2:[1,2,1,32]], dim=-2` | `cat_5:[1,2,(s0+1),32]` | `s0` |
| `add_48` | `aten.add.Tensor` | `self=unsqueeze_24:[1,1], other=s0` | `add_48:[1,1]` | `s0` |
| `arange_9` | `aten.arange.default` | `end=(s0+1), dtype={"as_scalar_type":5}, device={"as_device":{"index":null,"type":"cpu"}}, pin_memory=False` | `arange_9:[(s0+1)]` | `s0` |
| `unsqueeze_25` | `aten.unsqueeze.default` | `self=arange_9:[(s0+1)], dim=0` | `unsqueeze_25:[1,(s0+1)]` | `s0` |
| `sub_18` | `aten.sub.Tensor` | `self=unsqueeze_25:[1,(s0+1)], other=add_48:[1,1]` | `sub_18:[1,(s0+1)]` | `s0` |
| `zeros_like` | `aten.zeros_like.default` | `self=sub_18:[1,(s0+1)], pin_memory=False` | `zeros_like:[1,(s0+1)]` | `s0` |
| `min_1` | `aten.min.other` | `self=sub_18:[1,(s0+1)], other=zeros_like:[1,(s0+1)]` | `min_1:[1,(s0+1)]` | `s0` |
| `neg` | `aten.neg.default` | `self=min_1:[1,(s0+1)]` | `neg:[1,(s0+1)]` | `s0` |
| `lt` | `aten.lt.Scalar` | `self=neg:[1,(s0+1)], other=16` | `lt:[1,(s0+1)]` | `s0` |
| `nodes[103]` | `aten._assert_tensor_metadata.default` | `a=neg:[1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":5}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `_to_copy_2` | `aten._to_copy.default` | `self=neg:[1,(s0+1)], dtype={"as_scalar_type":7}` | `_to_copy_2:[1,(s0+1)]` | `s0` |
| `div` | `aten.div.Tensor` | `self=_to_copy_2:[1,(s0+1)], other=16` | `div:[1,(s0+1)]` | `s0` |
| `log` | `aten.log.default` | `self=div:[1,(s0+1)]` | `log:[1,(s0+1)]` | `s0` |
| `div_1` | `aten.div.Tensor` | `self=log:[1,(s0+1)], other=2.0794415416798357` | `div_1:[1,(s0+1)]` | `s0` |
| `mul_65` | `aten.mul.Tensor` | `self=div_1:[1,(s0+1)], other=16` | `mul_65:[1,(s0+1)]` | `s0` |
| `nodes[109]` | `aten._assert_tensor_metadata.default` | `a=mul_65:[1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":7}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `_to_copy_3` | `aten._to_copy.default` | `self=mul_65:[1,(s0+1)], dtype={"as_scalar_type":5}` | `_to_copy_3:[1,(s0+1)]` | `s0` |
| `add_75` | `aten.add.Tensor` | `self=_to_copy_3:[1,(s0+1)], other=16` | `add_75:[1,(s0+1)]` | `s0` |
| `full_like` | `aten.full_like.default` | `self=add_75:[1,(s0+1)], fill_value=31, pin_memory=False` | `full_like:[1,(s0+1)]` | `s0` |
| `min_2` | `aten.min.other` | `self=add_75:[1,(s0+1)], other=full_like:[1,(s0+1)]` | `min_2:[1,(s0+1)]` | `s0` |
| `where_2` | `aten.where.self` | `condition=lt:[1,(s0+1)], self=neg:[1,(s0+1)], other=min_2:[1,(s0+1)]` | `where_2:[1,(s0+1)]` | `s0` |
| `add_84` | `aten.add.Tensor` | `self=where_2:[1,(s0+1)], other=0` | `add_84:[1,(s0+1)]` | `s0` |
| `embedding_1` | `aten.embedding.default` | `weight=p_model_decoder_block_0_layer_0_selfattention_relative_attention_bias_weight:[32,2], indices=add_84:[1,(s0+1)]` | `embedding_1:[1,(s0+1),2]` | `s0` |
| `permute` | `aten.permute.default` | `self=embedding_1:[1,(s0+1),2], dims=[2,0,1]` | `permute:[2,1,(s0+1)]` | `s0` |
| `unsqueeze_26` | `aten.unsqueeze.default` | `self=permute:[2,1,(s0+1)], dim=0` | `unsqueeze_26:[1,2,1,(s0+1)]` | `s0` |
| `transpose_3` | `aten.transpose.int` | `self=cat_4:[1,2,(s0+1),32], dim0=2, dim1=3` | `transpose_3:[1,2,32,(s0+1)]` | `s0` |
| `matmul` | `aten.matmul.default` | `self=transpose:[1,2,1,32], other=transpose_3:[1,2,32,(s0+1)]` | `matmul:[1,2,1,(s0+1)]` | `s0` |
| `mul_95` | `aten.mul.Tensor` | `self=matmul:[1,2,1,(s0+1)], other=1.0` | `mul_95:[1,2,1,(s0+1)]` | `s0` |
| `add_106` | `aten.add.Tensor` | `self=mul_95:[1,2,1,(s0+1)], other=unsqueeze_26:[1,2,1,(s0+1)]` | `add_106:[1,2,1,(s0+1)]` | `s0` |
| `add_111` | `aten.add.Tensor` | `self=add_106:[1,2,1,(s0+1)], other=where:[1,1,1,(s0+1)]` | `add_111:[1,2,1,(s0+1)]` | `s0` |
| `softmax` | `aten.softmax.int` | `self=add_111:[1,2,1,(s0+1)], dim=-1` | `softmax:[1,2,1,(s0+1)]` | `s0` |
| `clone_5` | `aten.clone.default` | `self=softmax:[1,2,1,(s0+1)]` | `clone_5:[1,2,1,(s0+1)]` | `s0` |
| `matmul_1` | `aten.matmul.default` | `self=clone_5:[1,2,1,(s0+1)], other=cat_5:[1,2,(s0+1),32]` | `matmul_1:[1,2,1,32]` | `s0` |

</details>

<a id="artifact-53"></a>

## whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic

[Saved graph](models/whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic/models/model.json) · [Contract](models/whisper-tiny/audio-encoder-decoder/tiny/decode/fp32/dynamo/dynamic/contract.json)

Graph SHA256: `b6770b7a62aa8b71939fb21d3b49358b7e41e9ff733fa871c00d8b0d3c26d347`.

| Symbol or expression | Minimum | Maximum |
| --- | ---: | ---: |
| `s0` | `1` | `8` |
| `s0 + 1` | `2` | `9` |

| Operator | Affected nodes | Symbols | Example node |
| --- | ---: | --- | --- |
| `_operator.add` | 1 | `s0` | `add_75` |
| `_operator.eq` | 2 | `s0` | `eq_25` |
| `_operator.le` | 2 | `s0` | `le_4` |
| `aten.__and__.Tensor` | 2 | `s0` | `and_1` |
| `aten._assert_tensor_metadata.default` | 3 | `s0` | `nodes[30]` |
| `aten._to_copy.default` | 1 | `s0` | `_to_copy` |
| `aten.add.Tensor` | 4 | `s0` | `add_10` |
| `aten.arange.default` | 1 | `s0` | `arange_4` |
| `aten.cat.default` | 4 | `s0` | `cat` |
| `aten.clone.default` | 1 | `s0` | `clone_5` |
| `aten.expand.default` | 1 | `s0` | `expand` |
| `aten.index.Tensor` | 1 | `s0` | `index_1` |
| `aten.le.Tensor` | 1 | `s0` | `le_3` |
| `aten.matmul.default` | 2 | `s0` | `matmul` |
| `aten.mul.Tensor` | 1 | `s0` | `mul_50` |
| `aten.softmax.int` | 1 | `s0` | `softmax` |
| `aten.sym_size.int` | 4 | `s0` | `sym_size_int_8` |
| `aten.transpose.int` | 1 | `s0` | `transpose_3` |
| `aten.unsqueeze.default` | 3 | `s0` | `unsqueeze_10` |
| `aten.where.ScalarOther` | 1 | `s0` | `where` |

<details>
<summary>Every affected node: tensor shapes and named argument configurations</summary>

| Node | Operator | Inputs and argument configurations | Outputs | Symbols |
| --- | --- | --- | --- | --- |
| `sym_size_int_8` | `aten.sym_size.int` | `self=decoder_attention_mask:[1,(s0+1)], dim=1` | `sym_size_int_8=(s0+1)` | `s0` |
| `sym_size_int_9` | `aten.sym_size.int` | `self=past_0_self_key:[1,2,s0,16], dim=2` | `sym_size_int_9=s0` | `s0` |
| `sym_size_int_10` | `aten.sym_size.int` | `self=past_0_self_value:[1,2,s0,16], dim=2` | `sym_size_int_10=s0` | `s0` |
| `sym_size_int` | `aten.sym_size.int` | `self=decoder_attention_mask:[1,(s0+1)], dim=1` | `sym_size_int=(s0+1)` | `s0` |
| `add_75` | `_operator.add` | `a=1, b=s0` | `add_75=(s0+1)` | `s0` |
| `le_4` | `_operator.le` | `a=(s0+1), b=(s0+1)` | `le_4=True` | `s0` |
| `eq_25` | `_operator.eq` | `a=s0, b=s0` | `eq_25=True` | `s0` |
| `le_2` | `_operator.le` | `a=(s0+1), b=(s0+1)` | `le_2=True` | `s0` |
| `eq_2` | `_operator.eq` | `a=s0, b=s0` | `eq_2=True` | `s0` |
| `cat` | `aten.cat.default` | `tensors=[clone:[0],past_0_self_key:[1,2,s0,16]], dim=-2` | `cat:[1,2,s0,16]` | `s0` |
| `cat_1` | `aten.cat.default` | `tensors=[clone_1:[0],past_0_self_value:[1,2,s0,16]], dim=-2` | `cat_1:[1,2,s0,16]` | `s0` |
| `add_10` | `aten.add.Tensor` | `self=arange:[1], other=s0` | `add_10:[1]` | `s0` |
| `nodes[30]` | `aten._assert_tensor_metadata.default` | `a=decoder_attention_mask:[1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":5}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `_to_copy` | `aten._to_copy.default` | `self=decoder_attention_mask:[1,(s0+1)], dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}` | `_to_copy:[1,(s0+1)]` | `s0` |
| `add_15` | `aten.add.Tensor` | `self=arange_3:[1], other=s0` | `add_15:[1]` | `s0` |
| `arange_4` | `aten.arange.default` | `end=(s0+1), device={"as_device":{"index":null,"type":"cpu"}}, pin_memory=False` | `arange_4:[(s0+1)]` | `s0` |
| `add_18` | `aten.add.Tensor` | `self=arange_4:[(s0+1)], other=0` | `add_18:[(s0+1)]` | `s0` |
| `unsqueeze_10` | `aten.unsqueeze.default` | `self=add_18:[(s0+1)], dim=0` | `unsqueeze_10:[1,(s0+1)]` | `s0` |
| `unsqueeze_11` | `aten.unsqueeze.default` | `self=unsqueeze_10:[1,(s0+1)], dim=1` | `unsqueeze_11:[1,1,(s0+1)]` | `s0` |
| `unsqueeze_12` | `aten.unsqueeze.default` | `self=unsqueeze_11:[1,1,(s0+1)], dim=2` | `unsqueeze_12:[1,1,1,(s0+1)]` | `s0` |
| `le_3` | `aten.le.Tensor` | `self=unsqueeze_12:[1,1,1,(s0+1)], other=unsqueeze_9:[1,1,1,1]` | `le_3:[1,1,1,(s0+1)]` | `s0` |
| `nodes[48]` | `aten._assert_tensor_metadata.default` | `a=le_3:[1,1,1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `and_1` | `aten.__and__.Tensor` | `self=new_ones:[], other=le_3:[1,1,1,(s0+1)]` | `and_1:[1,1,1,(s0+1)]` | `s0` |
| `index_1` | `aten.index.Tensor` | `self=_to_copy:[1,(s0+1)], indices=[unsqueeze_3:[1,1,1,1],unsqueeze_12:[1,1,1,(s0+1)]]` | `index_1:[1,1,1,(s0+1)]` | `s0` |
| `nodes[51]` | `aten._assert_tensor_metadata.default` | `a=index_1:[1,1,1,(s0+1)], size=None, stride=None, dtype={"as_scalar_type":12}, device={"as_device":{"index":null,"type":"cpu"}}, layout={"as_layout":7}` | `—` | `s0` |
| `and_2` | `aten.__and__.Tensor` | `self=and_1:[1,1,1,(s0+1)], other=index_1:[1,1,1,(s0+1)]` | `and_2:[1,1,1,(s0+1)]` | `s0` |
| `expand` | `aten.expand.default` | `self=and_2:[1,1,1,(s0+1)], size=[1,-1,1,(s0+1)]` | `expand:[1,1,1,(s0+1)]` | `s0` |
| `where` | `aten.where.ScalarOther` | `condition=expand:[1,1,1,(s0+1)], self=zeros:[], other=-3.4028234663852886e+38` | `where:[1,1,1,(s0+1)]` | `s0` |
| `cat_4` | `aten.cat.default` | `tensors=[cat:[1,2,s0,16],transpose_1:[1,2,1,16]], dim=-2` | `cat_4:[1,2,(s0+1),16]` | `s0` |
| `cat_5` | `aten.cat.default` | `tensors=[cat_1:[1,2,s0,16],transpose_2:[1,2,1,16]], dim=-2` | `cat_5:[1,2,(s0+1),16]` | `s0` |
| `transpose_3` | `aten.transpose.int` | `self=cat_4:[1,2,(s0+1),16], dim0=2, dim1=3` | `transpose_3:[1,2,16,(s0+1)]` | `s0` |
| `matmul` | `aten.matmul.default` | `self=transpose:[1,2,1,16], other=transpose_3:[1,2,16,(s0+1)]` | `matmul:[1,2,1,(s0+1)]` | `s0` |
| `mul_50` | `aten.mul.Tensor` | `self=matmul:[1,2,1,(s0+1)], other=1.0` | `mul_50:[1,2,1,(s0+1)]` | `s0` |
| `add_59` | `aten.add.Tensor` | `self=mul_50:[1,2,1,(s0+1)], other=where:[1,1,1,(s0+1)]` | `add_59:[1,2,1,(s0+1)]` | `s0` |
| `softmax` | `aten.softmax.int` | `self=add_59:[1,2,1,(s0+1)], dim=-1` | `softmax:[1,2,1,(s0+1)]` | `s0` |
| `clone_5` | `aten.clone.default` | `self=softmax:[1,2,1,(s0+1)]` | `clone_5:[1,2,1,(s0+1)]` | `s0` |
| `matmul_1` | `aten.matmul.default` | `self=clone_5:[1,2,1,(s0+1)], other=cat_5:[1,2,(s0+1),16]` | `matmul_1:[1,2,1,16]` | `s0` |

</details>
