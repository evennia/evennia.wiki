TextTags
========

| This documentation details the various text tags supported by Evennia,
| namely *colours*, *command links* and *inline functions*.

| There is also an `Understanding Color Tags`_ tutorial
| which expands on the use of ANSI color tags and the pitfalls of mixing
| ANSI and Xterms256 color tags in the same context.

Coloured text
-------------

*Note that the Documentation does not display colour the way it would
look on the screen.*

| Color can be a very useful tool for your game. It can be used to
| increase readability and make your game more appealing visually.

| Remember however that, with the exception of the webclient, you
| generally don’t control the client used to connect to the game.
| There is, for example, one special tag meaning “yellow”. But exactly
| *which* hue of yellow is actually displayed
| on the user’s screen depends on the settings of their particular mud
| client. They could even swap the colours around or turn them
| off altogether if so desired. Some clients don’t even support color -
text
| games are also played with special reading equipment by people who are
| blind or have otherwise diminished eyesight.

| So a good rule of thumb is to use colour to enhance your game but
| don’t *rely* on it to display critical information. If you are coding
| the game, you can add functionality to let users disable colours as
| they please, as described `here`_.

| To see which colours your client support, use the default ``@color``
| command. This will list all available colours for ANSI and Xterm256
| along with the codes you use for them. You can find a list of all the
| parsed ``ANSI``-colour codes in ``evennia/utils/ansi.py``.

ANSI colours
~~~~~~~~~~~~

| Evennia supports the ``ANSI`` standard for text. This is by
| far the most supported standard, available in all but the most ancient
| mud clients. The ANSI colours are **r**\ ed, **g**\ reen,
| **y**\ ellow, **b**\ lue, **m**\ agenta, **c**\ yan, **w**\ hite
| and black. They are abbreviated by their first letter except for black
| which is abbreviated with the letter **x**. In ANSI there are “bright”
| and “normal” (darker) versions of each color, adding up to a total of
16
| colours to use for foreground text. There are also 8 “background”
| colours. These have no bright alternative in ANSI (but Evennia uses
| the `Xterm256`_
| extension behind the scenes to offer them anyway).

| To colour your text you put special tags in it. Evennia will parse
| these and convert them to the correct markup for the client used. If
the
| user’s client/console/display supports ANSI colour,
| they will see the text in the specified colour, otherwise the tags
will
| be stripped (uncolored text). This works also for
| non-terminal clients, such as the webclient. For the webclient,
| Evennia will translate the codes to HTML colors.

Here is an example of the tags in action:

