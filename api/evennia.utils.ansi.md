
**Source:** [evennia/utils/ansi.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L0) | **[^up](evennia.utils)**

-------------------

> ANSI - Gives colour to text.
> 
> Use the codes defined in ANSIPARSER in your text
> to apply colour to text according to the ANSI standard.
> 
> #### Examples:
> This is %crRed text%cn and this is normal again.
> This is {rRed text{n and this is normal again.
> 
> Mostly you should not need to call parse_ansi() explicitly;
> it is run by Evennia just before returning data to/from the
> user.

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

```python
group(lst, n=None)
```
**Source:** [evennia/utils/ansi.py#L363](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L363)

> 


### parse_ansi

```python
parse_ansi(string, strip_ansi=False, parser=<evennia.utils.ansi.ANSIParser object at 0xb64ecc4c>, xterm256=False, mxp=False)
```
**Source:** [evennia/utils/ansi.py#L341](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L341)

> Parses a string, subbing color codes as needed.


### raw

```python
raw(string=None)
```
**Source:** [evennia/utils/ansi.py#L356](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L356)

> Escapes a string into a form which won't be colorized by the ansi parser.


### strip_raw_ansi

```python
strip_raw_ansi(string, parser=<evennia.utils.ansi.ANSIParser object at 0xb64ecc4c>)
```
**Source:** [evennia/utils/ansi.py#L349](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L349)

> Remove raw ansi codes from string



-------------------

## ANSIMeta

**Source:** [evennia/utils/ansi.py#L444](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L444)

> Many functions on ANSIString are just light wrappers around the unicode
> base class. We apply them here, as part of the classes construction.

### `__init__`

```python
__init__(cls=None, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L449](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L449)

> 







-------------------

## ANSIParser

**Source:** [evennia/utils/ansi.py#L68](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L68)

> A class that parses ansi markup
> to ANSI command sequences
> 
> We also allow to escape colour codes
> by prepending with a \ for mux-style and xterm256,
> an extra { for Merc-style codes





### ANSIParser.parse_ansi

```python
parse_ansi(self, string, strip_ansi=False, xterm256=False, mxp=False)
```
**Source:** [evennia/utils/ansi.py#L181](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L181)

> Parses a string, subbing color codes according to
> the stored mapping.
> 
> strip_ansi flag instead removes all ansi markup.

### ANSIParser.strip_mxp

```python
strip_mxp(self, string=None)
```
**Source:** [evennia/utils/ansi.py#L175](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L175)

> Strips all MXP codes from a string.

### ANSIParser.strip_raw_codes

```python
strip_raw_codes(self, string=None)
```
**Source:** [evennia/utils/ansi.py#L169](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L169)

> Strips raw ANSI codes from a string.

### ANSIParser.sub_ansi

```python
sub_ansi(self, ansimatch=None)
```
**Source:** [evennia/utils/ansi.py#L78](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L78)

> Replacer used by re.sub to replace ansi
> markers with correct ansi sequences

### ANSIParser.sub_xterm256

```python
sub_xterm256(self, rgbmatch=None)
```
**Source:** [evennia/utils/ansi.py#L85](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L85)

> This is a replacer method called by re.sub with the matched
> tag. It must return the correct ansi sequence.
> 
> It checks self.do_xterm256 to determine if conversion
> to standard ansi should be done or not.



-------------------

## ANSIString

**Source:** [evennia/utils/ansi.py#L465](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L465)

> String-like object that is aware of ANSI codes.
> 
> This isn't especially efficient, as it doesn't really have an
> understanding of what the codes mean in order to eliminate
> redundant characters. This could be made as an enhancement to ANSI_PARSER.
> 
> If one is going to use ANSIString, one should generally avoid converting
> away from it until one is about to send information on the wire. This is
> because escape sequences in the string may otherwise already be decoded,
> and taken literally the second time around.
> 
> Please refer to the Metaclass, ANSIMeta, which is used to apply wrappers
> for several of the methods that need not be defined directly here.

### `__init__`

```python
__init__(self, *_, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L554](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L554)

> When the ANSIString is first initialized, a few internal variables
> have to be set.
> 
> The first is the parser. It is possible to replace Evennia's standard
> ANSI parser with one of your own syntax if you wish, so long as it
> implements the same interface.
> 
> The second is the _raw_string. It should be noted that the ANSIStrings
> are unicode based. This seemed more reasonable than basing it off of
> the string class, because if someone were to use a unicode character,
> the benefits of knowing the indexes of the ANSI characters would be
> negated by the fact that a character within the string might require
> more than one byte to be represented. The raw string is, then, a
> unicode object rather than a true encoded string. If you need the
> encoded string for sending over the wire, try using the .encode()
> method.
> 
> The third thing to set is the _clean_string. This is a unicode object
> that is devoid of all ANSI Escapes.
> 
> Finally, _code_indexes and _char_indexes are defined. These are lookup
> tables for which characters in the raw string are related to ANSI
> escapes, and which are for the readable text.





### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L427](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L427)

> 

### ANSIString.wrapped

```python
wrapped(self, width, fillchar=None)
```
**Source:** [evennia/utils/ansi.py#L375](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L375)

> 

### ANSIString.clean

```python
clean(self)
```
**Source:** [evennia/utils/ansi.py#L711](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L711)

> Return a unicode object without the ANSI escapes.

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L403](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L403)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L403](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L403)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L403](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L403)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L403](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L403)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.join

```python
join(self, iterable=None)
```
**Source:** [evennia/utils/ansi.py#L869](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L869)

> Joins together strings in an iterable.

### ANSIString.wrapped

```python
wrapped(self, width, fillchar=None)
```
**Source:** [evennia/utils/ansi.py#L375](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L375)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L427](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L427)

> 

### ANSIString.partition

```python
partition(self, sep, reverse=False)
```
**Source:** [evennia/utils/ansi.py#L723](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L723)

> Similar to split, but always creates a tuple with three items:
> 1. The part before the separator
> 2. The separator itself.
> 3. The part after.
> 
> We use the same techniques we used in split() to make sure each are
> colored.

### ANSIString.raw

```python
raw(self)
```
**Source:** [evennia/utils/ansi.py#L717](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L717)

> Return a unicode object with the ANSI escapes.

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L403](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L403)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, width, fillchar=None)
```
**Source:** [evennia/utils/ansi.py#L375](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L375)

> 

### ANSIString.rsplit

```python
rsplit(self, by, maxsplit=-1)
```
**Source:** [evennia/utils/ansi.py#L842](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L842)

> Stolen from PyPy's pure Python string implementation, tweaked for
> ANSIString.
> 
> PyPy is distributed under the MIT licence.
> http://opensource.org/licenses/MIT

### ANSIString.split

```python
split(self, by, maxsplit=-1)
```
**Source:** [evennia/utils/ansi.py#L794](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L794)

> Stolen from PyPy's pure Python string implementation, tweaked for
> ANSIString.
> 
> PyPy is distributed under the MIT licence.
> http://opensource.org/licenses/MIT

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L394](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L394)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L427](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L427)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L427](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L427)

> 

### ANSIString.wrapped

```python
wrapped(self, *args, **kwargs)
```
**Source:** [evennia/utils/ansi.py#L427](https://github.com/evennia/evennia/blob/master/evennia/utils/ansi.py#L427)

> 





