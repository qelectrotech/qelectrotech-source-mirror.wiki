# description
Holds the drawing itself: every graphic primitive that makes up the element,
plus its connection points.

Example:
`<description>`

parent : [definition](elements_XML)

attribute : none

## child elements

Shapes -- all of these also carry the shared `style` and `antialias`
attributes described on each page:

 * [line](elements_description_child_line)
 * [polygon](elements_description_child_polygon)
 * [rect](elements_description_child_rectangle) -- the tag is `rect`
 * [ellipse / circle](elements_description_child_ellipse) -- a square ellipse is written as `<circle>`
 * [arc](elements_description_child_arc)

Text:

 * [text](elements_description_child_text) -- fixed text
 * [dynamic_text](elements_description_child_dynamic_text) -- text taken from the element or project

Connections:

 * [terminal](elements_description_child_terminal) -- where conductors attach

Other:

 * [image](elements_description_child_image) -- a picture stored in the symbol
 * [plc_table](elements_description_child_plc_table) -- where a PLC master draws its I/O table
 * `input` -- the text field of very old symbols. Still read, and turned into a
   `dynamic_text`; never written.

Any other tag is skipped, so a symbol carrying a part from a newer version
still opens. A part with a coordinate that is `nan` or `inf` is skipped too.

Order matters: parts are drawn in document order, so a later sibling paints over
an earlier one.

Every part may carry a `uuid` attribute, its permanent id within the symbol.
Terminals and dynamic texts have long had one. Since September 2026 the element
editor also writes one on every shape and fixed text when it saves, and paste
in the editor gives the copies new ids. Symbols without them load normally,
and older versions of QElectroTech ignore the attribute on shapes and texts.

## style

Every shape (`line`, `rect`, `ellipse`/`circle`, `polygon`, `arc`, and
`plc_table`) carries a `style` attribute and an `antialias` attribute
(`true`/`false`). The style is a CSS-like string, always written in this
order:

`line-style:normal;line-weight:normal;filling:none;color:black`

| Property | Values |
|---|---|
| `line-style` | `normal`, `dashed`, `dotted`, `dashdotted` |
| `line-weight` | `none`, `thin`, `normal`, `hight`, `eleve` (the last two are the two heaviest; historical spellings, not typos) |
| `filling` | `none`, a colour name below, or a hatching: `hor`, `ver`, `bdiag`, `fdiag` |
| `color` | a colour name below, or `none` |

Colour names: `white`, `black`, `green`, `red`, `blue`, `gray`, `brun` (brown),
`yellow`, `cyan`, `magenta`, `lightgray`, `orange`, `purple`, and the HTML
colours written as `HTML` + group + name, for example `HTMLRedCrimson`,
`HTMLBlueNavy`, `HTMLGreenForestGreen`, `HTMLGrayDarkSlateGray`. The groups are
Pink, Red, Orange, Yellow, Brown, Green, Cyan, Blue, Purple, White and Gray;
the full list is the `color_map` in `CustomElementGraphicPart::stylesToXml()`,
`sources/editor/graphicspart/customelementgraphicpart.cpp`.

Texts (`text`, `dynamic_text`) and `image` have no `style`; a text's colour is
its own `color` attribute.

