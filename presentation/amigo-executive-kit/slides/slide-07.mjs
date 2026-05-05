import { fr, grid } from "@oai/artifact-tool";
import { darkBox, footerDark, headerDark, laneCard, pageDark, thinRule } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageDark(
      grid({ columns: [fr(1)], rows: ["auto", "auto", fr(1), "auto"], width: "fill", height: "fill", rowGap: 14 }, [
        headerDark(
          "What should leaders consider when personal AI becomes widespread?",
          "Personal AI should remain a productivity edge. AmIgo should remain the system of decision.",
          "Personal AI integration",
        ),
        thinRule(true),
        grid({ columns: [fr(1), fr(1), fr(0.72)], width: "fill", height: "fill", columnGap: 12 }, [
          laneCard("Benefits", [
            "BU teams can use personal AI tools for memo drafting, analysis, and preparation.",
            "Faster local throughput reduces coordination delay before formal case intake.",
            "AmIgo can receive those outputs as governed decision cases."
          ], true),
          laneCard("Operating boundary", [
            "Productivity-grade work may stay in personal AI tools.",
            "Decision-grade work must enter AmIgo for policy, memory, approvals, and traceability.",
            "Budget, people, compliance, vendor, ESG, and strategy decisions belong in AmIgo."
          ], true),
          darkBox("Risk if unmanaged", "Local speed without enterprise governance produces fragmented logic, hidden approvals, weak precedent reuse, and poor accountability.", "#E9B394"),
        ]),
        footerDark(7),
      ]),
    ),
  );
  return slide;
}
