[](Describes the markup for adding colours and other tags to text.)

This documentation details the various text tags supported by Evennia,
namely *colors*, *command links* and *inline functions*. 

## Colored text

*Note that the Documentation does not display colour the way it would
look on the screen.*
 
Colour can be a very useful tool for your game. It can be used to
increase readability and make your game more appealing visually. But
remember that MUDs are played by different people using a wide range
of mud clients. Some don't even support colour - text games are also
played with special reading equipment by people who are blind or have
otherwise diminished eyesight. 

So a good rule of thumb is to use colour to enhance your game but
don't *rely* on it to display critical information. If you are coding
the game, you can add functionality to let users disable colours as
they please, as described [here](Manually Configuring Colour). 

To see what colours your client support, use the default `@color`
command. This will list all available colours for ANSI and Xterm256
along with the codes you use for them. You can find a list of all the
parsed `ANSI`-colour codes in `evennia/utils/ansi.py`.

### ANSI colours

Evennia supports the `ANSI` standard for displaying text. This is by
far the most supported standard, available in all but the most ancient
mud clients. The ANSI colours are <b>r</b>ed, <b>g</b>reen,
<b>y</b>ellow, <b>b</b>lue, <b>m</b>agenta, <b>c</b>yan, <b>w</b>hite
and black. They are abbreviated by their first letter except for black
which is abbreviated with the letter **x**. In ANSI there are "bright"
and "normal" versions of each color, adding up to a total of 16
colours to use for foreground text. There are also 8 "background"
colours. These have no bright alternative in ANSI (but Evennia uses 
the Xterm256 extension to offer them anyway). 

To colour your text you put special markers in it. Evennia will
translate this to the correct ANSI sequences behind the scenes and
send it. If the user's client/console/display supports those markers,
they will see the text in the specified colour. This works also for
non-terminal clients, such as the webclient. For the webclient,
Evennia will translate the codes to HTML colors.

