import { fr, grid } from "@oai/artifact-tool";
import { blank, footerLight, headerLight, lightBox, metricRail, pageLight } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageLight(
      grid({ columns: [fr(1), fr(0.28)], rows: ["auto", "auto", fr(1), "auto"], width: "fill", height: "fill", columnGap: 20, rowGap: 12 }, [
        headerLight(
          "Why should leaders pay attention?",
          "AmIgo V2 is designed as a decision intelligence core for corporate HQ and BU leadership.",
          "Executive overview",
        ),
        metricRail([
          { value: "4", label: "Wave 1 use cases with direct C-level and BU-head relevance" },
          { value: "3", label: "Memory tiers: execution cache, institutional memory, graph-like store" },
          { value: "L0-L2", label: "Initial autonomy range with explicit approval boundaries" },
        ]),
        lightBox(
          "What AmIgo changes",
          "It turns fragmented AI-assisted work into governed, reusable, enterprise decisions with policy controls, conflict resolution, and institutional memory.",
          "blue",
        ),
        blank(),
        lightBox(
          "Leadership problem today",
          "Personal AI improves local productivity, but executive decisions still break across Finance, HR, Compliance, ESG, Risk, and BU logic. AmIgo provides the missing system of decision.",
        ),
        blank(),
        footerLight(1),
        blank(),
      ].filter(Boolean)),
    ),
  );
  return slide;
}
