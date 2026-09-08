# ellipse / circle
An ellipse. **Two different tags come out of one editor shape:** when width and
height are equal QET writes a `<circle>` with a single `diameter`; otherwise it
writes an `<ellipse>` with `width` and `height`. A reader must handle both.

Example:
`<ellipse x="-2" y="-2" width="4" height="4" style="line-style:normal;line-weight:normal;filling:black;color:black" antialias="false" />`

`<circle diameter="20" y="0" x="-190" antialias="false" style="line-style:normal;line-weight:normal;filling:black;color:black" />`

parent : [description](elements_child_description)

attribute :
 * x, y -- top-left corner of the bounding box (not the centre)
 * width, height -- `<ellipse>` only
 * diameter -- `<circle>` only

## common attributes
All graphic parts also carry:
 * `style` -- CSS-like string, always written in the order
   `line-style:<normal|dashed|dotted|dashdotted>;line-weight:<none|thin|normal|hight|eleve>;filling:<name>;color:<name>`.
   `hight` and `eleve` are the historical spellings for the two heaviest widths, and
   `brun` is French for brown -- these are not typos.
 * `antialias` -- `true` / `false`

Written by `CustomElementGraphicPart::stylesToXml()`,
`sources/editor/graphicspart/customelementgraphicpart.cpp`.

Written by `PartEllipse::toXml()`, `sources/editor/graphicspart/partellipse.cpp`.
