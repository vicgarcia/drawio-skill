# Table diagrams

Entities drawn as tables with one row per field, joined by lines attached to the rows. Use it for ER diagrams and database schemas. (Class diagrams fit the same format: a class is a table with its fields and methods as rows.)

Template: `templates/erd-orders.drawio`. It shows four tables, a composite key, and one-to-many relationships attached to the key rows.

## How it is built

Each table is a draw.io **table shape** with one **row** per column. Each row holds two cells: the key marker (`PK`, `FK`, `UQ`, `PK FK`) and the column name with its type. Relationships connect **rows**, not tables, so a line runs from `users.id` to `orders.user_id` and stays attached when the tables move.

Give rows ids of the form `table.column`, so the edges read like the schema: `source="users.id" target="orders.user_id"`.

**Table:** height = 30 + 26 × number of rows.
```xml
<mxCell id="orders" value="orders" style="shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;align=center;resizeLast=1;html=1;whiteSpace=wrap;fillColor=#DBEAFE;strokeColor=#2563EB;fontColor=#1E3A8A;strokeWidth=1.5;swimlaneFillColor=#ffffff;fontSize=12;" vertex="1" parent="1">
  <mxGeometry x="360" y="60" width="240" height="160" as="geometry" />
</mxCell>
```

**Row with its two cells:** rows sit at `y = 30 + 26 × index` inside the table. Add `bottom=1;strokeColor=#2563EB;` to the style of the **last primary-key row** to draw a line between the keys and the other columns.
```xml
<mxCell id="orders.user_id" value="" style="shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;top=0;left=0;right=0;bottom=0;html=1;" vertex="1" parent="orders">
  <mxGeometry y="56" width="240" height="26" as="geometry" />
</mxCell>
<mxCell id="orders.user_id.key" value="FK" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;html=1;whiteSpace=wrap;fontSize=10;fontStyle=1;fontColor=#2563EB;" vertex="1" parent="orders.user_id">
  <mxGeometry width="50" height="26" as="geometry" />
</mxCell>
<mxCell id="orders.user_id.name" value="user_id&amp;nbsp; &lt;font color=&quot;#64748B&quot;&gt;uuid&lt;/font&gt;" style="shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;overflow=hidden;html=1;whiteSpace=wrap;fontSize=11;align=left;spacingLeft=4;" vertex="1" parent="orders.user_id">
  <mxGeometry x="50" width="190" height="26" as="geometry" />
</mxCell>
```
Bold the names of primary-key columns (`&lt;b&gt;id&lt;/b&gt;`). Leave the key cell empty for plain columns.

## Relationships

```xml
<mxCell id="r1" value="" style="edgeStyle=entityRelationEdgeStyle;html=1;strokeColor=#475569;endArrow=ERmany;startArrow=ERmandOne;endFill=0;startFill=0;endSize=10;startSize=10;" edge="1" parent="1" source="users.id" target="orders.user_id">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
```

The source is the referenced key (the "one" side) and the target is the foreign key (the "many" side). Set the ends to match the cardinality:

| Meaning | Marker |
|---|---|
| exactly one | `ERmandOne` |
| zero or one | `ERzeroToOne` |
| one or many | `ERoneToMany` |
| zero or many | `ERzeroToMany` |
| many (unspecified) | `ERmany` |

A nullable foreign key means the parent is optional: use `startArrow=ERzeroToOne`.

## Layout

- Put tables in a row ordered by dependency (`users → orders → order_items ← products`), so most relationships are short horizontal lines. Leave gaps of 80px; crow's feet need about 40px on each side.
- A join table sits between the two tables it joins.
- More than five or six tables: use a second row, and put the most-referenced table (often `users` or `accounts`) where the most lines can reach it.
- `entityRelationEdgeStyle` always leaves a row from its left or right side. When two tables are stacked vertically, offset them horizontally so the line has room to bend.

## Checklist

- [ ] Every table lists its primary key first, with a divider below the key rows
- [ ] Every foreign key row is marked `FK` and has a relationship line from the key it references
- [ ] Types are shown and match the database (`uuid`, `timestamptz`, `bigint`)
- [ ] Cardinality markers match nullability
- [ ] Rendered and checked: no crossed lines through tables
