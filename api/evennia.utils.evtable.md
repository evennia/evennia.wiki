
**Source:** [evennia/utils/evtable.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L0) | **[^up](evennia.utils)**

-------------------

> EvTable
> 
> This is an advanced ASCII table creator. It was inspired
> by prettytable but shares no code.
> 
> Note: to test ANSI colors on the command line you need to
> call the printed table in a unicode() call, like print unicode(table).
> This is due to a bug in the python interpreter and print.
> 
> Example usage:
> 
>   table = EvTable("Heading1", "Heading2", table=[[1,2,3],[4,5,6],[7,8,9]], border="cells")
>   table.add_column("This is long data", "This is even longer data")
>   table.add_row("This is a single row")
>   print table
> 
> Result:
> 
> +----------------------+----------+---+--------------------------+
> |       Heading1       | Heading2 |   |                          |
> +~~~~~~~~~~~~~~~~~~~~~~+~~~~~~~~~~+~~~+~~~~~~~~~~~~~~~~~~~~~~~~~~+
> |           1          |     4    | 7 |     This is long data    |
> +----------------------+----------+---+--------------------------+
> |           2          |     5    | 8 | This is even longer data |
> +----------------------+----------+---+--------------------------+
> |           3          |     6    | 9 |                          |
> +----------------------+----------+---+--------------------------+
> | This is a single row |          |   |                          |
> +----------------------+----------+---+--------------------------+
> 
> As seen, the table will automatically expand with empty cells to make
> the table symmetric.
> 
> Tables can be restricted to a given width.
> 
> table.reformat(width=50, align="l")
> 
> (We could just have added these keywords to the table creation call)
> 
> This yields the following result:
> 
> +-----------+------------+-----------+-----------+
> | Heading1  | Heading2   |           |           |
> +~~~~~~~~~~~+~~~~~~~~~~~~+~~~~~~~~~~~+~~~~~~~~~~~+
> | 1         | 4          | 7         | This is   |
> |           |            |           | long data |
> +-----------+------------+-----------+-----------+
> |           |            |           | This is   |
> | 2         | 5          | 8         | even      |
> |           |            |           | longer    |
> |           |            |           | data      |
> +-----------+------------+-----------+-----------+
> | 3         | 6          | 9         |           |
> +-----------+------------+-----------+-----------+
> | This is a |            |           |           |
> |  single   |            |           |           |
> | row       |            |           |           |
> +-----------+------------+-----------+-----------+
> 
> Table-columns can be individually formatted. Note that if an
> individual column is set with a specific width, table auto-balancing
> will not affect this column (this may lead to the full table being too
> wide, so be careful mixing fixed-width columns with auto- balancing).
> Here we change the width and alignment of the column at index 3
> (Python starts from 0):
> 
> table.reformat_column(3, width=30, align="r")
> print table
> 
> +-----------+-------+-----+-----------------------------+---------+
> | Heading1  | Headi |     |                             |         |
> |           | ng2   |     |                             |         |
> +~~~~~~~~~~~+~~~~~~~+~~~~~+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+~~~~~~~~~+
> | 1         | 4     | 7   |           This is long data | Test1   |
> +-----------+-------+-----+-----------------------------+---------+
> | 2         | 5     | 8   |    This is even longer data | Test3   |
> +-----------+-------+-----+-----------------------------+---------+
> | 3         | 6     | 9   |                             | Test4   |
> +-----------+-------+-----+-----------------------------+---------+
> | This is a |       |     |                             |         |
> |  single   |       |     |                             |         |
> | row       |       |     |                             |         |
> +-----------+-------+-----+-----------------------------+---------+
> 
> When adding new rows/columns their data can have its own alignments
> (left/center/right, top/center/bottom).
> 
> If the height is restricted, cells will be restricted from expanding
> vertically. This will lead to text contents being cropped. Each cell
> can only shrink to a minimum width and height of 1.
> 
> EvTable is intended to be used with ANSIString for supporting
> ANSI-coloured string types.
> 
> When a cell is auto-wrapped across multiple lines, ANSI-reset
> sequences will be put at the end of each wrapped line. This means that
> the colour of a wrapped cell will not "bleed", but it also means that
> eventual colour outside

-------------------

**Module functions**

