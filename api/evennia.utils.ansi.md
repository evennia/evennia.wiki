
**Source:** [evennia/utils/ansi.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L0) | **[^up](evennia.utils)**

-------------------

ANSI - Gives colour to text.

Use the codes defined in ANSIPARSER in your text
to apply colour to text according to the ANSI standard.

Examples:
 This is %crRed text%cn and this is normal again.
 This is {rRed text{n and this is normal again.

Mostly you should not need to call parse_ansi() explicitly;
it is run by Evennia just before returning data to/from the
user.

-------------------

**Module global variables**

- **ANSI_BLINK**
- **ANSI_BLUE**
- **ANSI_BACK_GREEN**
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
- **ANSI_BACK_RED**
- **ANSI_TAB**
- **ANSI_ESCAPES**
- **ANSI_MAGENTA**
- **ANSI_BACK_BLUE**
- **ANSI_GREEN**
- **ANSI_PARSER**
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
- [strip_raw_ansi](evennia.utils.ansi#strip_raw_ansi)

-------------------

 **Module classes**

- dict (_builtin_)
  - OrderedDict
- object (_builtin_)
  - _**[ANSIParser](evennia.utils.ansi#ansiparser)**_
- type (_builtin_)
  - _**[ANSIMeta](evennia.utils.ansi#ansimeta)**_
- unicode (_builtin_)
  - _**[ANSIString](evennia.utils.ansi#ansistring)**_

_(classes found in this module are **bold**)_

-------------------

### group
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L382)]

```python
group(lst, n=None)
```





### parse_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L360)]

```python
parse_ansi(string, strip_ansi=False, \
    parser=<evennia.utils.ansi.ANSIParser object at 0xb6475f8c>, \
    xterm256=False, mxp=False)
```


 > Parses a string, subbing color codes as needed.


### raw
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L375)]

```python
raw(string=None)
```


 > Escapes a string into a form which won't be colorized by the ansi parser.


### strip_raw_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L368)]

```python
strip_raw_ansi(string, \
    parser=<evennia.utils.ansi.ANSIParser object at 0xb6475f8c>)
```


 > Remove raw ansi codes from string



-------------------

## ANSIMeta
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L463)]


 > Many functions on ANSIString are just light wrappers around the unicode
 > base class. We apply them here, as part of the classes construction.

('ANSIMeta', '### ANSIMeta.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L468)]\n\n```python\n`__init__`(cls=None, *args, **kwargs)\n```\n\n\n\n\n')







-------------------

## ANSIParser
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L68)]


 > A class that parses ansi markup
 > to ANSI command sequences

 > We also allow to escape colour codes
 > by prepending with a \ for mux-style and xterm256,
 > an extra { for Merc-style codes







### ANSIParser.parse_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L181)]

```python
parse_ansi(self, string, strip_ansi=False, xterm256=False, mxp=False)
```


 > Parses a string, subbing color codes according to
 > the stored mapping.

 > strip_ansi flag instead removes all ansi markup.

### ANSIParser.strip_mxp
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L175)]

```python
strip_mxp(self, string=None)
```


 > Strips all MXP codes from a string.

### ANSIParser.strip_raw_codes
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L169)]

```python
strip_raw_codes(self, string=None)
```


 > Strips raw ANSI codes from a string.

### ANSIParser.sub_ansi
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L78)]

```python
sub_ansi(self, ansimatch=None)
```


 > Replacer used by re.sub to replace ansi
 > markers with correct ansi sequences

### ANSIParser.sub_xterm256
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L85)]

```python
sub_xterm256(self, rgbmatch=None)
```


 > This is a replacer method called by re.sub with the matched
 > tag. It must return the correct ansi sequence.

 > It checks self.do_xterm256 to determine if conversion
 > to standard ansi should be done or not.



-------------------

## ANSIString
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L484)]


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

('ANSIString', "### ANSIString.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L573)]\n\n```python\n`__init__`(self, *_, **kwargs)\n```\n\n\n > When the ANSIString is first initialized, a few internal variables\n > have to be set.\n\n > The first is the parser. It is possible to replace Evennia's standard\n > ANSI parser with one of your own syntax if you wish, so long as it\n > implements the same interface.\n\n > The second is the _raw_string. It should be noted that the ANSIStrings\n > are unicode based. This seemed more reasonable than basing it off of\n > the string class, because if someone were to use a unicode character,\n > the benefits of knowing the indexes of the ANSI characters would be\n > negated by the fact that a character within the string might require\n > more than one byte to be represented. The raw string is, then, a\n > unicode object rather than a true encoded string. If you need the\n > encoded string for sending over the wire, try using the .encode()\n > method.\n\n > The third thing to set is the _clean_string. This is a unicode object\n > that is devoid of all ANSI Escapes.\n\n > Finally, _code_indexes and _char_indexes are defined. These are lookup\n > tables for which characters in the raw string are related to ANSI\n > escapes, and which are for the readable text.\n\n")





### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L446)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.clean
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L730)]

```python
clean(self)
```


 > Return a unicode object without the ANSI escapes.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L422)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L422)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L422)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L422)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.join
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L889)]

```python
join(self, iterable=None)
```


 > Joins together strings in an iterable.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L446)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.partition
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L742)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L736)]

```python
raw(self)
```


 > Return a unicode object with the ANSI escapes.

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L422)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)]

```python
wrapped(self, width, fillchar=None)
```




### ANSIString.rsplit
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L862)]

```python
rsplit(self, by, maxsplit=-1)
```


 > Stolen from PyPy's pure Python string implementation, tweaked for
 > ANSIString.

 > PyPy is distributed under the MIT licence.
 > http://opensource.org/licenses/MIT

### ANSIString.split
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L814)]

```python
split(self, by, maxsplit=-1)
```


 > Stolen from PyPy's pure Python string implementation, tweaked for
 > ANSIString.

 > PyPy is distributed under the MIT licence.
 > http://opensource.org/licenses/MIT

### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L413)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L446)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L446)]

```python
wrapped(self, *args, **kwargs)
```




### ANSIString.wrapped
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L446)]

```python
wrapped(self, *args, **kwargs)
```








