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

Order matters: parts are drawn in document order, so a later sibling paints over
an earlier one.

Every part may carry a `uuid` attribute, its permanent id within the symbol.
Terminals and dynamic texts have long had one. Since September 2026 the element
editor also writes one on every shape and fixed text when it saves, and paste
in the editor gives the copies new ids. Symbols without them load normally,
and older versions of QElectroTech ignore the attribute on shapes and texts.
