# elementunitfolioseq
The units counter for element auto-numbering on this sheet.

parent : [elementautonumfoliosequentials](project_diagram_child_elementautonumfoliosequentials)

attribute : none

## child elements
 * `<unitfolioseq>`, one per auto-numbering scheme, with attributes:
   * title -- the name of the numbering scheme these values belong to
   * sequf_1, sequf_2, ... sequf_N -- the stored values, numbered from 1.
     There is no count attribute; the number of values is however many
     `sequf_N` attributes are present.

Written by `Diagram::folioSequentialsToXml()`, `sources/diagram.cpp`.
