# property
One custom title-block variable.

Example:
`<property show="1" name="a-date">26/06/2015</property>`

parent : [properties](project_diagram_child_properties)

attribute :
 * name -- the variable's key, as referenced from a title block template
 * show -- `1` / `0`, whether the field is displayed

The value is the element's **text node**, not an attribute. It is written
trimmed, and may be empty.

Written by `DiagramContext::toXml()`, `sources/diagramcontext.cpp`.
