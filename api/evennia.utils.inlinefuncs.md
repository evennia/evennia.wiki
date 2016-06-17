
**Source:** [evennia/utils/inlinefuncs.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L0) | **[^up](evennia.utils)**

-------------------

Inline functions (nested form).

This parser accepts nested inlinefunctions on the form

```
$funcname(arg, arg, ...)
```

embedded in any text where any arg can be another $funcname{} call.
This functionality is turned off by default - to activate,
`settings.INLINEFUNC_ENABLED` must be set to `True`.

Each token starts with "$funcname(" where there must be no space
between the $funcname and (. It ends with a matched ending parentesis.
")".

Inside the inlinefunc definition, one can use `\` to escape. This is
mainly needed for escaping commas in flowing text (which would
otherwise be interpreted as an argument separator), or to escape `}`
when not intended to close the function block. Enclosing text in
matched `"""` (triple quotes) or `'''` (triple single-quotes) will
also escape *everything* within without needing to escape individual
characters.

The available inlinefuncs are defined as global-level functions in
modules defined by `settings.INLINEFUNC_MODULES`. They are identified
by their function name (and ignored if this name starts with `_`). They
should be on the following form:

```python
def funcname (*args, **kwargs):
    # ...
```

Here, the arguments given to `$funcname(arg1,arg2)` will appear as the
`*args` tuple. This will be populated by the arguments given to the
inlinefunc in-game - the only part that will be available from
in-game. `**kwargs` are not supported from in-game but are only used
internally by Evennia to make details about the caller available to
the function. The kwarg passed to all functions is `session`, the
Sessionobject for the object seeing the string. This may be `None` if
the string is sent to a non-puppetable object. The inlinefunc should
never raise an exception.

There are two reserved function names:
- "nomatch": This is called if the user uses a functionname that is
    not registered. The nomatch function will get the name of the
    not-found function as its first argument followed by the normal
    arguments to the given function. If not defined the default effect is
    to print `<UNKNOWN>` to replace the unknown function.
- "stackfull": This is called when the maximum nested function stack is reached.
  When this happens, the original parsed string is returned and the result of
  the `stackfull` inlinefunc is appended to the end. By default this is an
  error message.

Error handling:
   Syntax errors, notably not completely closing all inlinefunc
   blocks, will lead to the entire string remaining unparsed.

-------------------

**Module global variables**

- **module**

-------------------

**Module functions**

- [clr](evennia.utils.inlinefuncs#clr)
- [crop](evennia.utils.inlinefuncs#crop)
- [pad](evennia.utils.inlinefuncs#pad)
- [parse_inlinefunc](evennia.utils.inlinefuncs#parse_inlinefunc)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- list (_builtin_)
  - _**[ParseStack](evennia.utils.inlinefuncs#parsestack)**_
- RuntimeError
  - _**[InlinefuncError](evennia.utils.inlinefuncs#inlinefuncerror)**_

-------------------

### clr
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L129)]

```python
clr(*args, **kwargs)
```


 > Inlinefunc. Colorizes nested text.

#### Args:
 - **startclr** (str, optional):  An ANSI color abbreviation without the
  prefix `|`, such as `r` (red foreground) or `[r` (red background).
 - **text** (str, optional):  Text
 - **endclr** (str, optional):  The color to use at the end of the string. Defaults
  to `|n` (reset-color).
#### Kwargs:
 - **session** (Session):  Session object triggering inlinefunc.

#### Example:
`$clr(startclr, text, endclr)`


### crop
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L101)]

```python
crop(*args, **kwargs)
```


 > Inlinefunc. Crops ingoing text to given widths.

#### Args:
 - **text** (str, optional):  Text to crop.
 - **width** (str, optional):  Will be converted to an integer. Width of
  crop in characters.
 - **suffix** (str, optional):  End string to mark the fact that a part
  of the string was cropped. Defaults to `[...]`.
#### Kwargs:
 - **session** (Session):  Session performing the crop.

#### Example:
`$crop(text, width=78, suffix='[...]')`


### pad
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L70)]

```python
pad(*args, **kwargs)
```


 > Inlinefunc. Pads text to given width.

#### Args:
 - **text** (str, optional):  Text to pad.
 - **width** (str, optional):  Will be converted to integer. Width
  of padding.
 - **align** (str, optional):  Alignment of padding; one of 'c', 'l' or 'r'.
 - **fillchar** (str, optional):  Character used for padding. Defaults to a space.

#### Kwargs:
 - **session** (Session):  Session performing the pad.

#### Example:
`$pad(text, width, align, fillchar)`


### parse_inlinefunc
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L250)]

```python
parse_inlinefunc(string, strip=False, **kwargs)
```


 > Parse the incoming string.

#### Args:
 - **string** (str):  The incoming string to parse.
 - **strip** (bool, optional):  Whether to strip function calls rather than
  execute them.
#### Kwargs:
 - **session** (Session):  This is sent to this function by Evennia when triggering
  it. It is passed to the inlinefunc.
 - **kwargs** (any):  All other kwargs are also passed on to the inlinefunc.



-------------------

## InlinefuncError
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L247)]












-------------------

## ParseStack
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L208)]


 > Custom stack that always concatenates strings together when the
 > strings are added next to one another. Tuples are stored
 > separately and None is used to mark that a string should be broken
 > up into a new chunk. Below is the resulting stack after separately
 > appending 3 strings, None, 2 strings, a tuple and finally 2
 > strings:

 > [string + string + string,
 > None
 > string + string,
 > tuple,
 > string + string]



### ParseStack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L224)]

```python
__init__(self, *args, **kwargs)
```








### ParseStack.append
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L231)]

```python
append(self, item)
```


 > The stack will merge strings, add other things as normal





