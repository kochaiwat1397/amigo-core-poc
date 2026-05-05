import { fr, grid, text } from "@oai/artifact-tool";
import { darkBox, footerDark, headerDark, laneCard, pageDark, thinRule } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageDark(
      grid({ columns: [fr(1)], rows: ["auto", "auto", fr(1), "auto"], width: "fill", height: "fill", rowGap: 14 }, [
        headerDark(
          "What is the platform, and what are the most important building blocks?",
          "AmIgo V2 is a shared decision core with domain use-case packs assembled on top.",
          "Platform definition",
        ),
        thinRule(true),
        grid({ columns: [fr(1), fr(1), fr(1), fr(1)], width: "fill", height: "fill", columnGap: 12 }, [
          laneCard("Core platform", ["Data and retrieval core", "Institutional memory", "Conflict resolution", "Approvals and ledger"], true),
          laneCard("Shared skills", ["Context retrieval", "Evidence summarization", "Option comparison", "Decision memo generation"], true),
          laneCard("Domain packs", ["Finance", "HR", "Compliance", "ESG, Risk, Strategy, Procurement, BU"], true),
          darkBox("Platform formula", text("Core Platform + Shared Skills + Domain Use-Case Packs", { style: { fontSize: 22, typeface: "Georgia", color: "#FFFFFF", bold: true, lineSpacing: 1.15 }, width: "fill" })),
        ]),
        footerDark(3),
      ]),
    ),
  );
  return slide;
}