::

     {rThis text is bright red.{n This is normal text.
     {RThis is a dark red text.{n This is normal text.
     {[rThis text has red background.{n This is normal text.
     {b{[yThis is bright blue text on yellow background.{n This is normal text.

-  ``{n`` - this tag will turn off all color formatting, including
   background colors.
-  ``{#``- markup marks the start of foreground color. The case defines
   if the text
    is “bright” or “normal”. So ``{g`` is a bright green and ``{G`` is
   “normal” (darker)
    green.
-  ``{[#`` is used to add a background colour to the text. The case
   again specifies if
    it is “bright” or “normal”, so ``{[c`` starts a bright cyan
   background and ``{[C``
    a darker cyan background.
-  ``{!#`` is used to add foreground color without any enforced
   brightness/normal information.
    These are normal-intensity and are thus always given as uppercase,
   such as
    ``{!R`` for red. The difference between e.g. ``{!R`` and ``{R`` is
   that
    ``{!R`` will “inherit” the brightness setting from previously set
   color tags, whereas
    ``{R`` will always reset to the normal-intensity red. The ``{#``
   format contains
    an implicit ``{h``/``{H`` tag in it: disabling highlighting when
   switching to a normal
    color, and enabling it for bright ones. So ``{btest {!Rtest2`` will
   result
    in a bright red ``test2`` since the brightness setting from ``{b``
   “bleeds over”. You could
    use this to for example quickly switch the intensity of a multitude
   of color tags.
    There is no background-color equivalent to ``{!`` style tags.
-  ``{h`` is used to make any following foreground ANSI colors bright
   (it has no effect
    on Xterm colors). This is only relevant to use with ``{!`` type tags
   and will be
    valid until the next ``{n``, ``{H`` or normal (upper-case) ``{#``
   tag. This tag will
    never affect background colors, those have to be set bright/normal
   explicitly.
    Technically, ``{h{!G`` is identical to ``{g``.
-  ``{H`` negates the effects ``{h`` and returns all ANSI foreground
   colors
    (``{!`` and ``{`` types) to ‘normal’ intensity. It has no effect on
   background and
    Xterm colors.

    | Note: The ANSI standard does not actually support bright
    backgrounds like those
    |  achievable by ``{[r`` - the standard only supports “normal”
    intensity backgrounds.
    |  To get around this Evennia instead implements these as
    |  `Xterm256 colours`_
    |  behind the scenes. If the client does not support Xterm256 the
    ANSI colors will
    |  be used instead and there will be no visible difference between
    using upper- and
    |  lower-case background tags.

| If you want to display an ANSI marker as output text (without having
| any effect), you need to escape it by preceding its ``{`` with another
``{``:

::

    say The {{r ANSI marker changes text color to bright red.

This will output the raw ``{r`` without any color change.

Use the command

::

    @color ansi 

| to get a list of all supported ANSI colours and the tags used to
| produce them.

A few additional ANSI codes are supported:

-  ``{/`` A line break. You cannot put the normal Python ``\n``
    line breaks in text entered inside the game (Evennia will filter
    this for security reasons). This is what you use instead. Use the
   ``{/``
    marker to format text with line breaks from the game command line.
-  ``{-`` This will translate into a ``TAB`` character.
-  ``{_`` This is a space. You can usually use the normal
    space character, but if the space is at the end of the line,
    Evennia may crop it. This tag will not be cropped but always result
   in
    a space.
-  ``{*`` This will invert the current text/background colours. Can be
   useful
    to mark things (but see below).

Caveats of ``{*``
'''''''''''''''''

| The ``{*`` tag (inverse video) is an old ANSI standard and should
usually not be used
| for more than to mark short snippets of text. If combined with other
| tags it comes with a series of potentially confusing behaviors:

-  | The ``{*`` tag will only work once in a row:, ie: after using it
   once
   |  it won’t have an effect again until you declare another tag. This
   |  is an example:

   ::

       Normal text, {*reversed text{*, still reversed text.

| that is, it will not reverse to normal at the second ``{*``. You need
to
|  reset it manually:

::

    ```
    Normal text, {*reversed text{n, normal again.
    ```  

-  The ``{*`` tag does not take “bright” colors into account:

   ::

       {RNormal red, {hnow brightened. {*BG is normal red.

| So when ``{*`` comes into action it takes in account the ‘true’
|  foreground color, ignoring any highlighting. Think of the bright
|  state (``{h``) as something like like \\ in HTML:
|  it modifies the *appearance* of a normal foreground color to
|  match its bright counterpart, without changing its normal color.

-  | Finally, after a ``{*`` colors switch when the previous background
   |  was set to a dark color (via ``{[``), ``{!#`` will actually change
   the
   |  background color instead of the foreground:

   ::

       {*reversed text {!R now BG is red.

   | For a detailed explanation of these caveats, see [Understanding
   Color Tags]
   | (Understanding Color Tags) tutorial.

Xterm256 Colours
~~~~~~~~~~~~~~~~

| The *Xterm256* standard is a colour scheme that supports 256 colours
| for text and/or background. While this offers many more possibilities
| than traditional ANSI colours, be wary that too many text colors will
be confusing
| to the eye. Also, not all clients support Xterm256 - these will
instead
| see the closest equivalent ANSI color. You can mix Xterm256 tags with
ANSI
| tags as you please.

::

    {555 This is pure white text.{n This is normal text.
    {230 This is olive green text.
    {[300 This text has a dark red background.
    {005{[054 Text is dark blue text on a bright cyan background.

-  ``{###`` - markup consists of three digits, each an integer from 0 to
   5. The three digits
    describe the amount of **r**\ ed, **g**\ reen and **b**\ lue (RGB)
   components used in the
    colour. So ``{500`` means maximum red and none of the other colours
   - the result is
    bright red. ``{520`` is red with a touch of green - the result is
   orange. And so on.
    As opposed to ANSI colors, Xterm256 syntax does not worry about
   bright/normal intensity.
-  ``{[###`` - this works the same way but produces a coloured
   background.

If you have a client that supports Xterm256, you can use

::

    @color xterm256

| to get a table of all the 256 colours and the codes that produce them.
You can mix
| ANSI and Xterm256 notation as you please.

Clickable links
---------------

| Evennia supports clickable links for clients that supports it. This
| marks certain text so it can be clicked by a mouse and trigger a given
| Evennia command. To support clickable links, Evennia requires the
| webclient or an third-party telnet client with
| `MXP`_ support (*Note: Evennia
only supports clickable links, no other MXP features*).

-  ``{lc`` to start the link, by defining the command to execute.
-  ``{lt`` to continue with the text to show to the user (the link
   text).
-  ``{le`` to end the link text and the link definition.

| All elements must appear and in exactly this order to make a valid
| link. For example,

::

    "If you go {lcnorth{ltto the north{le you will find a cottage."

| This will display as “If you go **to the north** you will find a
cottage.” where clicking the link will execute the command ``north``. If
| the client does not support clickable links, only the link text will
| be shown.

Inline functions
----------------

| Evennia has its own inline text formatting language, known as
| *inlinefunc*. It allows the builder to include special function calls
| in code that gets executed dynamically.

Inlinefuncs are not activated by default. To use them you need to add
``INLINEFUNC_ENABLED=True`` to your settings file.

-  ``{funcname(args)`` - this starts the function. Any number of
    arguments can be given (no keywords are supported). Note also that
    since inline functions are given as part of strings, no quotes
    around strings are necessary. Example: ``{pad(78,r)``
-  ``{/funcname`` - this ends a function operating on text. This
   funcname
    must match the correcsponding starting function name. Example:
    ``{/pad``. Any text between the end tag and its matching start tag
    will be sent into the function as its first argument. If no
    matching end tag is found, the function will be called with the
    empty string.

::

       > say  "This is {pad(30,c,-) a center-padded text{/pad of width 30."
       You say, "This is ---- a center-padded text----- of width 30."

       > say The time is {time().
       You say "The time is Mar 02, 18:07."

| Only certain functions are available. Since the game developer may add
| their own functions this may vary from game to game. Evennia itself
| offers the following default inline functions:

-  ``pad(text, width=78, align='c', fillchar=' ')`` - this pads the text
    given width, alignment (“c”, “l” or “r”) and fill-in character
    (defaults to space). Example: ``{pad(40,l,-)``
-  ``crop(text, width=78, suffix='[...]')`` - crops the text to given
    width. If the text is too wide, the end of the string will show
    the suffix.
-  ``wrap(text, width=78, indent=0)`` - safely line-wraps a text to the
    given width, starting with the given number of ``indent`` steps if
    desired. This may produce multiple lines of output.
-  ``time(strformat="%h %d, %H:%M")`` - this outputs the current server
    wall time, optionally displaying the time using a the `time format
    of Python’s time
    module`_.
-  ``you()`` - this returns the key of any object currently being
    puppeted by the session being shown this string.

Custom inlinefuncs
~~~~~~~~~~~~~~~~~~

| To add new inlinefuncs, edit the file
| ``mygame/server/conf/inlinefuncs.py``.

| *All globally defined functions in this module* are considered inline
| functions by the system. The only exception is functions whose name
| starts with an underscore ``_``.

An inlinefunc must be on the following form:

.. code:: python

    def funcname(text, *args, **kwargs):
        # ...
        return modified_text

| where ``text`` is the text between the starting ``{funcname(*args)``
tag
| and the ending ``{/funcname`` tag. If no ``{/funcname`` was given,
this
| will be the empty string ``""``. The inline function is expected to
| clean arguments and check so that they are valid - and if not, use
| default values. If no defaults can be given, the unmodified ``text``
| should be returned. An inlinefunc should never cause a traceback (but
| it could log errors if appropriate).

| Note that whereas the function should accept ``**kwargs``, keyword
input
| is *not* supported from the text input, only arguments. The ``kwargs``
| part is intended for Evennia to be able to supply extra information.
| Currently Evennia sends a single keyword to every inline function and
| that is ``session``, which holds the `serversession`_ this text
| is being sent to. Through the session object, a lot of dynamic
| possibilities are opened up for your inline functions. This is
| showcased by the default ``you()`` inlinefunc, where the session
object is used
| to extract the currently puppeted object’s key to make sure to show a
| different name depending on who sees the string.

| The ``INLINEFUNC_MODULES`` setting is a list that decides which
modules
| should be parsed for inline function defintions. The list is read from
| left to right so if you want to overload default functions you just
| have to put your custom module-paths later in the list and name your
| functions the same as default ones.

.. _Understanding Color Tags: Understanding-Color-Tags.html
.. _here: Manually-Configuring-Colour.html
.. _Xterm256: https://github.com/evennia/evennia/wiki/TextTags#xterm256-colours
.. _Xterm256 colours: https://github.com/evennia/evennia/wiki/TextTags#xterm256-colours
.. _MXP: http://www.zuggsoft.com/zmud/mxp.htm
.. _time format
 of Python’s time
 module: https://docs.python.org/2/library/time.html#time.strftime
.. _serversession: Sessions.html
