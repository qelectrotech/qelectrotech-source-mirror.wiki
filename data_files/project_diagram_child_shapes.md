# shapes
Container for free drawing on the sheet -- lines, rectangles, ellipses and
polygons drawn directly on the diagram rather than belonging to an element.

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * `<shape>`, with attributes:
   * uuid -- the shape's permanent id
   * type -- `Line`, `Rectangle`, `Ellipse` or `Polygon`
   * x1, y1, x2, y2 -- defining points
   * rx, ry -- corner radii, for rectangles
   * closed -- for polygons
   * z -- stacking order
   * is_movable -- `1` / `0`
 * inside an `Ellipse` shape that is cut down to an arc, an `<arc>` child:
   * startAngle -- where the arc starts, in degrees, anticlockwise from three o'clock
   * spanAngle -- how far it runs; negative runs clockwise
   * closure -- `chord` or `pie` when the arc is closed; absent when it is open

   A whole ellipse has no `<arc>` child. See [Arcs and curved wires](drawing_arcs).

These are diagram shapes and are **not** the same as the element drawing
primitives documented under [description](elements_child_description), even
though they draw similar figures.

Written only when the sheet has at least one shape, by `Diagram::toXml()`.
