import { fixed, fr, grid, panel, shape, text } from "@oai/artifact-tool";

export const colors = {
  navy: "#0A2233",
  navy2: "#0F2E45",
  ink: "#1A2430",
  muted: "#6B7785",
  line: "#D9DEE3",
  paper: "#FBFBF8",
  white: "#FFFFFF",
  blue: "#19A0E5",
  blueSoft: "#D8EFFB",
  blueMid: "#65C6F3",
  cyan: "#49BCE8",
  peach: "#E9B394",
  peachSoft: "#F6E3D8",
  graySoft: "#F0F3F5",
};

export const fonts = {
  headline: "Georgia",
  body: "Arial",
  mono: "Aptos Mono",
};

export function pageLight(child) {
  return panel({ fill: colors.paper, width: "fill", height: "fill", padding: 26 }, child);
}

export function pageDark(child) {
  return panel({ fill: colors.navy, width: "fill", height: "fill", padding: 26 }, child);
}

export function headerLight(title, subtitle = "", chapter = "AmIgo V2") {
  return grid({ columns: [fr(1)], rows: ["auto", "auto", "auto"], width: "fill", rowGap: 8 }, [
    text(chapter, { style: { fontSize: 10, typeface: fonts.body, color: colors.blue, bold: true }, width: "fill" }),
    text(title, { style: { fontSize: 24, typeface: fonts.headline, color: colors.ink, bold: true, lineSpacing: 1.08 }, width: "fill" }),
    subtitle
      ? text(subtitle, { style: { fontSize: 11, typeface: fonts.body, color: colors.muted, lineSpacing: 1.25 }, width: "fill" })
      : shape({ width: "fill", height: 1, fill: colors.line }),
  ].filter(Boolean));
}

export function headerDark(title, subtitle = "", chapter = "AmIgo V2") {
  return grid({ columns: [fr(1)], rows: ["auto", "auto", "auto"], width: "fill", rowGap: 8 }, [
    text(chapter, { style: { fontSize: 10, typeface: fonts.body, color: colors.blueMid, bold: true }, width: "fill" }),
    text(title, { style: { fontSize: 24, typeface: fonts.headline, color: colors.white, bold: true, lineSpacing: 1.08 }, width: "fill" }),
    subtitle
      ? text(subtitle, { style: { fontSize: 11, typeface: fonts.body, color: "#D1DCE5", lineSpacing: 1.25 }, width: "fill" })
      : shape({ width: "fill", height: 1, fill: "#335067" }),
  ].filter(Boolean));
}

export function footerLight(page) {
  return grid({ columns: [fr(1), "auto"], width: "fill", columnGap: 8 }, [
    text("AmIgo platform concept and architecture", { style: { fontSize: 9, typeface: fonts.body, color: colors.muted }, width: "fill" }),
    text(String(page).padStart(2, "0"), { style: { fontSize: 9, typeface: fonts.body, color: colors.muted }, width: 20 }),
  ]);
}

export function footerDark(page) {
  return grid({ columns: [fr(1), "auto"], width: "fill", columnGap: 8 }, [
    text("AmIgo platform concept and architecture", { style: { fontSize: 9, typeface: fonts.body, color: "#AAC0CF" }, width: "fill" }),
    text(String(page).padStart(2, "0"), { style: { fontSize: 9, typeface: fonts.body, color: "#AAC0CF" }, width: 20 }),
  ]);
}

export function thinRule(dark = false) {
  return shape({ width: "fill", height: 1, fill: dark ? "#335067" : colors.line });
}

export function lightBox(title, body, tone = "white") {
  const fill = tone === "blue" ? colors.blueSoft : tone === "peach" ? colors.peachSoft : colors.white;
  return panel(
    { fill, borderRadius: 6, width: "fill", height: "fill", padding: 14 },
    grid({ columns: [fr(1)], rows: ["auto", "auto"], width: "fill", rowGap: 8 }, [
      text(title, { style: { fontSize: 12, typeface: fonts.body, color: colors.ink, bold: true }, width: "fill" }),
      typeof body === "string"
        ? text(body, { style: { fontSize: 11, typeface: fonts.body, color: colors.muted, lineSpacing: 1.25 }, width: "fill" })
        : body,
    ]),
  );
}

export function darkBox(title, body, accent = colors.blueMid) {
  return panel(
    { fill: colors.navy2, borderRadius: 6, width: "fill", height: "fill", padding: 14 },
    grid({ columns: [fr(1)], rows: ["auto", "auto"], width: "fill", rowGap: 8 }, [
      text(title, { style: { fontSize: 12, typeface: fonts.body, color: accent, bold: true }, width: "fill" }),
      typeof body === "string"
        ? text(body, { style: { fontSize: 11, typeface: fonts.body, color: colors.white, lineSpacing: 1.25 }, width: "fill" })
        : body,
    ]),
  );
}

export function metricRail(items) {
  return panel(
    { fill: colors.navy, width: "fill", height: "fill", padding: 16 },
    grid({ columns: [fr(1)], rows: items.map(() => "auto"), width: "fill", rowGap: 16 }, items.map((item) =>
      grid({ columns: [fr(1)], rows: ["auto", "auto"], width: "fill", rowGap: 4 }, [
        text(item.value, { style: { fontSize: 28, typeface: fonts.headline, color: colors.blueMid, bold: true }, width: "fill" }),
        text(item.label, { style: { fontSize: 11, typeface: fonts.body, color: colors.white, lineSpacing: 1.2 }, width: "fill" }),
      ]),
    )),
  );
}

export function bulletText(items, dark = false) {
  return grid({ columns: [fr(1)], rows: items.map(() => "auto"), width: "fill", rowGap: 8 }, items.map((item) =>
    grid({ columns: [fixed(14), fr(1)], width: "fill", columnGap: 8 }, [
      text("•", { style: { fontSize: 14, typeface: fonts.body, color: dark ? colors.blueMid : colors.blue, bold: true } }),
      text(item, { style: { fontSize: 11, typeface: fonts.body, color: dark ? colors.white : colors.ink, lineSpacing: 1.25 }, width: "fill" }),
    ]),
  ));
}

export function stackBars(rows) {
  return grid({ columns: [fr(1)], rows: rows.map(() => "auto"), width: "fill", rowGap: 10 }, rows.map((row) =>
    grid({ columns: [fixed(150), fr(1), fixed(24)], width: "fill", columnGap: 10, alignItems: "center" }, [
      text(row.label, { style: { fontSize: 10, typeface: fonts.body, color: colors.ink }, width: "fill" }),
      panel(
        { fill: colors.graySoft, width: "fill", height: 18, padding: 0 },
        grid({ columns: row.parts.map((p) => fr(p)), width: "fill", height: "fill", columnGap: 1 }, row.parts.map((p, idx) =>
          panel({ fill: idx % 2 === 0 ? colors.blue : colors.blueMid, width: "fill", height: "fill" }),
        )),
      ),
      text(String(row.total), { style: { fontSize: 10, typeface: fonts.body, color: colors.muted }, width: 24 }),
    ]),
  ));
}

export function laneCard(title, points, dark = false) {
  return dark ? darkBox(title, bulletText(points, true)) : lightBox(title, bulletText(points, false));
}

export function blank() {
  return panel({ width: "fill", height: "fill", padding: 0 }, text("", { style: { fontSize: 1, typeface: fonts.body, color: colors.paper } }));
}
