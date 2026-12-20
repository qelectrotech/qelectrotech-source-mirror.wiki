# image

A picture inside the symbol — a product photo or a logo — stored in the file
itself, so the symbol needs nothing beside it.

Example (data shortened):

```xml
<image x="-20" y="-15" width="40" height="30" rotation="0" format="png"
       uuid="{3f2a…}">iVBORw0KGgoAAAANSUhEUgAA…</image>
```

parent : [description](elements_child_description)

| Attribute | Meaning | Default |
|---|---|---|
| `x`, `y` | top-left corner of the picture's box, rounded to 2 decimals | `0` |
| `width`, `height` | size of the box | `0` |
| `rotation` | degrees | `0` |
| `mirror` | `true`: drawn mirrored. Written only when true. | not mirrored |
| `opacity` | `0` to `1`. Written only when below 1. | `1` |
| `keep_ratio` | `false`: the picture is stretched to the box. Written only when false. | `true` |
| `format` | `png`, `jpg` or `svg` | — |
| `uuid` | permanent id of this part | — |

The text content is the picture file, base64-encoded. Its kind is worked out
from its first bytes, not from `format`: PNG, JPEG and SVG are accepted, and
anything else is not drawn. A large PNG or JPEG is reduced when it is
imported.

`<image>` carries no `style` or `antialias`. A version of QElectroTech that
does not know it skips it, so the rest of the symbol still opens.

Written by `PartImage::toXml()`, `sources/editor/graphicspart/partimage.cpp`;
picture handling in `sources/editor/graphicspart/elementimage.cpp`.
