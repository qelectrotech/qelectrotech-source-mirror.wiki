# Attribute: 
* type : "element" (See "const QDomDocument ElementScene::toXml(bool all_parts)" file "sources/editor/elementscene.cpp")
    
## Element dimensions
* width : integer (multiple of 10)
* height : integer (multiple of 10)
*   See "const QDomDocument ElementScene::toXml(bool all_parts)" file "sources/editor/elementscene.cpp"
        One of the first things to specify when defining an element is its size: width (width) and height (height), in pixels. These two dimensions must be integers multiples of 10. If this is not the case, QET will round them to the next ten (example: 42 to 50 pixels). They determine the size and the bounding rectangle of the element.
## Element hotspot
* hotspot_x
* hotspot_y
* The element hooking point designates the point hooked to the mouse cursor during a drag'n drop of the element. They must be full coordinates. “Hotspot_x” is the abscissa, “hotspot_y” is the ordinate. The upper left corner of the rectangle delimiting the element is considered to be the origin. If the values ​​provided exceed the bounding rectangle, they will be limited to the size of the element. The hotspot is also the center of rotation used when changing the orientation of the element.
![](https://qelectrotech.org/wiki_new/_media/doc/schema_xml_element1.png)
## orientation (removed)
 * **This attribute no longer exists.** Current `.elmt` files (and `ElementScene::toXml()` in `sources/editor/elementscene.cpp`) do not write an `orientation` attribute at all -- it is documented here only because old element files from before the change below may still carry it, fixed at `"dyyy"` for backward compatibility. Do not add it to new elements.

see git id [971ce1facb08092c68cc9c72df1912e786bc8018](https://github.com/De-Backer/qelectrotech-source-mirror/commit/971ce1facb08092c68cc9c72df1912e786bc8018#diff-6792b89817cb0470db21f7f9df2730fe)

### info of version 0.3 (historical -- see above)
        It is then necessary to define what are the possible orientations of the element. Element orientation is used when laying conductors but also to prevent the user from turning an element in a direction that would not make sense. The orientation attribute is defined by a series of 4 characters, each character defining the behavior for an orientation.
        + 1 st character: North
        + 2 nd character: East
        + 3 rd character: South
        + 4 th character: West
        Each character can have the following value:
        + d for “default”: indicates that, by default, the element is considered to be oriented in this direction. It is absolutely necessary to indicate a default orientation.
        + y for “yes”: the user can orient the element in this direction.
        + n for “no”: the user cannot orient the element in this direction.
        Example: orientation = “ydny” means that the element is drawn facing south and can be turned north and west but not east.
### version
* version : QET::version (See "const QDomDocument ElementScene::toXml(bool all_parts)" file "sources/editor/elementscene.cpp")
### link type
* link_type (See "const QDomDocument ElementScene::toXml(bool all_parts)" file "sources/editor/elementscene.cpp")
    * master / slave
        * kindInformations
    * simple / master / terminal
        * elementInformations
