# category
A folder in the project's embedded element collection. Categories nest, so a
category may contain further categories as well as elements.

Example:
`<category name="10_electric">`

parent : [collection](project_child_collection), or another `category`

attribute :
 * name -- the folder's name, as it appears in the collection tree

## child elements
 * `<names>` -- the translated display names of this category
 * `<category>` -- nested sub-categories
 * `<element>` -- the embedded elements themselves, each holding a full
   `.elmt` [definition](elements_XML)

This is the copy of the element collection stored **inside** the project file,
which is what lets a `.qet` open on a machine that does not have those elements
installed.
