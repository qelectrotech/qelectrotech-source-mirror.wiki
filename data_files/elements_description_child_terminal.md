# terminal
A connection point. Conductors can only attach to an element at a terminal.

Example:
`<terminal uuid="{d7fd0bec-9f05-4651-a50b-29d7ffabeb41}" name="1" x="13" y="0" orientation="e" type="Generic" />`

parent : [description](elements_child_description)

attribute :
 * x, y -- position
 * uuid -- stable identity of this terminal, used by conductors and links
 * name -- the terminal's label, e.g. `1`, `A2`
 * orientation -- the direction a conductor leaves in: `n`, `e`, `s`, `w`
 * type -- `Generic`, `Inner`, `Outer`, or for switch contacts
   `No` (normally open), `Nc` (normally closed), `Common`

The following are written **only** when the terminal name is shown
(`show_name="true"`):
 * label_x, label_y, label_rotation, label_font
 * label_halign, label_valign -- Qt alignment flags, as integers
 * label_frame -- only when true
 * label_color -- only when not black

Only when not empty:
 * potential -- a grouping name for the terminals of a *Terminal block*
   element: with the element's function separation on (element information
   `potential_isolating`), terminals with the same value stay connected and
   the others are separated. See [Conductors](conductors). Since
   [PR #1396](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1396).

And only when the terminal overrides its master's label:
 * use_master_label, master_label_index

Written by `TerminalData::toXml()`, `sources/properties/terminaldata.cpp`.
