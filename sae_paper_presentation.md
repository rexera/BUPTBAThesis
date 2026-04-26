# Neural Substrates of Word Order: SAE-based Contrastive Analysis

## 1. Research Objective

This study investigates whether large language models (specifically Llama-3.1-8B) encode word-order information as discrete, identifiable neural features. We leverage Sparse Autoencoders (SAEs) trained on Llama's residual streams to decompose internal representations into interpretable features, then apply a contrastive methodology across Chinese-English translation pairs to isolate features that respond to syntactic reordering.

## 2. Data and Annotation

We operate on three linguistically motivated subsets of bilingual sentence pairs, each tagged with a specific grammatical category:

- **YOC** (Year/Time): temporal expressions (e.g., "1940年" / "In 1940")
- **POS** (Position/Place): spatial and locative expressions
- **REF** (Reference/Pronoun): referential expressions

Each subset contains approximately 1,000 sentence pairs drawn from parallel corpora, with the target chunk annotated in XML format (e.g., `<YOC>1940年</YOC>`).

## 3. Pipeline Overview

The experiment proceeds in four sequential phases.

### Phase 1: Translation and Chunk Alignment

We employ the Qwen API (`qwen3.5-flash`) in a two-step asynchronous pipeline:

1. **Translation**: Each source sentence is translated into the target language. Chinese sources are translated into English (C2E); English sources into Chinese (E2C).
2. **Chunk Alignment**: A second API call identifies the translated counterpart of the annotated chunk and wraps it in `<here>...</here>` tags. For example:
   - Source: `他遏制<REF>自己</REF>掏出芯片的冲动。`
   - Translation: `He suppressed <here>his</here> impulse to take out the chip.`

This yields a counterfactual pair: two sentences with identical semantics, expressed in two languages with potentially different word orders.

### Phase 2: Relative Position Calculation

For each aligned pair, we compute the **relative position** of the annotated chunk in both the source and the translated sentence:

- `src_rel_pos`: character offset of the chunk's start position divided by total sentence length (range: [0, 1])
- `gen_rel_pos`: same calculation on the translated sentence
- `diff = gen_rel_pos - src_rel_pos`: the signed positional displacement

A positive diff indicates the chunk moved later in the translation; a negative diff indicates it moved earlier. Zero diff indicates no positional change.

We filter for pairs with `|diff| >= 0.5` to focus on sentences where substantial syntactic reordering has occurred. This threshold ensures we are analyzing cases where the chunk genuinely shifted position across languages, rather than cases where both languages happen to place it similarly.

### Phase 3: Feature Extraction via SAE

For each filtered pair, we feed both the source-language sentence and the translated sentence into Llama-3.1-8B independently. We extract the hidden states at a target layer (Layer 31 for the residual stream), then pass these hidden states through a pre-trained SAE encoder to obtain sparse feature activations.

Critically, we do not extract features for the entire sequence. We isolate the token span corresponding to the target chunk (the text inside the XML tags), and record only the top-k activated SAE features at those positions. This localized extraction enables direct comparison of how the same semantic content is encoded when it appears at different syntactic positions in different languages.

### Phase 4: Contrastive Feature Analysis

For each SAE feature, across all pairs in a subset, we classify its activation pattern into three categories:

- **src_only**: the feature activates above threshold only when encoding the source-language chunk
- **gen_only**: the feature activates above threshold only when encoding the translated chunk
- **both**: the feature activates in both

We then compute an **exclusivity score** (range: [0, 1]):

```
raw_ratio = max(src_only, gen_only) / (src_only + gen_only)
exclusivity = (raw_ratio - 0.5) * 2.0
```

An exclusivity of 1.0 indicates the feature fires exclusively on one side (perfect one-directional signal). An exclusivity of 0.0 indicates the feature fires equally on both sides (no directional preference). Each feature is also annotated with its `dominant_side` (src or gen) and `coverage` (the fraction of total pairs in which it participates).

## 4. Preliminary Observations

### 4.1 Language Identity Features

When running the analysis without position filtering (all pairs included), the top-ranked features exhibit a clear pattern: they track **language identity** rather than syntactic position. For example:

- Feature 250838 activates exclusively on Chinese text, regardless of whether Chinese appears as source or target.
- Feature 172478 activates exclusively on English text, regardless of direction.

This cross-subset consistency (the same feature being src-dominant in one direction and gen-dominant in the other) confirms that Llama-3.1-8B maintains strong language-identity representations at Layer 31.

### 4.2 Sample Size Considerations

When filtering for `|diff| >= 0.5`, the number of qualifying pairs drops substantially (e.g., 70 out of ~1,000 for the POS subset). At this sample size, the exclusivity metric becomes unreliable: a feature appearing 12 times on one side and 0 on the other achieves exclusivity = 1.0, but this could be driven by noise rather than genuine structural signal. Multiple approaches are under consideration:

1. Lowering the displacement threshold (e.g., `|diff| >= 0.2`) to retain more pairs while still excluding near-zero-displacement cases.
2. Prioritizing the YOC subset, where temporal expressions exhibit more consistent and dramatic positional shifts between Chinese and English.
3. Aggregating across all three subsets to increase total sample size.

## 5. Planned Causal Intervention

Once reliable word-order features are identified, we will conduct causal intervention experiments on the YOC subset. The intervention protocol:

1. Select candidate SAE features with high exclusivity and coverage.
2. During Llama's auto-regressive generation of translations, hook into the residual stream at the target layer.
3. Clamp, amplify, or suppress the activation of the target features.
4. Generate 50 independent outputs per input sentence to establish statistical redundancy.
5. Measure whether the intervention causes systematic changes in the placement of temporal expressions in the generated translation.

A successful intervention (e.g., clamping a "Chinese-time-position" feature causes the model to shift temporal expressions to sentence-initial position) would constitute causal evidence that these SAE features encode word-order control signals.
