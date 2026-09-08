# elementautonumfoliosequentials
Per-folio counters for element auto-numbering: the highest sequential value
reached on this folio, so numbering survives a save/reload.

parent : [diagram](project_child_diagram)

attribute : none

## child elements
 * [elementunitfolioseq](project_diagram_elementautonumfoliosequentials_child_elementunitfolioseq)
 * [elementtenfolioseq](project_diagram_elementautonumfoliosequentials_child_elementtenfolioseq)
 * [elementhundredfolioseq](project_diagram_elementautonumfoliosequentials_child_elementhundredfolioseq)

Each of the three is written only if it holds anything, and the block as a whole
is omitted when all three are empty.

There is a parallel `<conductorautonumfoliosequentials>` block with the same
shape, holding `<conductorunitfolioseq>`, `<conductortenfolioseq>` and
`<conductorhundredfolioseq>`, for conductor numbering.

Written by `Diagram::toXml()`, `sources/diagram.cpp`.