- [fill](evennia.utils.evtable#fill)
- [make_iter](evennia.utils.evtable#make_iter)
- [wrap](evennia.utils.evtable#wrap)

-------------------

 **Module classes**

- basestring (_builtin_)
  - unicode (_builtin_)
    - [ANSIString](evennia.utils.ansi#ansistring)
- object (_builtin_)
  - _**[EvCell](evennia.utils.evtable#evcell)**_
  - _**[EvColumn](evennia.utils.evtable#evcolumn)**_
  - _**[EvTable](evennia.utils.evtable#evtable)**_
- TextWrapper
  - _**[ANSITextWrapper](evennia.utils.evtable#ansitextwrapper)**_

_(classes found in this module are **bold**)_

-------------------

### fill

```python
fill(text, width=70, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L256](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L256)

> Fill a single paragraph of text, returning a new string.
> 
> Reformat the single paragraph in 'text' to fit in lines of no more
> than 'width' columns, and return a new string containing the entire
> wrapped paragraph.  As with wrap(), tabs are expanded and other
> whitespace characters converted to space.  See TextWrapper class for
> available keyword args to customize wrapping behaviour.


### make_iter

```python
make_iter(obj=None)
```
**Source:** [evennia/utils/evtable.py#L109](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L109)

> Makes sure that the object is always iterable.


### wrap

```python
wrap(text, width=70, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L243](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L243)

> Wrap a single paragraph of text, returning a list of wrapped lines.
> 
> Reformat the single paragraph in 'text' so it fits in lines of no
> more than 'width' columns, and return a list of wrapped lines.  By
> default, tabs in 'text' are expanded with string.expandtabs(), and
> all other whitespace characters (including newline) are converted to
> space.  See TextWrapper class for available keyword args to customize
> wrapping behaviour.



-------------------

## ANSITextWrapper

**Source:** [evennia/utils/evtable.py#L123](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L123)

> 







-------------------

## EvCell

**Source:** [evennia/utils/evtable.py#L270](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L270)

> Holds a single data cell for the table. A cell has a certain width
> and height and contains one or more lines of data. It can shrink
> and resize as needed.

### `__init__`

```python
__init__(self, data=None, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L276](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L276)

> data - the un-padded data of the entry.
> #### kwargs:
>   width - desired width of cell. It will pad
>   to this size.
>   height - desired height of cell. it will pad
>   to this size
>   pad_width - general padding width. This can be overruled
>   by individual settings below
>   pad_left - number of extra pad characters on the left
>   pad_right - extra pad characters on the right
>   pad_top - extra pad lines top (will pad with vpad_char)
>   pad_bottom - extra pad lines bottom (will pad with vpad_char)
> 
>   pad_char - pad character to use for padding. This is overruled
>   by individual settings below (default " ")
>   hpad_char - pad character to use both for extra horizontal
>   padding (default " ")
>   vpad_char - pad character to use for extra vertical padding
>   and for vertical fill (default " ")
> 
>   fill_char - character used to filling (expanding cells to
>   desired size). This can be overruled by individual
>   settings below.
>   hfill_char - character used for horizontal fill (default " ")
>   vfill_char - character used for vertical fill (default " ")
> 
>   align - "l", "r" or  "c", default is left-aligned
>   valign - "t", "b" or "c", default is centered
> 
>   border_width -general border width. This is overruled
>   - by individual settings below.
>   border_left - left border width
>   border_right - right border width
>   border_top - top border width
>   border_bottom - bottom border width
> 
>   border_char - this will use a single border char for all borders.
>   overruled by individual settings below
>   border_left_char - char used for left border
>   border_right_char - char used for right border
>   border_top_char   - char used for top border
>   border_bottom_char - char user for bottom border
> 
>   corner_char - character used when two borders cross.
>   (default is ""). This is overruled by
>   individual settings below.
>   corner_top_left_char  - char used for "nw" corner
>   corner_top_right_char   - char used for "nw" corner
>   corner_bottom_left_char  - char used for "sw" corner
>   corner_bottom_right_char - char used for "se" corner
> 
>   crop_string - string to use when cropping sideways,
>   default is '[...]'
>   crop - crop content of cell rather than expand vertically,
>   default=False
> 
> 
>   enforce_size - if true, the width/height of the
>   cell is strictly enforced and
>   extra text will be cropped rather
>   than the cell growing vertically.





### EvCell.get

```python
get(self)
```
**Source:** [evennia/utils/evtable.py#L655](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L655)

> Get data, padded and aligned in the form of a list of lines.

### EvCell.get_height

```python
get_height(self)
```
**Source:** [evennia/utils/evtable.py#L563](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L563)

> Get natural height of cell, including padding

### EvCell.get_min_height

```python
get_min_height(self)
```
**Source:** [evennia/utils/evtable.py#L549](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L549)

> Get the minimum possible height of cell, including at least
> one line for data.

### EvCell.get_min_width

```python
get_min_width(self)
```
**Source:** [evennia/utils/evtable.py#L556](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L556)

> Get the minimum possible width of cell, including at least one
> character-width for data.

### EvCell.get_width

```python
get_width(self)
```
**Source:** [evennia/utils/evtable.py#L567](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L567)

> Get natural width of cell, including padding

### EvCell.reformat

```python
reformat(self, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L583](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L583)

> Reformat the EvCell with new options
> #### kwargs:
>   as the class __init__

### EvCell.replace_data

```python
replace_data(self, data=None, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L571](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L571)

> Replace cell data. This causes a full reformat of the cell.
> 
> kwargs - like when creating the cell anew.



-------------------

## EvColumn

**Source:** [evennia/utils/evtable.py#L679](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L679)

> Column class
> 
> This class holds a list of Cells to represent a column of a table.
> It holds operations and settings that affect *all* cells in the
> column.
> 
> Columns are not intended to be used stand-alone; they should be
> incorporated into an EvTable (like EvCells)

### `__init__`

```python
__init__(self, *args, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L690](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L690)

> #### Args:
>   Data for each row in the column
> Keywords:
>   All EvCell keywords are available, these settings
>   will be persistently applied to every Cell in the column.





### EvColumn.add_rows

```python
add_rows(self, *args, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L716](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L716)

> Add new cells to column. They will be inserted as
> a series of rows. It will inherit the options
> of the rest of the column's cells (use update to change
> options).
> 
> #### Args:
>   data for the new cells
> Keywords:
>   ypos - index position in table before which to insert the
>   new column. Uses Python indexing, so to insert at the top,
>   use ypos=0. If not given, data will be inserted at the end
>   of the column.

### EvColumn.reformat

```python
reformat(self, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L742](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L742)

> Change the options for the collumn.

### EvColumn.reformat_cell

```python
reformat_cell(self, index=None, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L748](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L748)

> reformat cell at given index, keeping column
> options if necessary



-------------------

## EvTable

**Source:** [evennia/utils/evtable.py#L772](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L772)

> Table class.
> 
> The table holds a list of EvColumns, each consisting of EvCells so
> that the result is a 2D matrix.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L780](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L780)

> #### Args:
>   headers for the table
> 
> Keywords:
>   table - list of columns (lists of lists, or lists of EvColumns) for seeding
>   the table. If not given, the table will start
>   out empty
>   header - True/False - turn off header being treated
>   as a header (like extra underlining)
> 
>   pad_width - how much empty space to pad your cells with
>   (default is 1)
>   border - None, or one of
>   "table" - only a border around the whole table
>   "tablecols" - table and column borders
>   "header" - only border under header
>   "cols" - only vertical borders
>   "incols" - vertical borders, no outer edges
>   "rows" - only borders between rows
>   "cells" - border around all cells
>   border_width - width of table borders, if border is active.
>   Note that widths wider than 1 may give artifacts in the
>   corners. Default is 1.
>   corner_char - character to use in corners when border is
>   active.
>   corner_top_left_char - character to use in upper left corner of table
>   (defaults to corner_char)
>   corner_top_right_char
>   corner_bottom_left_char
>   corner_bottom_right_char
>   pretty_corners - (default True): use custom characters to make
>   the table corners look "rounded". Uses UTF-8
>   characters.
> 
>   header_line_char - characters to use for underlining
>   the header row (default is '~')
>   Requires border to be active.
> 
>   width - fixed width of table. If not set, width is
>   set by the total width of each column.
>   This will resize individual columns in
>   the vertical direction to fit.
>   height - fixed height of table. Defaults to unset.
>   Width is still given precedence. If
>   height is given, table cells will crop
>   text rather than expand vertically.
>   evenwidth - (default False). Used with the width keyword.
>   Adjusts collumns to have as even width as
>   possible. This often looks best also for
>   mixed-length tables.
>   maxwidth - This will set a maximum width of the table
>   while allowing it to be smaller. Only if it
>   grows wider than this size will it be resized.
>   This has no meaning if width is set.
> 
>   See Cell class for further kwargs. These will be passed
>   to each cell in the table.





### EvTable.add_column

```python
add_column(self, *args, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L1169](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L1169)

> Add a column to table. If there are more
> rows in new column than there are rows in the
> current table, the table will expand with
> empty rows in the other columns. If too few,
> the new column with get new empty rows. All
> filling rows are added to the end.
> #### Args:
>   Either a single EvColumn instance or
>   a number of data to be used to create a new column
> keyword-
>   header - the header text for the column
>   xpos - index position in table before which
>   to input new column. If not given,
>   column will be added to the end. Uses
>   Python indexing (so first column is xpos=0)
> See Cell class for other keyword arguments

### EvTable.add_header

```python
add_header(self, *args, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L1160](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L1160)

> Add header to table. This is a number of texts to
> be put at the top of the table. They will replace
> an existing header.

### EvTable.add_row

```python
add_row(self, *args, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L1226](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L1226)

> Add a row to table (not a header). If there are
> more cells in the given row than there are cells
> in the current table the table will be expanded
> with empty columns to match. These will be added
> to the end of the table. In the same way, adding
> a line with too few cells will lead to the last
> ones getting padded.
> keyword
>   ypos - index position in table before which to
>   input new row. If not given, will be added
>   to the end. Uses Python indexing (so first row is
>   ypos=0)
> See EvCell class for other keyword arguments

### EvTable.get

```python
get(self)
```
**Source:** [evennia/utils/evtable.py#L1309](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L1309)

> Return lines of table as a list

### EvTable.reformat

```python
reformat(self, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L1273](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L1273)

> Force a re-shape of the entire table

### EvTable.reformat_column

```python
reformat_column(self, index=None, **kwargs)
```
**Source:** [evennia/utils/evtable.py#L1298](https://github.com/evennia/evennia/blob/master/evennia/utils/evtable.py#L1298)

> Sends custom options to a specific column in the table. The column
> is identified by its index in the table (0-Ncol)





