
**Source:** [evennia/utils/ansi.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L0) | **[^up](evennia.utils)**

-------------------

ANSI - Gives colour to text.

Use the codes defined in ANSIPARSER in your text
to apply colour to text according to the ANSI standard.

Examples:
 This is |rRed text|n and this is normal again.

Mostly you should not need to call parse_ansi() explicitly;
it is run by Evennia just before returning data to/from the
user.  Depreciated example forms are available by extending
the ansi mapping.

-------------------

**Module global variables**

- **ANSI_BEEP**
- **ANSI_ESCAPE**
- **ANSI_NORMAL**
- **ANSI_UNDERLINE**
- **ANSI_HILITE**
- **ANSI_UNHILITE**
- **ANSI_BLINK**
- **ANSI_INVERSE**
- **ANSI_INV_HILITE**
- **ANSI_INV_BLINK**
- **ANSI_BLINK_HILITE**
- **ANSI_INV_BLINK_HILITE**
- **ANSI_BLACK**
- **ANSI_RED**
- **ANSI_GREEN**
- **ANSI_YELLOW**
- **ANSI_BLUE**
- **ANSI_MAGENTA**
- **ANSI_CYAN**
- **ANSI_WHITE**
- **ANSI_BACK_BLACK**
- **ANSI_BACK_RED**
- **ANSI_BACK_GREEN**
- **ANSI_BACK_YELLOW**
- **ANSI_BACK_BLUE**
- **ANSI_BACK_MAGENTA**
- **ANSI_BACK_CYAN**
- **ANSI_BACK_WHITE**
- **ANSI_RETURN**
- **ANSI_TAB**
- **ANSI_SPACE**
- **ANSI_ESCAPES**
- **ANSI_PARSER**

-------------------

**Module functions**

- [parse_ansi](evennia.utils.ansi#parse_ansi)
- [raw](evennia.utils.ansi#raw)
- [strip_ansi](evennia.utils.ansi#strip_ansi)
- [strip_raw_ansi](evennia.utils.ansi#strip_raw_ansi)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict
  - OrderedDict
- object
  - range
  - _**[ANSIParser](evennia.utils.ansi#ansiparser)**_
- str
  - _**[ANSIString](evennia.utils.ansi#ansistring)**_
- type
  - _**[ANSIMeta](evennia.utils.ansi#ansimeta)**_

-------------------

### parse_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L469)]

```python
parse_ansi(string, strip_ansi=False, parser=<evennia.utils.ansi.ANSIParser object at 0x7fb77e022940>, \
    xterm256=False, mxp=False)
```


 *Parses a string, subbing color codes as needed.*

#### Args:
 - **string** (str):  The string to parse.
 - **strip_ansi** (bool, optional):  Strip all ANSI sequences.
 - **parser** (ansi.AnsiParser, optional):  A parser instance to use.
 - **xterm256** (bool, optional):  Support xterm256 or not.
 - **mxp** (bool, optional):  Support MXP markup or not.

#### Returns:
 - **string** (str):  The parsed string.


### raw
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L519)]

```python
raw(string)
```


 *Escapes a string into a form which won't be colorized by the ansi*
 *parser.*

#### Returns:
 - **string** (str):  The raw, escaped string.


### strip_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L487)]

```python
strip_ansi(string, parser=<evennia.utils.ansi.ANSIParser object at 0x7fb77e022940>)
```


 *Strip all ansi from the string. This handles the Evennia-specific*
 *markup.*

#### Args:
 - **string** (str):  The string to strip.
 - **parser** (ansi.AnsiParser, optional):  The parser to use.

#### Returns:
 - **string** (str):  The stripped string.


### strip_raw_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L503)]

```python
strip_raw_ansi(string, parser=<evennia.utils.ansi.ANSIParser object at 0x7fb77e022940>)
```


 *Remove raw ansi codes from string. This assumes pure*
 *ANSI-bytecodes in the string.*

#### Args:
 - **string** (str):  The string to parse.
 - **parser** (bool, optional):  The parser to use.

#### Returns:
 - **string** (str):  the stripped string.



-------------------

## ANSIMeta
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L611)]


 *Many functions on ANSIString are just light wrappers around the string*
 *base class. We apply them here, as part of the classes construction.*



### ANSIMeta.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L617)]

```python
__init__(cls, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ANSIParser
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L80)]


 *A class that parses ANSI markup*
 *to ANSI command sequences*

 *We also allow to escape colour codes*
 *by prepending with a \ for xterm256,*
 *an extra | for Merc-style codes*









-------------------

## ANSIString
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L633)]


 *Unicode-like object that is aware of ANSI codes.*

 *This class can be used nearly identically to strings, in that it will*
 *report string length, handle slices, etc, much like a string object*
 *would. The methods should be used identically as string methods are.*

 *There is at least one exception to this (and there may be more, though*
 *they have not come up yet). When using ''.join() or u''.join() on an*
 *ANSIString, color information will get lost. You must use*
 *ANSIString('').join() to preserve color information.*

 *This implementation isn't perfectly clean, as it doesn't really have an*
 *understanding of what the codes mean in order to eliminate*
 *redundant characters-- though cleaning up the strings might end up being*
 *inefficient and slow without some C code when dealing with larger values.*
 *Such enhancements could be made as an enhancement to ANSI_PARSER*
 *if needed, however.*

 *If one is going to use ANSIString, one should generally avoid converting*
 *away from it until one is about to send information on the wire. This is*
 *because escape sequences in the string may otherwise already be decoded,*
 *and taken literally the second time around.*



### ANSIString.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L725)]

```python
__init__(self, *_, **kwargs)
```


 *When the ANSIString is first initialized, a few internal variables*
 *have to be set.*

 *The first is the parser. It is possible to replace Evennia's standard*
 *ANSI parser with one of your own syntax if you wish, so long as it*
 *implements the same interface.*

 *The second is the _raw_string. This is the original "dumb" string*
 *with ansi escapes that ANSIString represents.*

 *The third thing to set is the _clean_string. This is a string that is*
 *devoid of all ANSI Escapes.*

 *Finally, _code_indexes and _char_indexes are defined. These are lookup*
 *tables for which characters in the raw string are related to ANSI*
 *escapes, and which are for the readable text.*









