# Statistical Testing and Visualization Methodology

This document details the statistical testing and visualization procedures used to compare the semantic tag distributions and sequential behaviors between the ToRCH and CROWN corpora.

## Statistical Testing

The statistical testing framework evaluates the significance and magnitude of deviations between the two corpora across semantic tags. For each common tag, the system computes differences in both occurrence frequency and relative sentence position.

### Frequency and Position Metrics
The analysis records the raw occurrence counts and maps normalized frequencies per $10,000$ tokens for each tag (calculated directly as $\frac{\text{Count}}{\text{Total Tokens}} \times 10,000$). The system computes the mean relative position of each tag within the sentence, strictly bounded between $0$ and $1$, along with the absolute positional difference between the two corpora.

### Hypothesis Testing and Distributional Distances
Several statistical metrics quantify the divergence between the ToRCH and CROWN datasets:

1. **Log-Likelihood Ratio (G-Test):** This test evaluates if the relative frequency distributions of a tag differ significantly between the two corpora. It constructs expected frequencies from a $2 \times 2$ contingency table and calculates a test statistic to yield a p-value via a Chi-square distribution specifying $1$ degree of freedom.
2. **Kolmogorov-Smirnov (KS) Test:** A two-sample test measuring the maximum absolute difference between the empirical cumulative distribution functions of the tag's relative positions.
3. **Mann-Whitney U Test:** A two-sided non-parametric test assessing whether the relative positions of a tag in one corpus are stochastically greater or smaller than those in the other corpus. 
4. **Jensen-Shannon Divergence (JSD):** This metric computes a symmetric and smoothed adaptation of the Kullback-Leibler (KL) divergence using base-2 logarithms. The continuous positional space $[0, 1]$ is discretized into exactly $20$ equal bins. The divergence measures the similarity between the resulting discrete probability distributions.
5. **Wasserstein Distance:** This distance metric calculates the minimum geometric cost required to transform the positional probability distribution of one corpus into the other.

## Visualization Process

The visualization pipeline illustrates positional distributions and sequential relationships of semantic tags. The pipeline strictly excludes data that fails predefined threshold criteria.

### Filtering Criteria
Before generating relational visualizations (Heatmaps and Node Network Graphs), the underlying sequence data undergoes a unified two-step filtering protocol:
1. The tag must possess an entry in the pre-calculated contrastive analysis registry.
2. The maximum frequency of the tag across both corpora combined must strictly meet or exceed the $75^\text{th}$ percentile distribution threshold.

### Histogram and Probability Density (Selected Grids)
The system graphs the relative position of tags within sentences using overlaid histograms and probability density curves. To facilitate direct observation, the system configures a set of defined tags into two separate $2 \times 4$ composite grid figures ($10 \times 5$ inches each).

1. **Histogram Configuration:** The relative positions $[0, 1]$ are segregated into $50$ uniform bins to compute data density. Bars are rendered sequentially with an opacity multiplier of $0.4$ and a structural outline linewidth of $0.5$.
2. **KDE Configuration:** Gaussian Kernel Density Estimation (KDE) overlays the histogram elements. The KDE evaluates $200$ equidistant points spanning the interval $[0, 1]$ to trace a continuous density curve, rendered heavily with a linewidth of $2.5$ and an opacity of $0.8$.
3. **Color Coding:** The ToRCH corpus is strictly designated with a blue hex metric (`#1f77b4`), and the CROWN corpus is uniformly represented in an orange hex metric (`#ff7f0e`).

### Heatmap
Heatmaps display the transition matrix probabilities between contiguous semantic tags within sequences. 

The matrix cells denote conditional probabilities $P(\text{Target} | \text{Source})$ calculated across the filtered sequences. 

1. **Color Mapping:** The visualization relies upon a custom $256$-tier sequential colormap interpolated from exactly five distinct hex values (`#f4f7d5`, `#c1c989`, `#81986a`, `#4a5842`, `#1a2118`), ascending linearly from pale yellow-green to deep black-green.
2. **Scale Calibration:** Both corpora matrices share an identical absolute continuous probability scale. The minimum parameter (`vmin`) aligns directly with the lowest strictly non-zero probability found across either corpus, and the maximum parameter (`vmax`) aligns to the highest absolute probability observed.
3. **Masking and Styling:** Zero-probability entries ($\le 0.0$) parse dynamically as undefined data points (`NaN`) and thus adopt a transparent mask displaying a white baseline background. Visual grid matrices utilize a `lightgray` tint featuring a $0.5$ dimensional linewidth.

### Node Network Graph
Directed geometric graphs model the sequential interaction dynamics occurring among high-frequency semantic tags. 

1. **Algorithm and Layout:** A designated spring layout engine controls structural spatial arrangement, initialized explicitly with a predetermined random mapping seed ($42$), capping at $250$ calculation iterations, and utilizing a spatial structural constant ($k=0.5$). 
2. **Node Attributes:** 
   - **Size:** Node geometric surface areas scale linearly with their respective relative corpus frequencies mapped against a global maximum frequency benchmark. The size formula calculates the area strictly as $150 + (\frac{\text{Frequency}}{\text{Global Max}}) \times 3000$.
   - **Visuals:** Nodes carry an opacity of $0.9$ with grey, $1$-point border geometry strokes. Node identifying labels utilize a $15$-point Times New Roman font standard. Background colors index an explicitly assigned $12$-color delicate pastel categorical palette.
3. **Edge Attributes:** 
   - **Exclusion Threshold:** Unlike heatmaps, the system plots directed edge lines exclusively for transitions manifesting a substantial conditional probability $P(\text{Target} | \text{Source}) \ge 0.1$.
   - **Thickness Geometry:** Total designated physical weight defines as the numeric conditional probability inflated by a factor of $8$. Edge tail width directly corresponds to this structural weight factor. Edge head width and length coordinate geometrically to the strict formula constraint $3 + (\text{Weight} \times 1.5)$.
   - **Curvature Design:** Standard asymmetric routing connections curve longitudinally off-center mapped with a defined radial curvature constraint of $0.15$.
   - **Self-Loops:** Transitions mapped targeting the identical source origin node elevate on an isolated elliptical arch structure. They lock exactly between designated absolute circular origin coordinates ($115^\circ$) and termination coordinates ($65^\circ$) mapping a severe negative radius (`rad=-3.0`). This arch separates entirely from the inner geometry utilizing a precise linear expansion offset buffer defined dynamically as $(5.5 \times \text{Weight}) + 7.0$ layout points.
