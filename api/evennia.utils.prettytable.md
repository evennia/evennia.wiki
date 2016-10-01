
**Source:** [evennia/utils/prettytable.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L0) | **[^up](evennia.utils)**

-------------------

*No documentation found for this module.*

-------------------

**Module global variables**

- **DEFAULT**
- **NONE**
- **PLAIN_COLUMNS**
- **FRAME**
- **RANDOM**
- **HEADER**
- **ALL**
- **py3k**
- **MSWORD_FRIENDLY**

-------------------

**Module functions**

- [from_csv](evennia.utils.prettytable#from_csv)
- [from_db_cursor](evennia.utils.prettytable#from_db_cursor)
- [from_html](evennia.utils.prettytable#from_html)
- [from_html_one](evennia.utils.prettytable#from_html_one)
- [main](evennia.utils.prettytable#main)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - newobject
    - _**[PrettyTable](evennia.utils.prettytable#prettytable)**_
  - imap
  - izip
- Sequence
  - newrange
- ParserBase
  - HTMLParser
    - _**[TableHandler](evennia.utils.prettytable#tablehandler)**_

-------------------

### from_csv
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1366)]

```python
from_csv(fp, field_names=None, **kwargs)
```





### from_db_cursor
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1383)]

```python
from_db_cursor(cursor, **kwargs)
```





### from_html
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1458)]

```python
from_html(html_code, **kwargs)
```


 > Generates a list of PrettyTables from a string of HTML code. Each <table> in
 > the HTML becomes one PrettyTable object.


### from_html_one
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1468)]

```python
from_html_one(html_code, **kwargs)
```


 > Generates a PrettyTables from a string of HTML code which contains only a
 > single <table>


### main
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1485)]

```python
main()
```






-------------------

## PrettyTable
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L109)]





#### PrettyTable.align
 


#### PrettyTable.attributes
 
 > A dictionary of HTML attribute name/value pairs to be included in the <table> tag when printing HTML

 > Arguments:

 > attributes - dictionary of attributes

#### PrettyTable.border
 
 > Controls printing of border around table

 > Arguments:

 > border - print a border around the table (True or False)

#### PrettyTable.end
 
 > End index of the range of rows to print

 > Arguments:

 > end - index of last data row to include in output PLUS ONE (list slice style)

#### PrettyTable.field_names
 


#### PrettyTable.fields
 
 > List or tuple of field names to include in displays

 > Arguments:

 > fields - list or tuple of field names to include in displays

#### PrettyTable.float_format
 
 > Controls formatting of floating point data
 > Arguments:

 > float_format - floating point format string

#### PrettyTable.format
 
 > Controls whether or not HTML tables are formatted to match styling options

 > Arguments:

 > format - True or False

#### PrettyTable.header
 
 > Controls printing of table header with field names

 > Arguments:

 > header - print a header showing field names (True or False)

#### PrettyTable.header_style
 
 > Controls stylisation applied to field names in header

 > Arguments:

 > header_style - stylisation to apply to field names in header ("cap", "title", "upper", "lower" or None)

#### PrettyTable.horizontal_char
 
 > The charcter used when printing table borders to draw horizontal lines

 > Arguments:

 > horizontal_char - single character string used to draw horizontal lines

#### PrettyTable.hrules
 
 > Controls printing of horizontal rules after rows

 > Arguments:

 > hrules - horizontal rules style.  Allowed values: FRAME, ALL, HEADER, NONE

#### PrettyTable.int_format
 
 > Controls formatting of integer data
 > Arguments:

 > int_format - integer format string

#### PrettyTable.junction_char
 
 > The charcter used when printing table borders to draw line junctions

 > Arguments:

 > junction_char - single character string used to draw line junctions

#### PrettyTable.left_padding_width
 
 > The number of empty spaces between a column's left edge and its content

 > Arguments:

 > left_padding - number of spaces, must be a positive integer

#### PrettyTable.max_width
 


#### PrettyTable.padding_width
 
 > The number of empty spaces between a column's edge and its content

 > Arguments:

 > padding_width - number of spaces, must be a positive integer

#### PrettyTable.print_empty
 
 > Controls whether or not empty tables produce a header and frame or just an empty string

 > Arguments:

 > print_empty - True or False

#### PrettyTable.reversesort
 
 > Controls direction of sorting (ascending vs descending)

 > Arguments:

 > reveresort - set to True to sort by descending order, or False to sort by ascending order

#### PrettyTable.right_padding_width
 
 > The number of empty spaces between a column's right edge and its content

 > Arguments:

 > right_padding - number of spaces, must be a positive integer

#### PrettyTable.sort_key
 
 > Sorting key function, applied to data points before sorting

 > Arguments:

 > sort_key - a function which takes one argument and returns something to be sorted

#### PrettyTable.sortby
 
 > Name of field by which to sort rows

 > Arguments:

 > sortby - field name to sort by

#### PrettyTable.start
 
 > Start index of the range of rows to print

 > Arguments:

 > start - index of first data row to include in output

#### PrettyTable.valign
 


#### PrettyTable.vertical_char
 
 > The charcter used when printing table borders to draw vertical lines

 > Arguments:

 > vertical_char - single character string used to draw vertical lines

#### PrettyTable.vrules
 
 > Controls printing of vertical rules between columns

 > Arguments:

 > vrules - vertical rules style.  Allowed values: FRAME, ALL, NONE


### PrettyTable.wrapper
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L83)]

```python
wrapper(self, *args, **kwargs)
```








### PrettyTable.wrapper
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L83)]

```python
wrapper(self, *args, **kwargs)
```




### PrettyTable.wrapper
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L83)]

```python
wrapper(self, *args, **kwargs)
```




### PrettyTable.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L897)]

```python
clear(self)
```


 > Delete all rows and field names from the table, maintaining nothing but styling options

### PrettyTable.clear_rows
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L891)]

```python
clear_rows(self)
```


 > Delete all rows from the table but keep the current field names

### PrettyTable.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L909)]

```python
copy(self)
```




### PrettyTable.del_row
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L853)]

```python
del_row(self, row_index)
```


 > Delete a row to the table

 > Arguments:

 > row_index - The index of the row you want to delete.  Indexing starts at 0.

### PrettyTable.get_html_string
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1189)]

```python
get_html_string(self, **kwargs)
```


 > Return string representation of HTML formatted version of table in current state.

 > Arguments:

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L979)]

```python
get_string(self, **kwargs)
```


 > Return string representation of table in current state.

 > Arguments:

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L776)]

```python
set_style(self, style)
```






-------------------

## TableHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1392)]






### TableHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1394)]

```python
__init__(self, **kwargs)
```








### TableHandler.generate_table
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1431)]

```python
generate_table(self, rows)
```


 > Generates from a list of rows a PrettyTable object.

### TableHandler.handle_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1428)]

```python
handle_data(self, data)
```




### TableHandler.handle_endtag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1410)]

```python
handle_endtag(self, tag)
```




### TableHandler.handle_starttag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1405)]

```python
handle_starttag(self, tag, attrs)
```




### TableHandler.make_fields_unique
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1449)]

```python
make_fields_unique(self, fields)
```


 > iterates over the row and make each field unique





