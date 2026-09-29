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
   * x, y -- the conductor's own position
   * userx, usery -- the label's position, written only when the label has
     been moved by hand
   * rotation -- the label's rotation, written only when it has been rotated
     by hand
   * freezeLabel -- `true` / `false`

   A conductor whose route was shaped by hand also has one `<segment>` child
   per segment, in order from the first terminal:
   * orientation -- `horizontal` or `vertical`
   * length -- signed length in pixels; negative goes left or up

   On load the lengths must add up to the distance between the two terminals
   (within one pixel), or the stored route is discarded and the conductor is
   routed automatically. A conductor with no `<segment>` children is routed
   automatically.

> **Status: pending.** The next paragraph describes
> [PR #1161](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1161),
> not yet merged. This notice will come out once it merges.

Every number above must be finite. `nan`, `inf` and `-inf` parse as numbers,
so QElectroTech checks for them: a non-finite segment length is ignored (so
the route no longer adds up and is routed automatically), a non-finite `x` or
`y` is read as 0, and a non-finite `userx`, `usery` or `rotation` is ignored
as if the label had never been moved or rotated.

Conductors are written in a stable sorted order derived from both endpoints, so
that saving twice produces byte-identical files.

Written by `Conductor::toXml()`, called from `Diagram::toXml()`.
