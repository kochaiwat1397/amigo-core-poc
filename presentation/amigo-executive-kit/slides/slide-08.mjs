import { fr, grid } from "@oai/artifact-tool";
import { footerLight, headerLight, lightBox, pageLight } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageLight(
      grid({ columns: [fr(1)], rows: ["auto", fr(1), "auto"], width: "fill", height: "fill", rowGap: 14 }, [
        headerLight(
          "What should be built first?",
          "The first release should prove the shared core, then expand use-case coverage in waves.",
          "Roadmap",
        ),
        grid({ columns: [fr(1), fr(1), fr(1)], width: "fill", height: "fill", columnGap: 16 }, [
          lightBox("Phase 1", "Core foundation: retrieval, skill registry, LangGraph runtime, LiteLLM routing, approvals, ledger.", "white"),
          lightBox("Phase 2", "Wave 1 use cases: executive briefing, budget allocation, compliance exceptions, performance intervention.", "blue"),
          lightBox("Phase 3", "Scale the same core to HR, ESG, Risk, Procurement, and Strategy with stronger portability and autonomy controls.", "peach"),
        ]),
        footerLight(8),
      ]),
    ),
  );
  return slide;
}
