import { fr, grid, text } from "@oai/artifact-tool";
import { darkBox, footerDark, headerDark, pageDark, thinRule } from "./theme.mjs";

export default function addSlide(presentation) {
  const slide = presentation.slides.add({});
  slide.compose(
    pageDark(
      grid({ columns: [fr(1)], rows: ["auto", "auto", fr(1), "auto"], width: "fill", height: "fill", rowGap: 14 }, [
        headerDark(
          "How the platform stays traceable and governable",
          "The formal hierarchy lets business, product, engineering, and governance teams read the same model.",
          "Formal hierarchy",
        ),
        thinRule(true),
        grid({ columns: [fr(1), fr(1), fr(1), fr(1), fr(1)], width: "fill", height: "fill", columnGap: 10 }, [
          darkBox("Platform", "AmIgo V2 as the enterprise-wide decision core"),
          darkBox("Domain", "Finance, HR, Compliance, ESG, Risk, Strategy, Procurement, BU performance"),
          darkBox("Capability", "Core capabilities plus use-case capabilities"),
          darkBox("Execution chain", "Agent -> Skill -> Tool Interface -> Knowledge Source"),
          darkBox("Extended trace", "Output -> Approval -> Outcome", "#E9B394"),
        ]),
        footerDark(5),
      ]),
    ),
  );
  return slide;
}