Adding ANSI colour to in-game text is easy. You just put special
markers in your text that tell Evennia when a certain colour begins
and when it ends. Evennia uses lower-case letters for foreground
bright colors (which are the most readable ones on a traditional black
terminal background) and upper-case for the foreground darker (normal)
colors. For background colors there is only the lower-case notation,
which produces the equivalent foreground normal colors — ie: normal
colors are specified in uppercase for foreground, and in lower case
for background, therefore: `{R{[r` will produce text with same dark-red color
for both foreground and background. Using upper case color letters 
in background ANSI sequences (eg: `{[R`) is not reckognized as a valid
ANSI marker, and the `{[R` is displayed in output.

     {rThis text is bright red.{n This is normal text.
     {RThis is a dark red text.{n This is normal text.
     {[rThis text has red background.{n This is normal text.
     {b{[yThis is bright blue text on yellow background.{n This is normal text.

- `{n` - this switch will turn off all color formatting.
- `{#`- markup marks the start of foreground color. The case defines if the text 
    is "bright" or "normal". So `{g` is a bright green and `{G` is a darker green.
- `{[#` is used to add a background colour to the text. The case again specifies if
    it is "bright" or "normal", so `{[c` starts a bright cyan background and `{[C` 
    a darker cyan hue.
- `{!#` is used to add foreground color without any pre-set brightness/normal information. These
    are always given as uppercase, such as `{!R` for red. The difference between
    these tags and e.g. `{R` is that `{!R` will "inherit" the brightness setting
    from previously set color tags, whereas `{R` will always 
    reset to the normal-color red. There is no background-color equivalents to `{!` style tags.
- `{h` is used to make any following foreground colors bright. This is only relevant
   to use with `{!` type tags and will be valid until the next `{n`, `{H` or normal 
   (upper-case) `{#` tag. This tag will never affect background colors, those have to 
   be set bright/normal explicitly. 
- `{H` is the opposite of `{h` and sets the following colors to 'normal' intensity.
   As opposed to the `{n` tag, this tag does not affect backgrounds.

> Note: The ANSI standard does not actually support bright backgrounds - only "normal"
  intensity ones. Evennia instead implements these as 
  [Xterm256](https://github.com/evennia/evennia/wiki/TextTagscolors#Xterm256_Colours) 
  colors behind the scenes. If the client does not support Xterm256 the ANSI colors will
  be used instead and there will be no visible difference between using upper- and 
  lower-case background tags.


There are a few additional ANSI codes supported: 

- `{/` This is a line break. You cannot put the normal Python `\n`
    line break in text entered inside the game (Evennia will filter
    this for security reasons). Use the `{/` marker to format text
    from inside the game.
- `{-` This will translate into a `TAB`
    character.
- `{_` This is a space. You can usually use the normal
    space for this, but if the space is at the end of the line,
    Evennia may crop it. This on the other hand §will always result in
    a space.
- `{*` This will invert the current text/background
    colours. Can be useful to mark things.  

If you want to display an ANSI marker as output text (without having
any effect), you need to escape it by preceding its `{` with another `{`:

```
say The {{r ANSI marker changes text color to bright red.
```

This will output the raw `{r` without any color change. 

Remember that whereas there is, for example, one special marker
meaning "yellow", exactly *which* hue of yellow is actually displayed
on the user's screen depends on the settings of their particular mud
client/viewer. They could even swap around the colours displayed if
they wanted to, or turn them off altogether. So don't rely on a
specific hue to relay critical information. 

Use the command

    @color ansi 

to get a list of all supported ANSI colours and the tags used to
produce them.

### Xterm256 Colours

Many modern MUD clients support the _Xterm256_ standard. This is a
colour scheme that supports 256 colours for text and/or background. 

In the same way as for ANSI, you use markers to colour your text. 

    {555 This is pure white text.{n This is normal text.
    {230 This is olive green text.{n This is normal text.
    {[300 This text has a dark red background.{n This is normal text.
    {005{[054 This is dark blue text on a bright cyan background.{n This is normal text.

- `{###` - markup is used for Xterm256. Each digit is an integer from 0 to 5. The three digits describe the amount of **red**, **green** and **blue** (RGB) components used in the colour. So `{500` has maximum red and none of the other colours - the result is bright red. `{520` is red with a touch of green - the result is orange. And so on. 
- `{[###` - this works the same way but produces a coloured background.

If you have a client that supports Xterm256, you can use
    
    @color xterm256

to get a table of all the 256 colours and the codes that produce them. You can mix ANSI and Xterm256 notation as you please. 

### Using `%c` colour notation 

> WARNING: %c-type formatting syntax is getting deprecated.
> It still works but may go away in the future.

There is an alternative way to enter color codes, using `%c`. `%c#` -
markup works like a switch that is on until you actively turn it off
with `%cn`. Capital letters mean background colour, lower-case means
letter-colour. So _ `%cR` means a red area behind your normal-colour
text. If you combine red background with red foreground text -
`%cR%cr`, you get a solid red block with no characters visible!
Similarly, `%cR%cx` gives red background with black text. `%ch`
'hilights' your current text, so grey becomes white, dark yellow
becomes bright yellow etc. 

Whereas `%c` style color formatting is common in many traditional MU\*
codebases, it has a drawback in Python. The `%` character is used in
Python to create special text formatting, and combining that with
colour codes easily leads to messy and unreadable code. It is thus
recommended to use `{#` style code. 

## Clickable links

Evennia supports clickable links for clients that supports it. This
marks certain text so it can be clicked by a mouse and trigger a given
Evennia command. To support clickable links, Evennia requires the
webclient or an third-party telnet client with
[MXP](http://www.zuggsoft.com/zmud/mxp.htm) support (*Note: Evennia
only supports clickable links, no other MXP features*).

 - `{lc` to start the link, by defining the command to execute.
 - `{lt` to continue with the text to show to the user (the link text).
 - `{le` to end the link text and the link definition.

All elements must appear and in exactly this order to make a valid
link. For example, 

```
"If you go {lcnorth{ltto the north{le you will find a cottage."
```

This will display as "If you go __to the north__ you will find a
cottage." where clicking the link will execute the command `north`. If
the client does not support clickable links, only the link text will
be shown.

## Inline functions

Evennia has its own inline text formatting language, known as
*inlinefunc*. It allows the builder to include special function calls
in code that gets executed dynamically. 

Inlinefuncs are not activated by default. To use them you need to add `INLINEFUNC_ENABLED=True` to your settings file.

* `{funcname(args)`  - this starts the function. Any number of
    arguments can be given (no keywords are supported). Note also that
    since inline functions are given as part of strings, no quotes
    around strings are necessary. Example: `{pad(78,r)`
* `{/funcname` - this ends a function operating on text. This funcname
    must match the correcsponding starting function name. Example:
    `{/pad`. Any text between the end tag and its matching start tag
    will be sent into the function as its first argument. If no
    matching end tag is found, the function will be called with the
    empty string. 


```
   > say  "This is {pad(30,c,-) a center-padded text{/pad of width 30."
   You say, "This is ---- a center-padded text----- of width 30."

   > say The time is {time().
   You say "The time is Mar 02, 18:07."
```

Only certain functions are available. Since the game developer may add
their own functions this may vary from game to game. Evennia itself
offers the following default inline functions:

* `pad(text, width=78, align='c', fillchar=' ')` - this pads the text
    given width, alignment ("c", "l" or "r") and fill-in character
    (defaults to space). Example: `{pad(40,l,-)`
* `crop(text, width=78, suffix='[...]')` - crops the text to given
    width. If the text is too wide, the end of the string will show
    the suffix. 
* `wrap(text, width=78, indent=0)` - safely line-wraps a text to the
    given width, starting with the given number of `indent` steps if
    desired. This may produce multiple lines of output.
* `time(strformat="%h %d, %H:%M")` - this outputs the current server
    wall time, optionally displaying the time using a the [time format
    of Python's time
    module](https://docs.python.org/2/library/time.html#time.strftime).
* `you()` - this returns the key of any object currently being
    puppeted by the session being shown this string. 

### Custom inlinefuncs 

To add new inlinefuncs, edit the file
`mygame/server/conf/inlinefuncs.py`.

*All globally defined functions in this module* are considered inline
functions by the system. The only exception is functions whose name
starts with an underscore `_`. 

An inlinefunc must be on the following form: 

```python
def funcname(text, *args, **kwargs):
    # ...
    return modified_text
```

where `text` is the text between the starting `{funcname(*args)` tag
and the ending `{/funcname` tag. If no `{/funcname` was given, this
will be the empty string `""`. The inline function is expected to
clean arguments and check so that they are valid - and if not, use
default values. If no defaults can be given, the unmodified `text`
should be returned. An inlinefunc should never cause a traceback (but
it could log errors if appropriate). 

Note that whereas the function should accept `**kwargs`, keyword input
is *not* supported from the text input, only arguments. The `kwargs`
part is intended for Evennia to be able to supply extra information.
Currently Evennia sends a single keyword to every inline function and
that is `session`, which holds the [serversession](Sessions) this text
is being sent to. Through the session object, a lot of dynamic
possibilities are opened up for your inline functions. This is
showcased by the default `you()` inlinefunc, where the session object is used
to extract the currently puppeted object's key to make sure to show a
different name depending on who sees the string. 

The `INLINEFUNC_MODULES` setting is a list that decides which modules
should be parsed for inline function defintions. The list is read from
left to right so if you want to overload default functions you just
have to put your custom module-paths later in the list and name your
functions the same as default ones.