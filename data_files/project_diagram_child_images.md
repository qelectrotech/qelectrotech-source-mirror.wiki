# images
Container for bitmap images dropped onto the folio.

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * `<image>`, with attributes:
   * x, y, z -- position and stacking order
   * size -- scale factor
   * rotation -- degrees
   * is_movable -- `true` / `false`

The image data itself is stored base64-encoded as the text node of the
`<image>` element, so a project file stays self-contained.

Written only when the folio has at least one image, by `Diagram::toXml()`.
