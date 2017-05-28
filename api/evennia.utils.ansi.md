
**Source:** [evennia/utils/ansi.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L0) | **[^up](evennia.utils)**

-------------------

ANSI - Gives colour to text.

Use the codes defined in ANSIPARSER in your text
to apply colour to text according to the ANSI standard.

Examples:
 This is |rRed text|n and this is normal again.
 This is {rRed text{n and this is normal again.   # soon to be depreciated
 This is %crRed text%cn and this is normal again. # depreciated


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

- [group](evennia.utils.ansi#group)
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

### group
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L554)]

```python
group(lst, n)
```





### parse_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L493)]

```python
parse_ansi(string, strip_ansi=False, parser=<evennia.utils.ansi.ANSIParser object at 0x7f07a1b5af90>, \
    xterm256=False, mxp=False)
```


 > Parses a string, subbing color codes as needed.

#### Args:
 - **string** (str):  The string to parse.
 - **strip_ansi** (bool, optional):  Strip all ANSI sequences.
 - **parser** (ansi.AnsiParser, optional):  A parser instance to use.
 - **xterm256** (bool, optional):  Support xterm256 or not.
 - **mxp** (bool, optional):  Support MXP markup or not.

#### Returns:
 - **string** (str):  The parsed string.


### raw
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L542)]

```python
raw(string)
```


 > Escapes a string into a form which won't be colorized by the ansi
 > parser.

#### Returns:
 - **string** (str):  The raw, escaped string.


### strip_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L511)]

```python
strip_ansi(string, parser=<evennia.utils.ansi.ANSIParser object at 0x7f07a1b5af90>)
```


 > Strip all ansi from the string. This handles the Evennia-specific
 > markup.

#### Args:
 - **string** (str):  The string to strip.
 - **parser** (ansi.AnsiParser, optional):  The parser to use.

#### Returns:
 - **string** (str):  The stripped string.


### strip_raw_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L527)]

```python
strip_raw_ansi(string, parser=<evennia.utils.ansi.ANSIParser object at 0x7f07a1b5af90>)
```


 > Remove raw ansi codes from string. This assumes pure
 > ANSI-bytecodes in the string.

#### Args:
 - **string** (str):  The string to parse.
 - **parser** (bool, optional):  The parser to use.

#### Returns:
 - **string** (str):  the stripped string.



-------------------

## ANSIMeta
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L640)]


 > Many functions on ANSIString are just light wrappers around the unicode
 > base class. We apply them here, as part of the classes construction.



### ANSIMeta.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L646)]

```python
__init__(cls, *args, **kwargs)
```










-------------------

## ANSIParser
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L78)]


 > A class that parses ANSI markup
 > to ANSI command sequences

 > We also allow to escape colour codes
 > by prepending with a \ for xterm256,
 > an extra | for Merc-style codes







### ANSIParser.parse_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L255)]

```python
parse_ansi(self, string, strip_ansi=False, xterm256=False, mxp=False)
```


 > Parses a string, subbing color codes according to the stored
 > mapping.

#### Args:
 - **string** (str):  The string to parse.
 - **strip_ansi** (boolean, optional):  Strip all found ansi markup.
 - **xterm256** (boolean, optional):  If actually using xterm256 or if
  these values should be converted to 16-color ANSI.
 - **mxp** (boolean, optional):  Parse MXP commands in string.

#### Returns:
 - **string** (str):  The parsed string.

### ANSIParser.strip_mxp
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L242)]

```python
strip_mxp(self, string)
```


 > Strips all MXP codes from a string.

#### Args:
 - **string** (str):  The string to strip.

#### Returns:
 - **string** (str):  The processed string.

### ANSIParser.strip_raw_codes
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L229)]

```python
strip_raw_codes(self, string)
```


 > Strips raw ANSI codes from a string.

#### Args:
 - **string** (str):  The string to strip.

#### Returns:
 - **string** (str):  The processed string.

### ANSIParser.sub_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L88)]

```python
sub_ansi(self, ansimatch)
```


 > Replacer used by `re.sub` to replace ANSI
 > markers with correct ANSI sequences

#### Args:
 - **ansimatch** (re.matchobject):  The match.

#### Returns:
 - **processed** (str):  The processed match string.

### ANSIParser.sub_brightbg
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L102)]

