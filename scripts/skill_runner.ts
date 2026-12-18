import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "218",
  "slug": "dat-chart-selection-truthful-viz",
  "title": "Selecting Honest Chart Types and Avoiding Misleading Axes",
  "description": "Recommends the most effective chart type for a given analytical comparison and audits existing charts for truncated axes, dual-axis distortion, aspect-ratio manipulation, and poor encoding.",
  "category": "Data Analytics & Spreadsheets",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Data Relationship",
      "detail": "What is being shown (trend over time, category ranking, distribution, part-to-whole, correlation)."
    },
    {
      "field": "Series & Cardinality",
      "detail": "Number of categories, series, and data points."
    },
    {
      "field": "Existing Chart (Optional)",
      "detail": "Description or image/spec of an existing chart to audit."
    },
    {
      "field": "Target Medium",
      "detail": "Executive slide, interactive BI dashboard, or written report."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Match Analytical Intent to Chart Type",
      "actions": [
        "Map intent: Time trend -> Line; Category ranking -> Sorted horizontal bar; Distribution -> Histogram/Boxplot/Beeswarm; Correlation -> Scatter; Part-to-whole (<=4 parts) -> Stacked bar.",
        "Replace 3D charts, radar charts, and >5-slice pie charts with high-precision linear encodings."
      ]
    },
    {
      "stepTitle": "Audit Axes, Scales, and Baselines",
      "actions": [
        "Verify all bar/area charts start at 0; if a line chart uses a non-zero baseline, add an explicit axis break or clear label.",
        "Eliminate dual y-axes where crossing lines create fake visual intersections; split into aligned vertical panels."
      ]
    },
    {
      "stepTitle": "Optimize Color, Labeling, and Hierarchy",
      "actions": [
        "Highlight only the focal series in accent color and mute comparison/baseline series in gray.",
        "Replace diagonal x-axis text by switching to horizontal bars or using clean date tick intervals."
      ]
    },
    {
      "stepTitle": "Write Action-Oriented Titles and Annotations",
      "actions": [
        "Craft a title stating the key insight and a subtitle specifying metric, unit, and date range.",
        "Annotate key inflection points (launches, outages, policy changes) directly on the chart."
      ]
    },
    {
      "stepTitle": "Verify Accessibility and Lie-Factor Integrity",
      "actions": [
        "Check color contrast and colorblind-safe palette compatibility (e.g., Viridis, Okabe-Ito, or blue/orange instead of red/green alone).",
        "Confirm visual area/length proportions match underlying numeric ratios (Lie Factor near 1.0)."
      ]
    }
  ],
  "rules": [
    "Lie Factor = (Size of effect shown in graphic) / (Size of effect in data); target Lie Factor = 1.0.",
    "Bar Chart Rule: bar_baseline MUST equal 0.",
    "Max Pie Slices <= 4 (otherwise use a sorted horizontal bar chart)."
  ],
  "pitfalls": [
    "Truncating a bar chart y-axis at 90% to make a 2% difference look like a 300% jump.",
    "Using rainbow palettes for sequential numeric data instead of a perceptually uniform single-hue gradient.",
    "Plotting cumulative totals to make flat or declining weekly activity look like continuous growth."
  ],
  "checklist": [
    "Recommended chart type and layout specification with rationale.",
    "Axis, scale, and Lie-Factor audit results (passing or specific fixes).",
    "Insight-driven title, subtitle, and annotation copy.",
    "Color and accessibility check (legible labels, colorblind-safe palette)."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
