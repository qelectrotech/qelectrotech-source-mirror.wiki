# arc
An arc of an ellipse.

Example:
`<arc x="-3" y="-3" width="6" height="6" start="270" angle="180" style="line-style:normal;line-weight:normal;filling:none;color:black" antialias="true" />`

parent : [description](elements_child_description)

attribute :
 * x, y -- top-left corner of the bounding box of the full ellipse
 * width, height -- size of that full ellipse
 * start -- start angle, **in degrees**
 * angle -- span angle, in degrees; negative spans clockwise

Internally QET stores both angles in sixteenths of a degree (the Qt convention)
and divides by 16 on the way out, explicitly to stay compatible with older files.

## common attributes
All graphic parts also carry:
 * `style` -- CSS-like string, always written in the order
   `line-style:<normal|dashed|dotted|dashdotted>;line-weight:<none|thin|normal|hight|eleve>;filling:<name>;color:<name>`.
   `hight` and `eleve` are the historical spellings for the two heaviest widths, and
   `brun` is French for brown -- these are not typos.
 * `antialias` -- `true` / `false`

Written by `CustomElementGraphicPart::stylesToXml()`,
`sources/editor/graphicspart/customelementgraphicpart.cpp`.

Written by `PartArc::toXml()`, `sources/editor/graphicspart/partarc.cpp`.
