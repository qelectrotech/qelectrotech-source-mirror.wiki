# The XML structure used to describe the project in QElectroTech 0.8

A project saved as `.qetz` holds this same XML split into parts (`project.xml`, one file per folio), with the engineering data moved into an SQLite database — see [Project files](project_files).

Or the XML project creator guide. This page aims to describe the XML structure used to store the diagram and the elements used in QElectroTech. It is aimed at QET developers but also at non-developers.


## project
 **is a root element**

Example:
`<project version="0.80" title="my_title">`

### attribute
 *  version : QET::version
 *  title :

### child elements
 *  [properties](project_child_properties)
 *  [newdiagrams](project_child_newdiagrams)
 *  [diagram](project_child_diagram)
 *  [collection](project_child_collection)
 *  `symbol_texts`, optional: `<symbol_texts upright="true"/>` when the texts
    drawn in turned elements are kept horizontal (*Project properties →
    General → Keep the texts of rotated elements horizontal*). Written only
    when on; absent means off. Since
    [PR #1355](https://github.com/qelectrotech/qelectrotech-source-mirror/pull/1355).
 
![](https://github.com/De-Backer/qelectrotech-source-mirror/wiki/data_files/project_schema.png)
