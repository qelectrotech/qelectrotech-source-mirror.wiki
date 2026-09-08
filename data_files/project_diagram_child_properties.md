# properties
Custom title-block fields for this folio: the user-defined variables a title
block template can display, over and above the fixed ones (author, title, date,
...) that live as attributes on [diagram](project_child_diagram) itself.

Example:
`<properties><property show="1" name="a-date">26/06/2015</property></properties>`

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * [property](project_diagram_properties_child_property)

Written only when at least one custom field exists, by
`TitleBlockProperties::toXml()`, `sources/titleblockproperties.cpp`.

Note the project itself has a separate top-level
[properties](project_child_properties) block. Same tag name, different parent.
