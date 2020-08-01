# The XML structure used to describe the elements in QElectroTech 0.8

Or the XML element creator guide. This page aims to describe the XML structure used to store the definitions of the elements used in QElectroTech. It is aimed at QET developers but also at non-developers who would like to do without the element editor.

The main XML element is therefore the “definition” tag. In case we have more than one type of definition in the future, we use the type attribute to specify that this is an element definition.

## definition
 **is a root element**

Example:
`<definition type="element" width="" height="" hotspot_x="" hotspot_y="" orientation="dyyy" version="" link_type="">`

[attribute](definition_attribute)

### uuid
parent : definition

Example:
`<uuid uuid="{0d6a4894-51d4-44ac-9279-290fe336798f}"/>`

attribute : uuid
* Uuid used to compare two elements 
### names
Example:
`<names>`

parent : definition

attribute : none

children : name

> Example:
> `<name lang="en">fuse</name>`

### elementInformations
see [definition attribute link type](definition_attribute#link-type) when used

Example:
`<elementInformations>`

parent : definition

children : elementInformation

> Example:
> `<elementInformation show="1" name="comment">comments</elementInformation>`
### kindInformations 

see [definition attribute link type](definition_attribute#link-type) when used
### informations
Example:
`<informations>Author: The QElectroTech team
License: see https://git.tuxfamily.org/qet/qet.git/tree/ELEMENTS.LICENSE</informations>`

parent : definition

attribute : none

### description
Example:
`<description>`

parent : definition

attribute : none