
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

- **ANSI_BLINK**
- **ANSI_BLUE**
- **ANSI_BACK_RED**
- **ANSI_BLINK_HILITE**
- **ANSI_UNDERLINE**
- **ANSI_BACK_WHITE**
- **ANSI_BEEP**
- **ANSI_YELLOW**
- **ANSI_SPACE**
- **ANSI_INVERSE**
- **ANSI_RETURN**
- **ANSI_NORMAL**
- **ANSI_INV_BLINK_HILITE**
- **ANSI_BACK_MAGENTA**
- **ANSI_CYAN**
- **ANSI_WHITE**
- **ANSI_HILITE**
- **ANSI_BACK_CYAN**
- **ANSI_UNHILITE**
- **ANSI_TAB**
- **ANSI_ESCAPES**
- **ANSI_MAGENTA**
- **ANSI_BACK_BLUE**
- **ANSI_GREEN**
- **ANSI_PARSER**
- **ANSI_BACK_GREEN**
- **ANSI_BACK_YELLOW**
- **ANSI_RED**
- **ANSI_INV_HILITE**
- **ANSI_INV_BLINK**
- **ANSI_ESCAPE**
- **ANSI_BLACK**
- **ANSI_BACK_BLACK**

-------------------

**Module functions**

- [parse_ansi](evennia.utils.ansi#parse_ansi)
- [raw](evennia.utils.ansi#raw)
- [strip_ansi](evennia.utils.ansi#strip_ansi)
- [strip_raw_ansi](evennia.utils.ansi#strip_raw_ansi)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - OrderedDict
- object (_builtin_)
  - newobject
    - _**[ANSIParser](evennia.utils.ansi#ansiparser)**_
- type (_builtin_)
  - _**[ANSIMeta](evennia.utils.ansi#ansimeta)**_
- unicode (_builtin_)
  - _**[ANSIString](evennia.utils.ansi#ansistring)**_
- Sequence
  - newrange

-------------------

### parse_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L469)]

```python
parse_ansi(string, strip_ansi=False, parser=<evennia.utils.ansi.ANSIParser object at 0x7f0adf083b50>, \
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
strip_ansi(string, parser=<evennia.utils.ansi.ANSIParser object at 0x7f0adf083b50>)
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
strip_raw_ansi(string, parser=<evennia.utils.ansi.ANSIParser object at 0x7f0adf083b50>)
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L614)]


 *Many functions on ANSIString are just light wrappers around the unicode*
 *base class. We apply them here, as part of the classes construction.*



### ANSIMeta.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L620)]

```python
__init__(cls, *args, **kwargs)
```










-------------------

## ANSIParser
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L80)]


 *A class that parses ANSI markup*
 *to ANSI command sequences*

 *We also allow to escape colour codes*
 *by prepending with a \ for xterm256,*
 *an extra | for Merc-style codes*







### ANSIParser.parse_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L386)]

```python
parse_ansi(self, string, strip_ansi=False, xterm256=False, mxp=False)
```


 *Parses a string, subbing color codes according to the stored*
 *mapping.*

#### Args:
 - **string** (str):  The string to parse.
 - **strip_ansi** (boolean, optional):  Strip all found ansi markup.
 - **xterm256** (boolean, optional):  If actually using xterm256 or if
  these values should be converted to 16-color ANSI.
 - **mxp** (boolean, optional):  Parse MXP commands in string.

#### Returns:
 - **string** (str):  The parsed string.

### ANSIParser.strip_mxp
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L373)]

```python
strip_mxp(self, string)
```


 *Strips all MXP codes from a string.*

#### Args:
 - **string** (str):  The string to strip.

#### Returns:
 - **string** (str):  The processed string.

### ANSIParser.strip_raw_codes
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L360)]

```python
strip_raw_codes(self, string)
```


 *Strips raw ANSI codes from a string.*

#### Args:
 - **string** (str):  The string to strip.

#### Returns:
 - **string** (str):  The processed string.

### ANSIParser.sub_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L211)]

```python
sub_ansi(self, ansimatch)
```


 *Replacer used by `re.sub` to replace ANSI*
 *markers with correct ANSI sequences*

#### Args:
 - **ansimatch** (re.matchobject):  The match.

#### Returns:
 - **processed** (str):  The processed match string.

### ANSIParser.sub_brightbg
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L225)]

```python
sub_brightbg(self, ansimatch)
```


 *Replacer used by `re.sub` to replace ANSI*
 *bright background markers with Xterm256 replacement*

#### Args:
 - **ansimatch** (re.matchobject):  The match.

#### Returns:
 - **processed** (str):  The processed match string.

### ANSIParser.sub_xterm256
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L239)]

```python
sub_xterm256(self, rgbmatch, use_xterm256=False, color_type="fg")
```


 *This is a replacer method called by `re.sub` with the matched*
 *tag. It must return the correct ansi sequence.*

 *It checks `self.do_xterm256` to determine if conversion*
 *to standard ANSI should be done or not.*

#### Args:
 - **rgbmatch** (re.matchobject):  The match.
 - **use_xterm256** (bool, optional):  Don't convert 256-colors to 16.
 - **color_type** (str):  One of 'fg', 'bg', 'gfg', 'gbg'.

#### Returns:
 - **processed** (str):  The processed match string.



-------------------

## ANSIString
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L636)]


 *Unicode-like object that is aware of ANSI codes.*

 *This class can be used nearly identically to unicode, in that it will*
 *report string length, handle slices, etc, much like a unicode or*
 *string object would. The methods should be used identically as unicode*
 *methods are.*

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L739)]

```python
__init__(self, *_, **kwargs)
```


 *When the ANSIString is first initialized, a few internal variables*
 *have to be set.*

 *The first is the parser. It is possible to replace Evennia's standard*
 *ANSI parser with one of your own syntax if you wish, so long as it*
 *implements the same interface.*

 *The second is the _raw_string. It should be noted that the ANSIStrings*
 *are unicode based. This seemed more reasonable than basing it off of*
 *the string class, because if someone were to use a unicode character,*
 *the benefits of knowing the indexes of the ANSI characters would be*
 *negated by the fact that a character within the string might require*
 *more than one byte to be represented. The raw string is, then, a*
 *unicode object rather than a true encoded string. If you need the*
 *encoded string for sending over the wire, try using the .encode()*
 *method.*

 *The third thing to set is the _clean_string. This is a unicode object*
 *that is devoid of all ANSI Escapes.*

 *Finally, _code_indexes and _char_indexes are defined. These are lookup*
 *tables for which characters in the raw string are related to ANSI*
 *escapes, and which are for the readable text.*





### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L538)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.clean
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L905)]

```python
clean(self)
```


 *Return a unicode object without the ANSI escapes.*

#### Returns:
 - **clean_string** (unicode):  A unicode object with no ANSI escapes.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L570)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L570)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L570)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L570)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.join
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1235)]

```python
join(self, iterable)
```


 *Joins together strings in an iterable, using this string between each*
 *one.*

#### NOTE: This should always be used for joining strings when ANSIStrings
  are involved. Otherwise color information will be discarded by
  python, due to details in the C implementation of unicode strings.

#### Args:
 - **iterable** (list of strings):  A list of strings to join together
#### Returns:
 - **result** (ANSIString):  A single string with all of the iterable's
  contents concatenated, with this string between each. For
#### example:
          ANSIString(', ').join(['up', 'right', 'left', 'down'])
 *...Would return:*
          ANSIString('up, right, left, down')

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L538)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.lstrip
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1172)]

```python
lstrip(self, chars=None)
```


 *Strip from the left, taking ANSI markers into account.*

#### Args:
 - **chars** (str, optional):  A string containing individual characters
  to strip off of the left end of the string. By default, any
  blank spaces are trimmed.
#### Returns:
 - **result** (ANSIString):  A new ANSIString with the left end trimmed of
  the relevant characters.

### ANSIString.partition
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L925)]

```python
partition(self, sep, reverse=False)
```


 *Splits once into three sections (with the separator being the middle section)*

 *We use the same techniques we used in split() to make sure each are*
 *colored.*

#### Args:
 - **sep** (str):  The separator to split the string on.
 - **reverse** (boolean):  Whether to split the string on the last
  occurrence of the separator rather than the first.
#### Returns:
 - **result** (tuple): 
 - **prefix** (ANSIString):  The part of the string before the
  separator
 - **sep** (ANSIString):  The separator itself
 - **postfix** (ANSIString):  The part of the string after the
  separator.

### ANSIString.raw
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L915)]

```python
raw(self)
```


 *Return a unicode object with the ANSI escapes.*

#### Returns:
 - **raw** (unicode):  A unicode object with the raw ANSI escape sequences.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L570)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L538)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.rsplit
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1078)]

```python
rsplit(self, by=None, maxsplit=-1)
```


 *Like split, but starts from the end of the string rather than the*
 *beginning.*

 *Stolen from PyPy's pure Python string implementation, tweaked for*
 *ANSIString.*

 *PyPy is distributed under the MIT licence.*
 *http://opensource.org/licenses/MIT*

#### Args:
 - **by** (str):  A string to search for which will be used to split
  the string. For instance, ',' for 'Hello,world' would
  result in ['Hello', 'world']
 - **maxsplit** (int):  The maximum number of times to split the string.
  For example, a maxsplit of 2 with a by of ',' on the string
  'Hello,world,test,string' would result in
  ['Hello,world', 'test', 'string']
#### Returns:
 - **result** (list of ANSIStrings):  A list of ANSIStrings derived from
  this string.

### ANSIString.rstrip
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1205)]

```python
rstrip(self, chars=None)
```


 *Strip from the right, taking ANSI markers into account.*

#### Args:
 - **chars** (str, optional):  A string containing individual characters
  to strip off of the right end of the string. By default, any
  blank spaces are trimmed.
#### Returns:
 - **result** (ANSIString):  A new ANSIString with the right end trimmed of
  the relevant characters.

### ANSIString.split
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1031)]

```python
split(self, by=None, maxsplit=-1)
```


 *Splits a string based on a separator.*

 *Stolen from PyPy's pure Python string implementation, tweaked for*
 *ANSIString.*

 *PyPy is distributed under the MIT licence.*
 *http://opensource.org/licenses/MIT*

#### Args:
 - **by** (str):  A string to search for which will be used to split
  the string. For instance, ',' for 'Hello,world' would
  result in ['Hello', 'world']
 - **maxsplit** (int):  The maximum number of times to split the string.
  For example, a maxsplit of 2 with a by of ',' on the string
  'Hello,world,test,string' would result in
  ['Hello', 'world', 'test,string']
#### Returns:
 - **result** (list of ANSIStrings):  A list of ANSIStrings derived from
  this string.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L559)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.strip
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1126)]

```python
strip(self, chars=None)
```


 *Strip from both ends, taking ANSI markers into account.*

#### Args:
 - **chars** (str, optional):  A string containing individual characters
  to strip off of both ends of the string. By default, any blank
  spaces are trimmed.
#### Returns:
 - **result** (ANSIString):  A new ANSIString with the ends trimmed of the
  relevant characters.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```








