<details open>
<summary><b>Getting Started</b></summary>

**[Home](Home)**

**[🌐 Languages](languages)** — English · Français · Deutsch

**[Downloads](downloads)**

**[Windows without admin rights](windows_without_admin)** — the portable archive, no installer

**[Quick Start Guide](quick_start_guide)**

**[User Manual](user_manual)**

**[FAQ](faq)**

**[Tips & Tricks](tips_and_tricks)**

</details>

<details open>
<summary><b>Guides</b></summary>

**[Conductors](conductors)** — wire properties, what feeds which export, cables, and hops where wires cross

**[Wires per terminal](wires_per_terminal)** — limit the wires on a terminal, chain wiring instead of stars

**[Printing and exporting](printing_and_export)** — paper, PDF, images, and what each path does differently
**[PDF import](pdf_import)** — turn a PDF printed by QElectroTech back into an editable project

**[Drawing to scale](drawing_to_scale)** — millimetre scale with the IEC 61082-1 module M, printing at real size

**[Layers](layers)** — named layers on folios: show, hide, lock, print, carried into DXF

**[Cabinet layout](cabinet_layout)** — the mounting plate to scale: DIN rails, ducts, devices from the schematic, drilling DXF, 3D view, heat balance

**[Linking elements](element_linking)** — master, slave, terminal

**[PLC modules](plc_modules)** — I/O tables and linking a wire to a specific point

**[Using the element editor](element_editor)** — drawing tools, saving, checks

**[Generic devices](generic_devices)** — a quick box symbol with terminals on any side, made by a wizard

**[Grid size and element size](grid_and_element_size)** — why symbols aren't all the same scale, and scaling one without leaving the grid

**[Preferences reference](preferences)** — what each settings page does

**[Saving and loading settings](settings_file)** — your whole setup in one file, to copy or keep

**[Keyboard-only control](keyboard_control)** — mouseless QET, and what still needs a mouse

**[Mouse modifiers](mouse_modifiers)** — what Shift, Ctrl and Alt change while you drag

**[3D mouse](3d_mouse)** — SpaceMouse pan, zoom and buttons

**[Aligning items](aligning_items)** — snap symbols back to the grid, line them up, space them evenly

**[Drawing aids](drawing_aids)** — dark mode, snap and grid step, crosshair, dimensions, the tape measure

**[Symbols already on the sheet](placed_symbols)** — select the same symbols, replace them, show a T-junction as a dot, update placed copies from the collections

**[Symbol texts](symbol_texts)** — place the texts at nine points, fixed or free size, format painter, title block cells, GOST ESKD, `%T`

**[Wiring tools](wiring_tools)** — automatic connections, the Connections toolbar, chained folio reports, a cable across wires

**[Symbols and parts](symbols_and_parts)** — edit several symbols, relay contact display, grouped parts list

**[Device types](device_types)** — what a device is made of: check, place and change its parts, Device Navigator

**[Project languages and checks](project_languages_and_checks)** — languages in a project, cell origin, duplicate labels, the Check panel

**[Reports and lists](reports_and_lists)** — project lists to CSV/PDF, tables on a folio, label-printer export, symbol list

**[Pictures on a sheet](pictures)** — labels, crop, transparency, what they cost in the file

**[Shapes on a sheet](shapes)** — lines, rectangles, polygons and Bézier curves: drawing, handle modes, nodes, depth

**[Arcs and curved wires](drawing_arcs)** — the Arc tool, pulling an arc in or out, rounding a corner with a fillet, dashed arcs for lighting layouts

**[Grouping items](grouping_items)** — select, move and copy several items as one

**[The Projects panel](projects_panel)** — sheets: insert, copy, move with F3–F9; tabs or windows; the Windows menu

**[Finding your place on a sheet](navigating_folios)** — go to a cell like B13 or 4-B7, keep the headers in sight, show the cell limits, zoom and pan

**[Showing and hiding kinds of items](showing_and_hiding_items)** — hide texts, wire numbers, shapes, pictures, tables or cross-references on every sheet

**[Drawing faster](drawing_faster)** — place without dragging, the S shortcut bar, command search, gestures

**[Customising QElectroTech](customising)** — keys, toolbar size and contents, the gesture ring

**[Managing collections](collection_browser)** — folders, writability, building your own shortlist

**[Templates](templates)** — reusable multi-element blocks, placed by double-click or drag

**[Circuit types](circuit_types)** — a circuit drawn once and inserted many times, each with its own values

**[Search & Replace](search_and_replace)** — bulk property changes

**[Building a nomenclature query](nomenclature_query)** — the BOM/summary table builder

**[Formula columns](formula_columns)** — build a calculated column in a parts list without writing SQL

**[Linking wires across pages](folio_links)** — sheet reports

**[Variables & formulas](variables)** — `%f`, `%{label}`, sequences

**[Auto-numbering](autonumbering)** — schemes, sequences, freezing

**[Terminal strips](terminal_strips)** — strips, levels, bridges

**[Connectors](connectors)** — plugs and sockets as terminal strips or head-with-pins devices, device types, pin check, spare-pin plans

**[Title block templates](title_blocks)** — the .titleblock format

**[Title block alignment](title_block_alignment)** — place a title block inside or outside the sheet, left, centred or right

**[Plants and locations](plants_and_locations)** — list, rename, copy a plant, suggestions

**[Designations and structure boxes](designations_and_structure_boxes)** — IEC 81346 names, structure boxes, ==/++ levels, folio groups, company prefixes

**[Folio groups](folio_groups)** — groups and sub-groups of folios with levels, the Projects panel tree, Group properties, print or export one group, summary headings

