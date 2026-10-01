# images
Container for bitmap images dropped onto the sheet.

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * `<image>`, with attributes:
   * uuid -- the picture's permanent id
   * x, y, z -- position and stacking order
   * size -- scale factor
   * rotation -- degrees
   * is_movable -- `1` / `0`
   * label -- caption drawn under the picture; written only when set

The image data itself is stored as PNG, base64-encoded, as the first text node
of the `<image>` element, so a project file stays self-contained.

Optional children, each written only when it carries something:
   * `<transform>` -- rotation, skewX, skewY, scaleX, scaleY, pivotX, pivotY
   * `<transparent_colors>` -- one `<color r g b tolerance>` per keyed colour
   * `<crop>` -- x, y, w, h of the kept region
   * `<image_base>` -- the untouched original, PNG base64, when cropped or keyed

See **[Pictures on a sheet](pictures)** for what each does.

Written only when the sheet has at least one image, by `Diagram::toXml()`.
