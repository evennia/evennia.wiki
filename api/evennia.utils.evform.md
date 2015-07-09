
**Source:** [evennia/utils/evform.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/evform.py#L0) | **[^up](evennia.utils)**

-------------------

EvForm - a way to create advanced ASCII forms

This is intended for creating advanced ASCII game forms, such as a
large pretty character sheet or info document.

The system works on the basis of a readin template that is given in a
separate Python file imported into the handler. This file contains
some optional settings and a string mapping out the form. The template
has markers in it to denounce fields to fill. The markers map the
absolute size of the field and will be filled with an `evtable.EvCell`
object when displaying the form.

Note, when printing examples with ANSI color, you need to wrap
the output in `unicode()`, such as `print unicode(form)`. This is
due to a bug in the Python parser and the `print` statement.


Example of input file `testform.py`:

```python
FORMCHAR = "x"
TABLECHAR = "c"

FORM = '''
.------------------------------------------------.
|                                                |
|  Name: xxxxx1xxxxx    Player: xxxxxxx2xxxxxxx  |
|        xxxxxxxxxxx                             |
|                                                |
 >----------------------------------------------<
|                                                |
| Desc:  xxxxxxxxxxx    STR: x4x    DEX: x5x     |
|        xxxxx3xxxxx    INT: x6x    STA: x7x     |
|        xxxxxxxxxxx    LUC: x8x    MAG: x9x     |
|                                                |
 >----------------------------------------------<
|          |                                     |
| cccccccc | ccccccccccccccccccccccccccccccccccc |
| cccccccc | ccccccccccccccccccccccccccccccccccc |
| cccAcccc | ccccccccccccccccccccccccccccccccccc |
| cccccccc | ccccccccccccccccccccccccccccccccccc |
| cccccccc | cccccccccccccccccBccccccccccccccccc |
|          |                                     |
-------------------------------------------------
'''
```

The first line of the `FORM` string is ignored. The forms and table
markers must mark out complete, unbroken rectangles, each containing
one embedded single-character identifier (so the smallest element
possible is a 3-character wide form). The identifier can be any
character except for the `FORM_CHAR` and `TABLE_CHAR` and some of the
common ASCII-art elements, like space, `_` `|` `*` etc (see
`INVALID_FORMCHARS` in this module). Form Rectangles can have any size,
but must be separated from each other by at least one other
character's width.


Use as follows:

```python
    import evform

    # create a new form from the template
    form = evform.EvForm("path/to/testform.py")

    (MudForm can also take a dictionary holding
     the required keys FORMCHAR, TABLECHAR and FORM)

    # add data to each tagged form cell
    form.map(cells={1: "Tom the Bouncer",
                    2: "Griatch",
                    3: "A sturdy fellow",
                    4: 12,
                    5: 10,
                    6:  5,
                    7: 18,
                    8: 10,
                    9:  3})
    # create the EvTables
    tableA = evform.EvTable("HP","MV","MP",
                               table=[["**"], ["*****"], ["***"]],
                               border="incols")
    tableB = evform.EvTable("Skill", "Value", "Exp",
                               table=[["Shooting", "Herbalism", "Smithing"],
                                      [12,14,9],["550/1200", "990/1400", "205/900"]],
                               border="incols")
    # add the tables to the proper ids in the form
    form.map(tables={"A": tableA,
                     "B": tableB}

    # unicode is required since the example contains non-ascii characters
    print unicode(form)
```

This produces the following result:

```
.------------------------------------------------.
|                                                |
|  Name: Tom the        Player: Griatch          |
|        Bouncer                                 |
|                                                |
 >----------------------------------------------<
|                                                |
| Desc:  A sturdy       STR: 12     DEX: 10      |
|        fellow         INT: 5      STA: 18      |
|                       LUC: 10     MAG: 3       |
|                                                |
 >----------------------------------------------<
|          |                                     |
| HP|MV|MP | Skill      |Value      |Exp         |
| ~~+~~+~~ | ~~~~~~~~~~~+~~~~~~~~~~~+~~~~~~~~~~~ |
| **|**|** | Shooting   |12         |550/1200    |
|   |**|*  | Herbalism  |14         |990/1400    |
|   |* |   | Smithing   |9          |205/900     |
|          |                                     |
 ------------------------------------------------
```

The marked forms have been replaced with EvCells of text and with
EvTables. The form can be updated by simply re-applying `form.map()`
with the updated data.

When working with the template ASCII file, you can use `form.reload()`
to re-read the template and re-apply all existing mappings.

Each component is restrained to the width and height specified by the
template, so it will resize to fit (or crop text if the area is too
small for it). If you try to fit a table into an area it cannot fit
into (when including its borders and at least one line of text), the
form will raise an error.

-------------------

**Module global variables**

- **INVALID_FORMCHARS**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - _**[EvForm](evennia.utils.evform#evform)**_
  - [EvCell](evennia.utils.evtable#evcell)
  - [EvTable](evennia.utils.evtable#evtable)
- unicode (_builtin_)
  - [ANSIString](evennia.utils.ansi#ansistring)

-------------------

*No functions found.*

-------------------

## EvForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/evform.py#L159)]


 > This object is instantiated with a text file and parses
 > it for rectangular form fields. It can then be fed a
 > mapping so as to populate the fields with fixed-width
 > EvCell or Tables.



### EvForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/evform.py#L167)]

```python
__init__(self, filename=None, cells=None, tables=None, form=None, **kwargs)
```


 > Initiate the form

 > keywords:
  filename - path to template file
  form - dictionary of {"CELLCHAR":char,
  "TABLECHAR":char,
  "FORM":templatestring}
  if this is given, filename is not read.
  cells - a dictionary mapping of {id:text}
  tables -  dictionary mapping of {id:EvTable}

 > other kwargs are fed as options to the EvCells and EvTables
 > (see `evtable.EvCell` and `evtable.EvTable` for more info).





### EvForm.map
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/evform.py#L351)]

```python
map(self, cells=None, tables=None, **kwargs)
```


 > Add mapping for form.

 > cells - a dictionary of {identifier:celltext}
 > tables - a dictionary of {identifier:table}

 > kwargs will be forwarded to tables/cells. See
 > evtable.EvCell and evtable.EvTable for info.

### EvForm.reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/evform.py#L374)]

```python
reload(self, filename=None, form=None, **kwargs)
```


 > Creates the form from a stored file name





