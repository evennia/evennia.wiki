Python basic introduction
=========================

*OBS Not complete - work in progress!*

This a quick guide to the basics of Python for use with Evennia. It is
by necessity very brief. There are countless Python guides and
tutorials, books and videos out there for learning more in-depth - use
them!

This quickstart assumes you have `gotten Evennia started`_. You should
make sure that you are able to see the output from the server in your
console. Log into the game either with a mud client on
``localhost:4000`` or by pointing a web browser to
``localhost:4001/webclient``. Log in as your superuser (the user you
created during install).

Below, lines starting with a single ``>`` means command input.

Hello world
~~~~~~~~~~~

The ``@py`` (or ``!`` which is an alias) command allows you as a
superuser to run raw Python from in-game. From the game’s input line,
enter the following:

.. code:: python

    > @py print("Hello World!")

The ``print(...)`` *function* is the basic, in-built way to output text
in Python. The quotes ``"..."`` means you are inputing a *string*
(i.e. text). You could also have used single-quotes ``'...'``, Python
accepts both.

    Note: In Python 2 (which is what Evennia currently supports),
    ``print`` is sort of special and you can actually skip the
    parenthesis and just write ``print "Hello world!"``. It’s a good
    idea to get used to ``print(...)`` though, that’s the only way to
    print in later Python versions.

You won’t see any return in Evennia though, instead you will just see:

