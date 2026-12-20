# uuid

parent : [definition](elements_XML)

```xml
<uuid uuid="{0d6a4894-51d4-44ac-9279-290fe336798f}"/>
```

| Attribute | Meaning |
|---|---|
| `uuid` | A uuid in braces. |

QElectroTech uses it to tell whether two files are the same version of a
symbol. When a symbol is placed in a project that already holds a symbol at
the same path, the same uuid means "the same symbol": the project's copy is
used without asking. A different uuid makes QElectroTech ask the user what to
do (`QETProject::importElement()`, `sources/qetproject.cpp`).

**The symbol editor writes a new random uuid every time it saves**, even when
nothing changed. A tool that compares or synchronises symbols should compare
their content, not their uuid. A tool that changes a symbol must give it a
fresh uuid, or projects that already hold the old one will keep using it.
