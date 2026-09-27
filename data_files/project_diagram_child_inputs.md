# inputs
Container for free-standing text on the folio -- text not attached to any
element. In the code these are *independent texts*.

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * `<input>`, with attributes:
   * uuid -- the text's permanent id
   * x, y -- position
   * text -- the string
   * font -- serialised `QFont`
   * size -- legacy text size, kept for older files
   * rotation, userrotation, rotate -- rotation and whether the user set it
   * userx, usery -- user-moved offset
   * tagg -- free-form tag

Written only when the folio has at least one such text, by `Diagram::toXml()`.

Note: `<inputs>` also appears **inside** each `<element>`, where it holds that
element's own texts. Same tag, different parent.