::

    >>> print('Hello world!)'
    Done (use self.msg() if you want to catch output)

The first return line (with ``>>>``) is just ``@py`` echoing what you
input (we won’t include that in the examples henceforth) and the last
line just says the ``@py`` command finished. Where is our hello world?
In Evennia, ``print`` does not print in-game. Instead it prints to the
console you ran Evennia from. If you look at that window you will find
it next to the log time stamp:

::

    2017-05-07T20:20:16+0000 [stdout#info] Hello world!

As a game dev it is important to look at the console output when working
in Evennia - many errors will only appear with full details here. You
may sometimes have to scroll up in the history if you miss it.

To show the greeting in-game, try the following instead:

.. code:: python

    > @py me.msg("Hello world!")    
        Hello world!  
        None

Ignore the last ``None`` for now. The ``me`` is something uniquely
available in the ``@py`` command (we could also use ``self``, it’s an
alias). It represents “us”, the ones calling the ``@py`` command. The
``me`` is an example of an *Object instance*. Objects are fundamental in
Python and Evennia. The ``me`` object not only represents the character
we play in the game, it also contains a lot of useful resources for
doing things with that Object. One such resource is ``msg``. ``msg``
works like ``print`` except it sends the text to the object it is
attached to instead of to the console log.

You access an Object’s resources by using the full-stop character ``.``.
So ``self.msg`` accesses the ``msg`` resource and then we call it like
we did print, with our “Hello World!” greeting in parentheses.

    Important: something like ``print(...)`` we refer to as a
    *function*, while ``msg(...)`` which sits on an object is called a
    *method*.

You can try printing other things. Also try to include ``|r`` at the
start of your string to make the output red in-game. Use ``@color`` to
learn more color tags.

Importing modules
~~~~~~~~~~~~~~~~~

Keep your game running, then open a text editor of your choice. If your
game folder is called ``mygame``, create a new text file ``test.py`` in
the subfolder ``mygame/world``. For now, only add one line to this file:

.. code:: python

    print("Hello World!")

Now, in-game we want to access this module. Try this:

.. code:: python

    > @py import world.test

Evennia has already told Python that your ``mygame`` folder is a good
place to look for imports. So we don’t include ``mygame`` in the path -
Evennia handles this for us. We specify ``world.test`` which causes
Python to look in the ``mygame/world`` folder where it finds the
``test.py`` module (you never include the module’s ``.py`` file ending
in the path).

    If you look in the folder you’ll also often find new files ending
    with ``.pyc``. These are compiled Python binaries that Python
    auto-creates when running code. Just ignore them, you should never
    edit those anyway.

When you import the module, the top “level” of it will execute. In this
case, it will print “Hello World” to the console window.

Parsing errors
~~~~~~~~~~~~~~

Next, erase the ``print`` statement you had in ``test.py`` and replace
it with ``me.msg("Hello World")`` instead. As you remember we tried this
one earlier, it echoed “Hello World” in-game. Save your file and
``@reload`` your server in-game - this makes sure Evennia sees the new
version of your code. Try to import it from ``@py`` in the same way as
earlier:

.. code:: python

    > @py import world.test

No go - this time you get an error!

.. code:: python

    File "./world/test.py", line 1, in <module>
        me.msg("Hello world")
    NameError: name 'me' is not defined

This is called a *traceback*. Python is very friendly will most of the
time be telling you exactly what and were things are wrong. It’s
important that you learn to parse tracebacks you see. Let’s look at this
one. A traceback is to be read from the bottom up. The last line is the
error Python balked at, while the two lines above it details exactly
where that error was encountered.

#. An error of type ``NameError`` is the problem …
#. … more specifically it is due to the variable ``me`` not being
   defined.
#. This happened on the line ``me.msg("Hellow world")`` …
#. … which is on line ``1`` of the file ``./world/test.py``.

In our case the traceback is short. There may be many more lines more
above it, tracking just how different modules called each other until it
got to the faulty line. That can sometimes be useful information, but
reading from the bottom is always a good start.

In our case, our error is due to a module being its own isolated thing.
It knows nothing about the environment into which it is imported. It
knew what ``print`` is because that is a special `reserved Python
keyword`_. ``me`` is *not* such a reserved word. As far as the module is
concerned ``me`` is just coming from nowhere. hence the ``NameError``.

Our first function
~~~~~~~~~~~~~~~~~~

Let’s see if we can resolve that ``NameError`` from the previous
section. We know that ``me`` is defined at the time when we use the
``@py`` command. We know this because if we do
``me.msg("Hello World") directly in-game it works fine. What if we could *send* that``\ me\ ``to the``\ test.py\`
module so it knows what it is? One way to do this is with a *function*.

Change your ``mygame/world/test.py`` file to look like this:

.. code:: python

    def hello_world(who):
        who.msg("Hello World!")

There are some important things to remember when writing these lines of
code:

-  Capitalization matters in Python. So it must be ``def`` and not
   ``DEF``. ``who`` is not the same as ``Who``.
-  Indentation matters in Python. The second line must be indented or
   it’s not valid code. You should also use a consistent indentation
   length. We *strongly* recommend that you set up your editor to always
   indent 4 spaces (not tabs) when you press the TAB key - it will make
   your life a lot easier.
-  ``def`` is short for ``define`` and defines a *function*. This is a
   `reserved Python keyword`_.
-  A function name can not have spaces but otherwise we could have
   called it almost anything. To know what the function does we call it
   ``hello_world``. Evennia follows `Python’s standard naming style`_
   with lowercase letters and underscores.
-  ``who`` is what we call the *argument* to our function. We could have
   named it anything and we could also have multiple arguments. What
   ``who`` is depends on what we pass to this function when we *call* it
   later (read on).
   The colon (``:``) at the end of the first line indicates the header
   of the function is done.
-  The indentation marks the beginning of the actual operating code of
   the function (the function’s *body*). If we wanted more lines to
   belong to this function those lines would all have to have the same
   indentation level.
-  In the function body we take the ``who`` argument and treat it as we
   would have treated ``me`` earlier - we expect it to have a ``.msg``
   method we can use to send “Hello World” to.

First, ``@reload`` your game to make it aware of the updated Python
module. Now we have defined our first function, let’s use it.

.. code:: python

    @py import world.test

You’ll find that *nothing* happens. That is because the function in our
module won’t do anything just by importing it. It will only act when we
*call it*. We will need to enter the module we just imported and do so.

.. code:: python

    > @py import world.test ; world.test.hello_world(me)
    Hello world
     Done (use self.msg() if you want to catch output)

There is our “Hello World”! The ``;`` is a way to put multiple
Python-statements on one line.

    Some MUD clients use ``;`` for their own purposes to separate
    client-inputs. If so you’ll get a ``NameError`` stating that
    ``world`` is not defined. Check so you understand why this is!
    Change the use of ``;`` in your client or use the Evennia web client
    if this is a problem.

In the second statement we access the module path we imported
(``world.test``) and reach for the ``hello_world`` function within. We
call it with ``me``, which becomes the ``who`` variable we use inside
the ``hello_function``.

    As an exercise, try to pass something else into ``hello_world``. Try
    for example the number ``5`` or the string ``"foo"``. You’ll get an
    error that these things has no attribute ``msg``. If you are
    familiar with other programming languages you may be tempted to
    start *validating* ``who`` to make sure it works as expected. This
    is usually not recommended in Python which suggests it’s better to
    `handle`_ the error if it happens than to make a lot of code to
    prevent it from happening. See also `duck typing`_.

More about ourselves
~~~~~~~~~~~~~~~~~~~~

Let’s learn some more about this ``me`` thing that we are passing around
all over the place (also note that while we are using the ``@py``
command (only), ``self`` is an alias for ``me`` and is exactly the same
thing). In the following we assume that we named our superuser Character
“Christine”.

.. code:: python

    > @py me
        Christine
    > @py me.key
        Christine

These returns look the same at first glance.

.. code:: python

    > @py type(me)
        <class 'typeclasses.characters.Character'>
    > @py type(me.key)
        <type unicode>

The ``type`` function is, like ``print``, another in-built function in
Python. It tells us that we (``me``) are of the *class*
``typeclasses.characters.Character``. Meanwhile ``me.key`` is a
*property* on us, a `unicode`_ object (that is, a string). It holds the
name of this object.

    When you do ``@py me``, the ``me`` is defined in such a way that it
    will use its ``.key`` property to represent itself. That is why the
    result is the same as when doing ``@py me.key``.

A *class* is like a “factory” or blueprint. The actual Python code
describing an object is in its class - you then create an *instance* of
this class and make that instance unique and individual. Our in-game
persona is represented by an instance named ``MyCharacter``.
``tommy = MyCharacter()`` creates a new *instance* of the
``MyCharacter`` class. This is an important concept in *object oriented
programming*. You are wise to `familiarize yourself with it`_ a little.

The string ‘typeclasses.characters.Character’ we got from the ``type()``
function is not arbitrary. As mentioned in earlier sections it exactly
describes where to find the python code describing this class. Python
treats source code files on your hard drive (known as *modules*) as well
as folders (known as *packages*) as objects that you access with the
``.`` operator. It starts looking at a place that Evennia has set up for
you - namely the root of your own game directory.

Open and look at your game folder (named ``mygame`` if you exactly
followed the Getting Started instructions) in a file editor or in a new
terminal/console. Locate the file ``mygame/typeclasses/characters.py``

::

    mygame
     /typeclasses
       /characters.py

This represents the first part of the python path -
``typeclasses.characters`` (the ``.py`` file ending is never included in
the python path). The last bit, ``.Character`` is the actual class name
inside the ``characters.py`` module. Open that file in a text editor and
you will see something like this:

.. code:: python

    """
    (Documentation string for module)
    """

    from evennia import DefaultCharacter

    class Character(DefaultCharacter):
        """
        (Documentation string for class)
        """
        pass

Similarly to the little ``hello.py`` we did before, this is an example
of full, multi-line Python code. Those triple-quoted strings are used
for strings that have line breaks in them. When they appear on their own
like this, at the top of a python module, class or similar they are
called *doc strings*. Doc strings are read by Python and is used for
producing online help about the function/method/class/module. By
contrast, a line starting with ``#`` is a *comment*. It is ignored
completely by Python and is only useful to help guide the human eye.

The line

.. code:: python

        class Character(DefaultCharacter):

which means that the class ``Character`` is a *child* of the class
``DefaultCharacter``. This is called *inheritance* and is a fundamental
concept of *object-oriented programming*. Note that the only piece of
code in the class (except the doc string) is ``pass``. The ``pass``
literally means “do nothing”. It’s a filler statement. But you can log
in and use Characters just fine out of the box. Where’s all the code?

The answer is that the code is in the parent, in ``DefaultCharacter``.
Since our child, ``Character`` is empty, its functionality is *exactly
identical* to that of its parent. However, the moment we add new things
to Character, these will take precedence. And we add something that
already existed in the parent, our child-version will *override* the
version in the parent. This is very practical: It means that we can let
the parent do the heavy lifting and only tweak the things we want to
change. It also means that we could easily have many different Character
classes, all inheriting from ``DefaultCharacter`` but changing different
things. And those can in turn also have children …

Diving into the evennia library
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Let’s tweak ``Character`` a little. Right now we don’t what what
``DefaultCharacter`` does though. Without knowing that we don’t know
what to override. At the top of the file you find

.. code:: python

    from evennia import DefaultCharacter

This is an ``import`` statement again, but on a different form.
``from ... import ...`` is very commonly used and allows you to
precicely dip into a module to extract just the component you need to
use. In this case we head into the ``evennia`` package to get
``DefaultCharacter``.

Where is ``evennia``? To find it you need to go to the ``evennia``
folder (repository) you originally cloned from us. This is how it looks:

::

    evennia/
       bin/
       CHANGELOG.txt
       ...
       evennia/ 
       ...

There are lots of things in there. There are some docs but most of those
have to do with the distribution of Evennia and does not concern us
right now. The second ``evennia`` subfolder is what we are looking for.
*This* is what you are accessing when you do
``from evennia import ...``. The exact layout of the Evennia library `is
covered by our directory overview`_. You can also explore it `online on
github`_.

The structure of the library directly reflects how you import from it.

-  To import `the text justify function`_ from
   ``evennia/utils/utils.py`` you would do
   ``from evennia.utils.utils import justify``.
-  You could also do ``from evennia.utils import utils``. In code you
   would then have to write ``utils.justify`` to get to the
   functionality of ``justify``.
-  Finally you could also do ``import evennia`` and then enter the full
   ``evennia.utils.utils.justify`` every time you want to use it. Using
   ``from`` is usually easier.

There is one remaining thing to note. Remember that we did
``from evennia import DefaultCharacter`` before? But if we look at the
contents of the ``evennia`` folder, there is no ``DefaultCharacter``
anywhere! This is because Evennia gives a large number of optional
“shortcuts”, known as `the “flat” API`_. The intention is to make it
easier to remember where to find stuff. The flat API is defined in that
weirdly named ``__init__.py`` file. This file just basically imports
useful things from all over Evennia so you can more easily find them in
one place.

We could `just look at the documenation`_ to find out where we can look
at our ``DefaultCharacter`` parent. But for practice, let’s figure it
out. Here is where ``DefaultCharacter`` `is imported from`_ inside
``__init__.py``:

.. code:: python

    from .objects.objects import DefaultCharacter

The period at the start means that it imports beginning from the same
location this module sits(i.e. the ``evennia`` folder). The full
python-path accessible from the outside is thus
``evennia.objects.objects.DefaultCharacter``. So to import this into our
game it’d be perfectly valid to do

.. code:: python

    from evennia.objects.objects import DefaultCharacter

Using

.. code:: python

    from evennia import DefaultCharacter

is the same thing, just a little easier to remember.

    To access the shortcuts of the flat API you *must* use
    ``from evennia import ...``. Using something like
    ``import evennia.DefaultCharacter`` will not work.

Let the child outgrow its parent
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Now open `evennia/objects/objects.py`_ and find the ``DefaultCharacter``
class. It’s quite a bit down in this module so you might want to search
using your editor’s search function.

.. _gotten Evennia started: Getting-Started.html
.. _reserved Python keyword: https://docs.python.org/2.5/ref/keywords.html
.. _Python’s standard naming style: https://github.com/evennia/evennia/blob/master/CODING_STYLE.md#a-quick-list-of-code-style-points
.. _handle: https://docs.python.org/2/tutorial/errors.html
.. _duck typing: https://en.wikipedia.org/wiki/Duck_typing
.. _unicode: https://sv.wikipedia.org/wiki/Unicode
.. _familiarize yourself with it: https://en.wikipedia.org/wiki/Class-based_programming
.. _is covered by our directory overview: https://github.com/evennia/evennia/wiki/Directory-Overview#evennia-library-layout
.. _online on github: https://github.com/evennia/evennia/tree/master/evennia
.. _the text justify function: https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L181
.. _the “flat” API: https://github.com/evennia/evennia/wiki/Evennia-API
.. _just look at the documenation: https://github.com/evennia/evennia/wiki/evennia#typeclasses
.. _is imported from: https://github.com/evennia/evennia/blob/master/evennia/__init__.py#L137
.. _evennia/objects/objects.py: https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py
