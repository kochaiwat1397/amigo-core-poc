import { fr, grid } from "@oai/artifact-tool";
import { blank, footerLight, headerLight, lightBox, pageLight, stackBars } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageLight(
      grid({ columns: [fr(1), fr(0.32)], rows: ["auto", fr(1), "auto"], width: "fill", height: "fill", columnGap: 18, rowGap: 14 }, [
        headerLight(
          "Where the platform creates value",
          "The first release targets executive decisions that are repeatable, cross-functional, and exposed to policy or risk conflict.",
          "Wave 1 proof objects",
        ),
        blank(),
        lightBox(
          "Representative impact areas",
          stackBars([
            { label: "Executive decision briefing", parts: [28, 26, 22, 24], total: 100 },
            { label: "Budget allocation", parts: [35, 25, 20, 20], total: 100 },
            { label: "Compliance exceptions", parts: [20, 22, 28, 30], total: 100 },
            { label: "Performance intervention", parts: [24, 24, 26, 26], total: 100 },
          ]),
          "white",
        ),
        lightBox(
          "What this means",
          "These use cases share the same core dependencies: retrieval, memory, approvals, traceability, autonomy governance, and runtime guardrails. That is why the platform should be built as a core plus use-case packs, not as disconnected copilots.",
          "peach",
        ),
        footerLight(2),
        blank(),
      ]),
    ),
  );
  return slide;
}
