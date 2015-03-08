
**Source:** [evennia/utils/prettytable.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L0) | **[^up](evennia.utils)**

-------------------

No documentation was found for this module.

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1365)]

```python
from_csv(fp, field_names=None, **kwargs)
```





### from_db_cursor
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1385)]

```python
from_db_cursor(cursor=None, **kwargs)
```





### from_html
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1460)]

```python
from_html(html_code=None, **kwargs)
```


 > Generates a list of PrettyTables from a string of HTML code. Each <table> in
 > the HTML becomes one PrettyTable object.


### from_html_one
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1470)]

```python
from_html_one(html_code=None, **kwargs)
```


 > Generates a PrettyTables from a string of HTML code which contains only a
 > single <table>


### main
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1487)]

```python
main()
```






-------------------

## PrettyTable
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L106)]




('PrettyTable', '### PrettyTable.wrapper\n[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L80)]\n\n```python\nwrapper(self, *args, **kwargs)\n```\n\n\n\n\n')


 - **align**
 - **attributes**
 - **border**
 - **end**
 - **field_names**
 - **fields**
 - **float_format**
 - **format**
 - **header**
 - **header_style**
 - **horizontal_char**
 - **hrules**
 - **int_format**
 - **junction_char**
 - **left_padding_width**
 - **max_width**
 - **padding_width**
 - **print_empty**
 - **reversesort**
 - **right_padding_width**
 - **sort_key**
 - **sortby**
 - **start**
 - **valign**
 - **vertical_char**
 - **vrules**



### PrettyTable.wrapper
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L80)]

```python
wrapper(self, *args, **kwargs)
```




### PrettyTable.wrapper
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L80)]

```python
wrapper(self, *args, **kwargs)
```




### PrettyTable.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L894)]

```python
clear(self)
```


 > Delete all rows and field names from the table, maintaining nothing but styling options

### PrettyTable.clear_rows
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L888)]

```python
clear_rows(self)
```


 > Delete all rows from the table but keep the current field names

### PrettyTable.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L906)]

```python
copy(self)
```




### PrettyTable.del_row
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L850)]

```python
del_row(self, row_index=None)
```


 > Delete a row to the table

 > Arguments:

 > row_index - The index of the row you want to delete.  Indexing starts at 0.

### PrettyTable.get_html_string
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1188)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L976)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L773)]

```python
set_style(self, style=None)
```






-------------------

## TableHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1394)]




('TableHandler', '### TableHandler.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1396)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n\n\n')





### TableHandler.generate_table
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1433)]

```python
generate_table(self, rows=None)
```


 > Generates from a list of rows a PrettyTable object.

### TableHandler.handle_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1430)]

```python
handle_data(self, data=None)
```




### TableHandler.handle_endtag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1412)]

```python
handle_endtag(self, tag=None)
```




### TableHandler.handle_starttag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1407)]

```python
handle_starttag(self, tag, attrs=None)
```




### TableHandler.make_fields_unique
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/prettytable.py#L1451)]

```python
make_fields_unique(self, fields=None)
```


 > iterates over the row and make each field unique





