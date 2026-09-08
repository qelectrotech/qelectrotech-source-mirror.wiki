# polygon
An open polyline or a closed polygon.

Example:
`<polygon x1="-1" y1="-4" x2="-1" y2="4" x3="9" y3="0" antialias="true" style="line-style:normal;line-weight:normal;filling:none;color:black" />`

parent : [description](elements_child_description)

attribute :
 * x1, y1, x2, y2, ... xN, yN -- the vertices, numbered from 1, one pair per point.
   There is no count attribute: the number of points is however many `xN`/`yN` pairs are present.
 * closed -- written **only** when the polygon is open, as `closed="false"`.
   An absent `closed` attribute therefore means the shape is closed.

## common attributes
All graphic parts also carry:
 * `style` -- CSS-like string, always written in the order
   `line-style:<normal|dashed|dotted|dashdotted>;line-weight:<none|thin|normal|hight|eleve>;filling:<name>;color:<name>`.
   `hight` and `eleve` are the historical spellings for the two heaviest widths, and
   `brun` is French for brown -- these are not typos.
 * `antialias` -- `true` / `false`

Written by `CustomElementGraphicPart::stylesToXml()`,
`sources/editor/graphicspart/customelementgraphicpart.cpp`.

Written by `PartPolygon::toXml()`, `sources/editor/graphicspart/partpolygon.cpp`.
