# dynamic_text
Text whose value can be taken from the element or the project rather than typed
in, and which the user can reposition on the folio. Compare the static
[text](elements_description_child_text).

Example:
`<dynamic_text x="-12" y="-11.5" z="3" text_width="-1" Halignment="AlignRight" Valignment="AlignTop" frame="false" rotation="0" text_from="ElementInfo" uuid="{8ec41ce2-...}" font="Liberation Sans,9,..."><text /><info_name>label</info_name></dynamic_text>`

parent : [description](elements_child_description)

attribute :
 * x, y, z -- position and stacking order
 * rotation -- degrees
 * font -- serialised `QFont`
 * uuid -- identifies this field, e.g. for text groups
 * frame -- `true` / `false`, draw a box around the text
 * text_width -- wrapping width; `-1` means no wrapping
 * keep_visual_rotation -- `true` / `false`
 * rotation_point_center -- `true` / `false`
 * text_from -- where the value comes from: `UserText`, `ElementInfo` or `CompositeText`
 * Halignment -- `AlignLeft`, `AlignRight` or `AlignHCenter`
 * Valignment -- `AlignTop`, `AlignBottom` or `AlignVCenter`

## child elements
 * `<text>` -- the literal text, as a text node (used when `text_from="UserText"`)
 * `<info_name>` -- which element information to display (when `text_from="ElementInfo"`)
 * `<composite_text>` -- the template string (when `text_from="CompositeText"`)
 * `<color>` -- `#rrggbb`; written **only** when the colour is not black

Written by `PartDynamicTextField::toXml()`,
`sources/editor/graphicspart/partdynamictextfield.cpp`.
