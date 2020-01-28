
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
- [initialize_nick_templates](evennia.utils.inlinefuncs#initialize_nick_templates)
- [nomatch](evennia.utils.inlinefuncs#nomatch)
- [null](evennia.utils.inlinefuncs#null)
- [pad](evennia.utils.inlinefuncs#pad)
- [parse_inlinefunc](evennia.utils.inlinefuncs#parse_inlinefunc)
- [parse_nick_template](evennia.utils.inlinefuncs#parse_nick_template)
- [space](evennia.utils.inlinefuncs#space)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- RuntimeError
  - _**[InlinefuncError](evennia.utils.inlinefuncs#inlinefuncerror)**_
- ValueError
  - _**[NickTemplateInvalid](evennia.utils.inlinefuncs#nicktemplateinvalid)**_
- list
  - _**[ParseStack](evennia.utils.inlinefuncs#parsestack)**_

-------------------

### clr
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L152)]

```python
clr(*args, **kwargs)
```


 *Inlinefunc. Colorizes nested text.*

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L104)]

```python
crop(*args, **kwargs)
```


 *Inlinefunc. Crops ingoing text to given widths.*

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


### initialize_nick_templates
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L509)]

```python
initialize_nick_templates(in_template, out_template)
```


 *Initialize the nick templates for matching and remapping a string.*

#### Args:
 - **in_template** (str):  The template to be used for nick recognition.
 - **out_template** (str):  The template to be used to replace the string
  matched by the in_template.

#### Returns:
 - **regex** (regex):  Regex to match against strings
 - **template** (str):  Template with markers {arg1}, {arg2}, etc for
  replacement using the standard .format method.

#### Raises:
 - **NickTemplateInvalid**:  If the in/out template does not have a matching
  number of $args.


### nomatch
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L187)]

```python
nomatch(name, *args, **kwargs)
```


 *Default implementation of nomatch returns the function as-is as a string.*


### null
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L183)]

```python
null(*args, **kwargs)
```





### pad
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L73)]

```python
pad(*args, **kwargs)
```


 *Inlinefunc. Pads text to given width.*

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L314)]

```python
parse_inlinefunc(string, strip=False, available_funcs=None, \
    stacktrace=False, **kwargs)
```


 *Parse the incoming string.*

#### Args:
 - **string** (str):  The incoming string to parse.
 - **strip** (bool, optional):  Whether to strip function calls rather than
  execute them.
 - **available_funcs** (dict, optional):  Define an alternative source of functions to parse for.
  If unset, use the functions found through `settings.INLINEFUNC_MODULES`.
 - **stacktrace** (bool, optional):  If set, print the stacktrace to log.
#### Kwargs:
 - **session** (Session):  This is sent to this function by Evennia when triggering
  it. It is passed to the inlinefunc.
 - **kwargs** (any):  All other kwargs are also passed on to the inlinefunc.


### parse_nick_template
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L545)]

```python
parse_nick_template(string, template_regex, outtemplate)
```


 *Parse a text using a template and map it to another template*

#### Args:
 - **string** (str):  The input string to processj
 - **template_regex** (regex):  A template regex created with
  initialize_nick_template.
 - **outtemplate** (str):  The template to which to map the matches
  produced by the template_regex. This should have $1, $2,
  etc to match the regex.


### space
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L132)]

```python
space(*args, **kwargs)
```


 *Inlinefunc. Inserts an arbitrary number of spaces. Defaults to 4 spaces.*

#### Args:
 - **spaces** (int, optional):  The number of spaces to insert.

#### Kwargs:
 - **session** (Session):  Session performing the crop.

#### Example:
`$space(20)`



-------------------

## InlinefuncError
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L310)]


 *Unspecified run-time error.*









-------------------

## NickTemplateInvalid
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L505)]


 *Inappropriate argument value (of correct type).*









-------------------

## ParseStack
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L260)]


 *Custom stack that always concatenates strings together when the*
 *strings are added next to one another. Tuples are stored*
 *separately and None is used to mark that a string should be broken*
 *up into a new chunk. Below is the resulting stack after separately*
 *appending 3 strings, None, 2 strings, a tuple and finally 2*
 *strings:*

 *[string + string + string,*
 *None*
 *string + string,*
 *tuple,*
 *string + string]*



### ParseStack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/inlinefuncs.py#L277)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









