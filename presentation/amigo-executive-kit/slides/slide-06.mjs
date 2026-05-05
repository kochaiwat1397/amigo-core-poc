import { fr, grid } from "@oai/artifact-tool";
import { blank, footerLight, headerLight, lightBox, metricRail, pageLight } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageLight(
      grid({ columns: [fr(1), fr(0.32)], rows: ["auto", fr(1), "auto"], width: "fill", height: "fill", columnGap: 18, rowGap: 14 }, [
        headerLight(
          "Architecture and governance",
          "Databricks-first, open-source-first, and portable by design, with memory and runtime governance built in.",
          "Technical platform view",
        ),
        blank(),
        grid({ columns: [fr(1), fr(1)], rows: ["auto", "auto"], width: "fill", height: "fill", columnGap: 14, rowGap: 14 }, [
          lightBox("Enterprise data backbone", "Databricks warehouse, governed tables, semantic context, and permission-aware retrieval.", "white"),
          lightBox("Model and agent runtime", "LangGraph orchestration, LiteLLM model routing, Databricks endpoints and Azure Foundry support.", "blue"),
          lightBox("Memory architecture", "Execution cache + long-term institutional memory + graph-like relationship memory.", "peach"),
          lightBox("Workflow and policy", "OPA policy checks, approval workflow, kill-switch controls, execution ledger, and portability boundaries.", "white"),
        ]),
        metricRail([
          { value: "3", label: "Memory layers designed for context, precedent, and relationship logic" },
          { value: "2", label: "Primary model backends in scope: Databricks and Azure Foundry" },
          { value: "1", label: "System of decision that absorbs personal AI into governed workflows" },
        ]),
        footerLight(6),
        blank(),
      ]),
    ),
  );
  return slide;
}