**[Revisions, document kinds and drawing standard](revisions_and_documents)** — revision list and table, IEC 61355 document kind, project standard

**[Importing EPLAN parts (.edz)](edz_import)** — EPLAN Data Portal

**[Importing manufacturer parts](part_import)** — Part import menu: EPLAN packages, DXF, DWG, .aasx, macro packages; `--import-eplan`

**[Importing projects from other programs](importing_projects)** — EPLAN (.epdz), FluidSIM, sPlan and WSCAD projects as editable projects

**[DXF import & export](dxf)** — two unrelated features, one format; command-line export and layers

**[Project files](project_files)** — `.qetz` (zipped, the default) and `.qet`, what is inside, opening big projects faster, starting from a template

**[The one-file project, .qetdb](qetdb_project_file)** — history of saves, repair, `--query` over many projects

**[Saving safely](saving_safely)** — previous versions, a project open elsewhere, damaged files, crash recovery

**[The project database](project_database)** — the working SQLite database built when a project opens

</details>

<details>
<summary><b>File formats</b></summary>

<details>
<summary><a href="elements_XML">Symbol file (.elmt)</a></summary>

 * [attribute](elements_definition_attribute)
 * [uuid](elements_child_uuid)
 * [names](elements_child_names)
   * [name](elements_child_name)
 * [informations](elements_child_informations)
 * [description](elements_child_description)
   * [line](elements_description_child_line)
   * [polygon](elements_description_child_polygon)
   * [rect](elements_description_child_rectangle)
   * [ellipse / circle](elements_description_child_ellipse)
   * [arc](elements_description_child_arc)
   * [text](elements_description_child_text)
   * [dynamic_text](elements_description_child_dynamic_text)
   * [terminal](elements_description_child_terminal)
   * [image](elements_description_child_image)
   * [plc_table](elements_description_child_plc_table)
 * [kindInformations](elements_child_kindInformations)
 * [elementInformations](elements_child_elementInformations)
 * [customInformations](elements_child_customInformations)

</details>

<details>
<summary><a href="project_XML">Project XML</a></summary>

 * [properties](project_child_properties)
   * [property](project_properties_child_property)
 * [newdiagrams](project_child_newdiagrams)
   * [border](project_newdiagrams_child_border)
   * [inset](project_newdiagrams_child_inset)
   * [conductors](project_newdiagrams_child_conductors)
   * [report](project_newdiagrams_child_report)
   * [xrefs](project_newdiagrams_child_xrefs)
     * [xref](project_newdiagrams_xrefs_child_xref)
   * [conductors_autonums](project_newdiagrams_child_conductors_autonums)
   * [folio_autonums](project_newdiagrams_child_folio_autonums)
   * [element_autonums](project_newdiagrams_child_element_autonums)
 * [diagram](project_child_diagram)
   * [properties](project_diagram_child_properties)
     * [property](project_diagram_properties_child_property)
   * [defaultconductor](project_diagram_child_defaultconductor)
   * [elements](project_diagram_child_elements)
   * [conductors](project_diagram_child_conductors)
   * [inputs](project_diagram_child_inputs)
   * [images](project_diagram_child_images)
   * [shapes](project_diagram_child_shapes)
   * [elementautonumfoliosequentials](project_diagram_child_elementautonumfoliosequentials)
     * [elementunitfolioseq](project_diagram_elementautonumfoliosequentials_child_elementunitfolioseq)
     * [elementtenfolioseq](project_diagram_elementautonumfoliosequentials_child_elementtenfolioseq)
     * [elementhundredfolioseq](project_diagram_elementautonumfoliosequentials_child_elementhundredfolioseq)
 * [collection](project_child_collection)
   * [category](project_collection_child_category)

</details>

</details>

<details open>
<summary><b>Development</b></summary>

**[Building from Source](building)**

**[Contributing Code](contributing)**

**[Code style](code_style)** — the QET house style for C++, and formatting only the lines you change

**[Fix or add with an AI assistant](contribute_with_ai_assistant)** — beginner build setup and a prompt that does the work

**[Check your change: qet-verify](qet_verify)** — run it before every pull request

**[Posting with an AI assistant](posting_with_ai_assistant)** — short, plain pull requests and replies

**[Translate with an AI assistant](translating_with_ai)** — draft the interface in your language, check it, send it

**[Making a how-to video](how_to_videos)** — a short feature video from a checked story

**[Writing wiki pages with an AI assistant](writing_wiki_pages_with_ai)** — the rules, and a checker to run before you push

**[Automating QET](api_reference)** — CLI, XML formats, external tools

**[CLI Reference](cli_reference)** — command line usage

**[JavaScript Scripting](scripting)** — `--run`, geometry editing, undo

**[MCP server](mcp_server)** — let an AI assistant read, verify and edit projects

**[Connecting an AI assistant](ai_assistants)** — setup for Claude, Copilot, Gemini, Codex, Cursor, LM Studio

**[Script buttons](script_buttons)** — stored scripts with an icon, by hand or by an assistant

**[Live mode](assistant_live_mode)** — an assistant working in the open project while you watch

**[Macro recorder](macro_recorder)** — record a task by hand, for an assistant to script

**[Development Roadmap](development_roadmap)**

**[Vision](vision)** — _proposal, under discussion_

**[Developer Tools](tools)**

</details>

<details>
<summary><b>About</b></summary>

**[Features](features)**

**[History](history)**

**[Community](community)**

**[License](license)**

**[Contributing to this Wiki](contributor_to_wiki_guidelines)**

</details>
