# elementhundredfolioseq
The hundreds counter for element auto-numbering on this folio.

parent : [elementautonumfoliosequentials](project_diagram_child_elementautonumfoliosequentials)

attribute : none

## child elements
 * `<hundredfolioseq>`, one per auto-numbering scheme, with attributes:
   * title -- the name of the numbering scheme these values belong to
   * seqhf_1, seqhf_2, ... seqhf_N -- the stored values, numbered from 1.
     There is no count attribute; the number of values is however many
     `seqhf_N` attributes are present.

Written by `Diagram::folioSequentialsToXml()`, `sources/diagram.cpp`.
