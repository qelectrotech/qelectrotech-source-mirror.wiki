# rect
A rectangle, optionally with rounded corners.

Note the tag is `rect`, not `rectangle`.

Example:
`<rect x="-15" y="-35" width="30" height="71" rx="0" ry="0" style="line-style:normal;line-weight:hight;filling:none;color:black" antialias="false" />`

parent : [description](elements_child_description)

attribute :
 * x, y -- top-left corner
 * width, height
 * rx, ry -- corner radii; `0` means square corners

## common attributes
All graphic parts also carry:
 * `style` -- CSS-like string, always written in the order
   `line-style:<normal|dashed|dotted|dashdotted>;line-weight:<none|thin|normal|hight|eleve>;filling:<name>;color:<name>`.
   `hight` and `eleve` are the historical spellings for the two heaviest widths, and
   `brun` is French for brown -- these are not typos.
 * `antialias` -- `true` / `false`

Written by `CustomElementGraphicPart::stylesToXml()`,
`sources/editor/graphicspart/customelementgraphicpart.cpp`.

Written by `PartRectangle::toXml()`, `sources/editor/graphicspart/partrectangle.cpp`.
