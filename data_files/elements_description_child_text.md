# text
A fixed piece of text drawn in the element. For text that takes its value from
the project, see [dynamic_text](elements_description_child_dynamic_text) instead.

Example:
`<text text="PEN" x="7" y="33" rotation="0" font="Liberation Sans,5,-1,5,50,0,0,0,0,0,Regular" color="#000000" />`

parent : [description](elements_child_description)

attribute :
 * text -- the string itself, held in an attribute rather than a text node
 * x, y -- position
 * rotation -- degrees, rounded to 1 decimal
 * font -- a serialised `QFont` (family, size, then Qt's numeric fields)
 * color -- `#rrggbb`
 * Halignment -- `AlignRight` or `AlignHCenter`
 * Valignment -- `AlignBottom` or `AlignVCenter`
 * anchor -- `alignment`, optional: what `x` points at (see below)
 * uuid -- unique id of this text, written by the element editor

The two alignment attributes are written **only** when they differ from the
historical default, so that existing `.elmt` files round-trip unchanged. Absent
means left / top.

## Where x and y point: the anchor attribute

Without `anchor`, `x`, `y` is the left end of the text's baseline. To right-align
a text with that rule, a program writing the file has to know how wide the text
will be drawn.

With `anchor="alignment"`, `x` is the edge picked by `Halignment` instead: the
left edge (no `Halignment`), the centre (`AlignHCenter`) or the right edge
(`AlignRight`) of the text as drawn. `y` stays the baseline. A program such as
a pinout generator or a DXF converter can then line up a column of texts on
their right edge without measuring them:

`<text text="GPIO16" x="57" y="151.8" Halignment="AlignRight" anchor="alignment" font="Liberation Sans,5,-1,5,50,0,0,0,0,0,Regular" color="#000000" rotation="0" />`

- Rotation turns the text about the `x`, `y` point.
- There is no vertical counterpart: `y` is always the baseline.
- The element editor keeps `anchor` on texts that have it, and works the point
  out again on save, so mirroring or moving such a text keeps it right. It never
  adds `anchor` to a text, and has no setting for it.
- A file using it opens in QElectroTech 0.200.1 and older with those texts
  shifted to the right, by their width or half of it.

Since [PR #1404](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1404)
(merged 2026-10-09; issue #1251).

Unlike the shapes, `<text>` carries no `style` or `antialias` attribute.

Written by `PartText::toXml()`, `sources/editor/graphicspart/parttext.cpp`.
