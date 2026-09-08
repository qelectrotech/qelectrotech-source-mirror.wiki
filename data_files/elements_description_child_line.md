# line
A straight segment, optionally with a decorated end.

Example:
`<line x1="9" y1="0" x2="12" y2="0" end1="none" end2="none" length1="1.5" length2="1.5" style="line-style:normal;line-weight:normal;filling:none;color:black" antialias="false" />`

parent : [description](elements_child_description)

attribute :
 * x1, y1 -- first point, rounded to 2 decimals
 * x2, y2 -- second point
 * end1, end2 -- end decoration: `none`, `simple`, `triangle`, `circle`, `diamond`
 * length1, length2 -- size of that decoration

## common attributes
All graphic parts also carry:
 * `style` -- CSS-like string, always written in the order
   `line-style:<normal|dashed|dotted|dashdotted>;line-weight:<none|thin|normal|hight|eleve>;filling:<name>;color:<name>`.
   `hight` and `eleve` are the historical spellings for the two heaviest widths, and
   `brun` is French for brown -- these are not typos.
 * `antialias` -- `true` / `false`

Written by `CustomElementGraphicPart::stylesToXml()`,
`sources/editor/graphicspart/customelementgraphicpart.cpp`.

Written by `PartLine::toXml()`, `sources/editor/graphicspart/partline.cpp`.
