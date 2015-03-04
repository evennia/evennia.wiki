
**Source:** [evennia/utils/prettytable.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L0) | **[^up](evennia.utils)**

-------------------

> 

-------------------

**Module functions**

- [from_csv](evennia.utils.prettytable#from_csv)
- [from_db_cursor](evennia.utils.prettytable#from_db_cursor)
- [from_html](evennia.utils.prettytable#from_html)
- [from_html_one](evennia.utils.prettytable#from_html_one)
- [main](evennia.utils.prettytable#main)

-------------------

 **Module classes**

- object (_builtin_)
  - _**[PrettyTable](evennia.utils.prettytable#prettytable)**_
  - imap
  - izip
- ParserBase
  - HTMLParser
    - _**[TableHandler](evennia.utils.prettytable#tablehandler)**_

_(classes found in this module are **bold**)_

-------------------

### from_csv

```python
from_csv(fp, field_names=None, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L1365](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1365)

> 


### from_db_cursor

```python
from_db_cursor(cursor=None, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L1385](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1385)

> 


### from_html

```python
from_html(html_code=None, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L1460](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1460)

> Generates a list of PrettyTables from a string of HTML code. Each <table> in
> the HTML becomes one PrettyTable object.


### from_html_one

```python
from_html_one(html_code=None, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L1470](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1470)

> Generates a PrettyTables from a string of HTML code which contains only a
> single <table>


### main

```python
main()
```
**Source:** [evennia/utils/prettytable.py#L1487](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1487)

> 



-------------------

## PrettyTable

**Source:** [evennia/utils/prettytable.py#L106](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L106)

> 

### wrapper

```python
wrapper(self, *args, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L80](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L80)

> 





### PrettyTable.wrapper

```python
wrapper(self, *args, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L80](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L80)

> 

### PrettyTable.wrapper

```python
wrapper(self, *args, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L80](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L80)

> 

### PrettyTable.clear

```python
clear(self)
```
**Source:** [evennia/utils/prettytable.py#L894](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L894)

> Delete all rows and field names from the table, maintaining nothing but styling options

### PrettyTable.clear_rows

```python
clear_rows(self)
```
**Source:** [evennia/utils/prettytable.py#L888](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L888)

> Delete all rows from the table but keep the current field names

### PrettyTable.copy

```python
copy(self)
```
**Source:** [evennia/utils/prettytable.py#L906](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L906)

> 

### PrettyTable.del_row

```python
del_row(self, row_index=None)
```
**Source:** [evennia/utils/prettytable.py#L850](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L850)

> Delete a row to the table
> 
> #### Arguments:
> 
> row_index - The index of the row you want to delete.  Indexing starts at 0.

### PrettyTable.get_html_string

```python
get_html_string(self, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L1188](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1188)

> Return string representation of HTML formatted version of table in current state.
> 
> #### Arguments:
> 
> start - index of first data row to include in output
> end - index of last data row to include in output PLUS ONE (list slice style)
> fields - names of fields (columns) to include
> header - print a header showing field names (True or False)
> border - print a border around the table (True or False)
> hrules - controls printing of horizontal rules after rows.  Allowed values: ALL, FRAME, HEADER, NONE
> vrules - controls printing of vertical rules between columns.  Allowed values: FRAME, ALL, NONE
> int_format - controls formatting of integer data
> float_format - controls formatting of floating point data
> padding_width - number of spaces on either side of column data (only used if left and right paddings are None)
> left_padding_width - number of spaces on left hand side of column data
> right_padding_width - number of spaces on right hand side of column data
> sortby - name of field to sort rows by
> sort_key - sorting key function, applied to data points before sorting
> attributes - dictionary of name/value pairs to include as HTML attributes in the <table> tag
> xhtml - print <br/> tags if True, <br> tags if false

### PrettyTable.get_string

```python
get_string(self, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L976](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L976)

> Return string representation of table in current state.
> 
> #### Arguments:
> 
> start - index of first data row to include in output
> end - index of last data row to include in output PLUS ONE (list slice style)
> fields - names of fields (columns) to include
> header - print a header showing field names (True or False)
> border - print a border around the table (True or False)
> hrules - controls printing of horizontal rules after rows.  Allowed values: ALL, FRAME, HEADER, NONE
> vrules - controls printing of vertical rules between columns.  Allowed values: FRAME, ALL, NONE
> int_format - controls formatting of integer data
> float_format - controls formatting of floating point data
> padding_width - number of spaces on either side of column data (only used if left and right paddings are None)
> left_padding_width - number of spaces on left hand side of column data
> right_padding_width - number of spaces on right hand side of column data
> vertical_char - single character string used to draw vertical lines
> horizontal_char - single character string used to draw horizontal lines
> junction_char - single character string used to draw line junctions
> sortby - name of field to sort rows by
> sort_key - sorting key function, applied to data points before sorting
> reversesort - True or False to sort in descending or ascending order
> print empty - if True, stringify just the header for an empty table, if False return an empty string 

### PrettyTable.set_style

```python
set_style(self, style=None)
```
**Source:** [evennia/utils/prettytable.py#L773](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L773)

> 



-------------------

## TableHandler

**Source:** [evennia/utils/prettytable.py#L1394](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1394)

> 

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/utils/prettytable.py#L1396](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1396)

> 





### TableHandler.generate_table

```python
generate_table(self, rows=None)
```
**Source:** [evennia/utils/prettytable.py#L1433](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1433)

> Generates from a list of rows a PrettyTable object.

### TableHandler.handle_data

```python
handle_data(self, data=None)
```
**Source:** [evennia/utils/prettytable.py#L1430](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1430)

> 

### TableHandler.handle_endtag

```python
handle_endtag(self, tag=None)
```
**Source:** [evennia/utils/prettytable.py#L1412](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1412)

> 

### TableHandler.handle_starttag

```python
handle_starttag(self, tag, attrs=None)
```
**Source:** [evennia/utils/prettytable.py#L1407](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1407)

> 

### TableHandler.make_fields_unique

```python
make_fields_unique(self, fields=None)
```
**Source:** [evennia/utils/prettytable.py#L1451](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1451)

> iterates over the row and make each field unique





