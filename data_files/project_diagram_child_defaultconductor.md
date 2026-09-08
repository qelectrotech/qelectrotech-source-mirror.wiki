# defaultconductor
The conductor properties a newly drawn conductor on this folio starts from.
Same attribute vocabulary as an individual
[conductor](project_diagram_child_conductors).

Example:
`<defaultconductor bicolor="false" condsize="1" displaytext="true" num="" type="multi" ... />`

parent : [diagram](project_child_diagram)

attribute :
 * type -- `multi`, `single` or `bus`
 * num, formula -- conductor text and the formula that generates it
 * displaytext, onetextperfolio -- whether and how often the text is drawn
 * numsize, condsize -- text size and conductor thickness
 * color, color2, bicolor, dash-size -- line appearance
 * text_color, horizrotatetext, vertirotatetext -- text appearance
 * horizontal-alignment, vertical-alignment
 * function, tension_protocol, conductor_color, conductor_section -- descriptive fields
 * cable, bus -- identifiers
 * ground, phase, neutral -- `true` / `false`, single-conductor markers

attribute : none of the above are required; QET writes the full set.

Written by `ConductorProperties::toXml()`, called from `Diagram::toXml()`,
`sources/diagram.cpp`.
