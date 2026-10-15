# elements
Container for every element placed on the sheet. Written only when the sheet
has at least one element.

Example:
`<elements><element x="140" y="90" type="..." uuid="{...}" /></elements>`

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * `<element>`, with attributes:
   * x, y, z -- position and stacking order
   * type -- path of the element in the collection
   * name -- display name
   * uuid -- unique id of this instance
   * orientation -- `0`..`3`, quarter turns
   * mirror -- `horizontal`, `vertical` or `both`, only on an element
     mirrored on the sheet (M / F). The mirror is about the element's own
     axes, before its rotation. Absent means not mirrored. Since
     [PR #1354](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1354)
   * prefix -- label prefix, e.g. `K`
   * freezeLabel -- `true` / `false`
 * each `<element>` in turn contains `<terminals>`, `<inputs>`,
   `<elementInformations>`, `<dynamic_texts>`, `<texts_groups>`, and where the
   element is embedded in the project, its full `<definition>`. Elements that
   are cross-referenced also carry `<links_uuids>`, and auto-numbered ones
   `<sequentialNumbers>`.

Elements are written in a stable sorted order so that saving twice produces
byte-identical files.

Written by `Diagram::toXml()`, `sources/diagram.cpp`.
