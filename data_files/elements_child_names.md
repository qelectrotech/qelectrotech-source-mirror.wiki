# names

parent : [definition](elements_XML)

children : [name](elements_child_name)

The symbol's name in each language. QElectroTech shows the name for the
interface language (`de` also serves `de_DE`), else the English one, else the
first one in the list. A symbol saved with no name at all gets
`<name lang="en">NoName</name>`.

```xml
<names>
    <name lang="en">Resistor</name>
    <name lang="fr">Résistance</name>
    <name lang="de">Widerstand</name>
</names>
```

A folder's `qet_directory` file holds the same `<names>` block inside a
`<qet-directory>` root; see [The `.elmt` symbol file format](elements_XML#files-around-the-symbol).

Written by `NamesList::toXml()`, `sources/NameList/nameslist.cpp`.