```python
sub_brightbg(self, ansimatch)
```


 > Replacer used by `re.sub` to replace ANSI
 > bright background markers with Xterm256 replacement

#### Args:
 - **ansimatch** (re.matchobject):  The match.

#### Returns:
 - **processed** (str):  The processed match string.

### ANSIParser.sub_xterm256
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L116)]

```python
sub_xterm256(self, rgbmatch, use_xterm256=False)
```


 > This is a replacer method called by `re.sub` with the matched
 > tag. It must return the correct ansi sequence.

 > It checks `self.do_xterm256` to determine if conversion
 > to standard ANSI should be done or not.

#### Args:
 - **rgbmatch** (re.matchobject):  The match.
 - **use_xterm256** (bool, optional):  Don't convert 256-colors to 16.

#### Returns:
 - **processed** (str):  The processed match string.



-------------------

## ANSIString
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L662)]


 > String-like object that is aware of ANSI codes.

 > This isn't especially efficient, as it doesn't really have an
 > understanding of what the codes mean in order to eliminate
 > redundant characters. This could be made as an enhancement to ANSI_PARSER.

 > If one is going to use ANSIString, one should generally avoid converting
 > away from it until one is about to send information on the wire. This is
 > because escape sequences in the string may otherwise already be decoded,
 > and taken literally the second time around.

 > Please refer to the Metaclass, ANSIMeta, which is used to apply wrappers
 > for several of the methods that need not be defined directly here.



### ANSIString.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L755)]

```python
__init__(self, *_, **kwargs)
```


 > When the ANSIString is first initialized, a few internal variables
 > have to be set.

 > The first is the parser. It is possible to replace Evennia's standard
 > ANSI parser with one of your own syntax if you wish, so long as it
 > implements the same interface.

 > The second is the _raw_string. It should be noted that the ANSIStrings
 > are unicode based. This seemed more reasonable than basing it off of
 > the string class, because if someone were to use a unicode character,
 > the benefits of knowing the indexes of the ANSI characters would be
 > negated by the fact that a character within the string might require
 > more than one byte to be represented. The raw string is, then, a
 > unicode object rather than a true encoded string. If you need the
 > encoded string for sending over the wire, try using the .encode()
 > method.

 > The third thing to set is the _clean_string. This is a unicode object
 > that is devoid of all ANSI Escapes.

 > Finally, _code_indexes and _char_indexes are defined. These are lookup
 > tables for which characters in the raw string are related to ANSI
 > escapes, and which are for the readable text.





### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L623)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L567)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.clean
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L921)]

```python
clean(self)
```


 > Return a unicode object without the ANSI escapes.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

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




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.join
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1181)]

```python
join(self, iterable)
```


 > Joins together strings in an iterable.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L567)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L623)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.lstrip
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1136)]

```python
lstrip(self, chars=None)
```


 > Strip from the left, taking ANSI markers into account.

### ANSIString.partition
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L935)]

```python
partition(self, sep, reverse=False)
```


 > Similar to split, but always creates a tuple with three items:

 > 1. The part before the separator
 > 2. The separator itself.
 > 3. The part after.

 > We use the same techniques we used in split() to make sure each are
 > colored.

### ANSIString.raw
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L928)]

```python
raw(self)
```


 > Return a unicode object with the ANSI escapes.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L597)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L567)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.rsplit
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1066)]

```python
rsplit(self, by=None, maxsplit=-1)
```


 > Stolen from PyPy's pure Python string implementation, tweaked for
 > ANSIString.

 > PyPy is distributed under the MIT licence.
 > http://opensource.org/licenses/MIT

### ANSIString.rstrip
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1160)]

```python
rstrip(self, chars=None)
```


 > Strip from the right, taking ANSI markers into account.

### ANSIString.split
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1033)]

```python
split(self, by=None, maxsplit=-1)
```


 > Stolen from PyPy's pure Python string implementation, tweaked for
 > ANSIString.

 > PyPy is distributed under the MIT licence.
 > http://opensource.org/licenses/MIT

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L587)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.strip
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L1099)]

```python
strip(self, chars=None)
```


 > Strip from both ends, taking ANSI markers into account.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L623)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L623)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L623)]

```python
wrapped(self, *args, **kwargs)
```








