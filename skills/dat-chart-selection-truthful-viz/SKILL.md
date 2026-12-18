---
name: dat-chart-selection-truthful-viz
description: >-
  Use when: Choosing the right visualization for comparison, trend, distribution, composition, or correlation data. Recommends the most effective chart type for a given analytical comparison and audits existing charts for truncated axes, dual-axis distortion, aspect-ratio manipulation, and poor encoding. Produces: Recommended chart type and layout specification with rationale. | Kích hoạt khi cần: Chọn loại biểu đồ trung thực và tránh bóp méo trục tọa độ - Đề xuất loại biểu đồ phù hợp nhất cho từng mục tiêu so sánh và kiểm toán biểu đồ hiện có nhằm loại bỏ lỗi cắt trục, méo hai trục tung, sai tỷ lệ khung hình và mã hóa kém..
---

# Selecting Honest Chart Types and Avoiding Misleading Axes (Chọn loại biểu đồ trung thực và tránh bóp méo trục tọa độ)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Data Analytics & Spreadsheets | **Repository:** `vbc-official/dat-chart-selection-truthful-viz`
> **VI Summary:** Đề xuất loại biểu đồ phù hợp nhất cho từng mục tiêu so sánh và kiểm toán biểu đồ hiện có nhằm loại bỏ lỗi cắt trục, méo hai trục tung, sai tỷ lệ khung hình và mã hóa kém.

## 1. When to Use / Khi nào kích hoạt
- Choosing the right visualization for comparison, trend, distribution, composition, or correlation data.
- Reviewing slide decks, reports, or BI dashboards to ensure charts do not exaggerate or distort findings.
- Improving readability of cluttered multi-series, pie, or dual-axis charts.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Bar charts encode magnitude by length and MUST start at zero; line charts encode slope/change and may zoom the y-axis when clearly labeled.
- Avoid dual y-axes with arbitrary scales; use indexed growth (Base = 100) or small-multiple stacked panels instead.
- Direct data labeling and clear takeaway titles ('Support tickets fell 22% after rollout') beat generic titles ('Support Tickets Over Time').

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Data Relationship** | What is being shown (trend over time, category ranking, distribution, part-to-whole, correlation). |
| **Series & Cardinality** | Number of categories, series, and data points. |
| **Existing Chart (Optional)** | Description or image/spec of an existing chart to audit. |
| **Target Medium** | Executive slide, interactive BI dashboard, or written report. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Match Analytical Intent to Chart Type
  - Map intent: Time trend -> Line; Category ranking -> Sorted horizontal bar; Distribution -> Histogram/Boxplot/Beeswarm; Correlation -> Scatter; Part-to-whole (<=4 parts) -> Stacked bar.
  - Replace 3D charts, radar charts, and >5-slice pie charts with high-precision linear encodings.

### Step 2: Audit Axes, Scales, and Baselines
  - Verify all bar/area charts start at 0; if a line chart uses a non-zero baseline, add an explicit axis break or clear label.
  - Eliminate dual y-axes where crossing lines create fake visual intersections; split into aligned vertical panels.

### Step 3: Optimize Color, Labeling, and Hierarchy
  - Highlight only the focal series in accent color and mute comparison/baseline series in gray.
  - Replace diagonal x-axis text by switching to horizontal bars or using clean date tick intervals.

### Step 4: Write Action-Oriented Titles and Annotations
  - Craft a title stating the key insight and a subtitle specifying metric, unit, and date range.
  - Annotate key inflection points (launches, outages, policy changes) directly on the chart.

### Step 5: Verify Accessibility and Lie-Factor Integrity
  - Check color contrast and colorblind-safe palette compatibility (e.g., Viridis, Okabe-Ito, or blue/orange instead of red/green alone).
  - Confirm visual area/length proportions match underlying numeric ratios (Lie Factor near 1.0).

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Lie Factor = (Size of effect shown in graphic) / (Size of effect in data); target Lie Factor = 1.0.
- Bar Chart Rule: bar_baseline MUST equal 0.
- Max Pie Slices <= 4 (otherwise use a sorted horizontal bar chart).

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Truncating a bar chart y-axis at 90% to make a 2% difference look like a 300% jump.
- [!] Using rainbow palettes for sequential numeric data instead of a perceptually uniform single-hue gradient.
- [!] Plotting cumulative totals to make flat or declining weekly activity look like continuous growth.

### Verification Checklist
- [ ] Recommended chart type and layout specification with rationale.
- [ ] Axis, scale, and Lie-Factor audit results (passing or specific fixes).
- [ ] Insight-driven title, subtitle, and annotation copy.
- [ ] Color and accessibility check (legible labels, colorblind-safe palette).
