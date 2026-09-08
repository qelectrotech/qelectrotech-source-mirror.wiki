# conductors
Container for every conductor (wire) on the folio. Written only when the folio
has at least one conductor.

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * `<conductor>`. Besides the full appearance vocabulary shared with
   [defaultconductor](project_diagram_child_defaultconductor), each one records
   what it connects:
   * element1, element2 -- uuids of the two elements
   * terminal1, terminal2 -- the terminals joined
   * terminalname1, terminalname2 -- their names
   * element1_name, element2_name, element1_label, element2_label -- cached labels
   * x, y, userx, usery, rotation -- geometry of the conductor text
   * freezeLabel -- `true` / `false`

Conductors are written in a stable sorted order derived from both endpoints, so
that saving twice produces byte-identical files.

Written by `Conductor::toXml()`, called from `Diagram::toXml()`.
