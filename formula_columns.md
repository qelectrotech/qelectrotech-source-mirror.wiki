# Formula columns: a calculated column without writing SQL

A parts list or other nomenclature table is built from a query (see
[Building a nomenclature query](nomenclature_query)). Adding a calculated column
used to mean writing SQL. The **formula builder** lets you build it step by step:
pick a field, a text, a number or an operation, and make things like "if the
article is empty use the description", "quantity times two" or "label in capitals".

It is the **Add formula column...** button in the nomenclature query editor of a
table. Hover the button for its tip: *Add a column worked out from the others,
without writing SQL. The query becomes a custom SQL query.*

---

## 1. Using the builder

The button is also in **Project → Export to CSV**, which uses the same builder.

![The Formula column dialog with If empty, use another value: preferred value Article number, otherwise Textual description, and the SQL it makes](https://raw.githubusercontent.com/wiki/qelectrotech/qelectrotech-source-mirror/images/formula-columns-builder.png)

1. Click **Add formula column...**. The **Formula column** dialog opens.
2. Type a **Column title** (placeholder: *Title of the column*).
3. Pick what the column is made of in the box below. The first box is a list of
   operations, grouped under headings. Depending on what you pick, the dialog shows
   a field list, a text box, a number box, or one box per input.
4. An operation's **inputs can be operations too**: each input has its own list.
   **Add an input** and **Remove the last input** appear for operations that take a
   variable number of inputs (*All of*, *Any of*, *Join values*).
5. The dialog shows **The SQL this makes (read only)**. A line in red says what is
   wrong, for example *Choose an operation.* or *The formula is nested too deeply
   (at most N levels).*
6. **Add the column** adds it to the query.

---

## 2. The operations

| Group | Operation | What it gives |
|---|---|---|
| **Values** | A field | a column of this table's source |
| | Fixed text | text you type. Quotes and other punctuation are handled for you |
| | A number | a number you type |
| | Nothing | no value at all. To check for missing or blank text, use *Is empty* |
| **Comparisons** | Equals, Differs from | compare two values. If one is a number, they are compared as numbers |
| | Greater than, At least, Smaller than, At most | compare numbers. *At least* and *At most* count equal |
| | Between two numbers | the two limits count as inside |
| **Text conditions** | Is empty, Is not empty | true for nothing, empty text or text of only spaces / true when there is something besides spaces |
| | Contains, Starts with, Ends with | true when the text holds, begins or ends with the other text, whatever the case |
| **Logic** | If... then... else | the second value when the condition is true, the third otherwise |
| | All of, Any of, Not | true when every / at least one condition is true / the condition is false |
| **Text functions** | If empty, use another value | the first value unless it is empty, then the second (inputs *Preferred value* and *Otherwise use*) |
| | Join values | the values one after the other, with a separator you type between them |
| | Replace text | replaces every occurrence of the text to find |
| | UPPER CASE, lower case | turns the text into capitals / small letters |
| | Remove surrounding spaces | removes the spaces before and after |
| **Numbers** | Add, Subtract, Multiply, Divide | arithmetic on two numbers. Dividing by zero gives nothing, not an error |
| | Round | rounds to a number of decimal places |

---

## 3. Examples

The field names stand for whichever columns the table's source offers in the field list.

| You want | Build |
|---|---|
| the article, or the description when the article is empty | **If empty, use another value**: *Preferred value* = field *article*, *Otherwise use* = field *description* |
| quantity times two | **Multiply**: *Number* = field *quantity*, *Times* = a number, 2 |
| the label in capitals | **UPPER CASE**: *Text* = field *label* |
| label and location with a dash between | **Join values** with separator `-`, input 1 = the label field, input 2 = the location field |

---

## 4. What it does to the query

* **The query becomes a custom SQL query**, as if you had ticked the custom SQL
  box in the editor yourself. The column is added to it. No new data is saved in the
  project file beyond that query text.
* **Nothing typed reaches the query as SQL.** Typed text and numbers are written
  as quoted literals, and a field must be one of the table's own columns, so SQL
  typed into the dialog is just text.
* Nothing changes unless you use the button.

Idea from #1650, rewritten small: the original depended on a grouped-list layer and
a saved-formula layer that are not part of this change. Added in #1703.

---

## See also

* [Building a nomenclature query](nomenclature_query)
* [The project database](project_database)
* [Reports and lists](reports_and_lists)

> Checked against build `b49ce16c4` on 2026-11-27 (by hand: the screenshots and menu paths in the sections added on 2026-11-27 were taken on that build; the other details of those sections read from source).
