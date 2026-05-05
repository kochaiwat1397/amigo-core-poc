import { fr, grid } from "@oai/artifact-tool";
import { blank, footerLight, headerLight, lightBox, pageLight } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageLight(
      grid({ columns: [fr(1), fr(1)], rows: ["auto", fr(1), "auto"], width: "fill", height: "fill", columnGap: 16, rowGap: 14 }, [
        headerLight(
          "How the operating model works",
          "Every use case calls the same core before domain-specific reasoning is applied.",
          "Core + use-case structure",
        ),
        blank(),
        lightBox("Shared core", "Identity and access, case intake, retrieval, institutional memory, conflict resolution, model routing, approvals, runtime guardrails, and execution ledger.", "blue"),
        lightBox("Use-case packs", "Executive briefing, budget allocation, compliance exceptions, performance intervention, then expansion to HR, ESG, Risk, Procurement, and Strategy."),
        footerLight(4),
        blank(),
      ]),
    ),
  );
  return slide;
}
