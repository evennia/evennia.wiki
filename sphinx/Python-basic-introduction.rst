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
available in the ``@py`` command (also ``self`` works). It represents
“us”, the ones calling the ``@py`` command. The ``me`` is an example of
an *Object instance*. Objects are fundamental in Python and Evennia. The
``me`` object not only represents the character we play in the game, it
also contains a lot of useful resources for doing things with that
Object. One such resource is ``msg``. ``msg`` works like ``print``
except it sends the text to the object it is attached to instead of to
the console log.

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

    > @py import game.test

Since ``print`` doesn’t print in-game you need to look in the log
window. You’ll find our greeting appeared. What we did was that we
*imported* our new python module. When the module is imported, it is
also executed printing out hello.

More about ourselves
~~~~~~~~~~~~~~~~~~~~

Let’s say we named our Character “Christine” when we logged in. Let’s
examine ourselves a bit.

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

A class is like a factory or blueprint. The actual Python code
describing an object is in its class - you then create an *instance* of
this class and make that instance unique and individual. Our in-game
persona is represented by an instance named ``MyCharacter``.

The name ‘typeclasses.characters.Character’ is not an arbitrary name. It
exactly describes where to find the python code describing this class.
Python treats source code files on your hard drive (known as *modules*)
as well as folders (known as *packages*) as objects that you access with
the ``.`` operator. It starts looking at a place that Evennia has set up
for you - namely the root of your own game directory.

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

While we have so far only been entering single lines of Python in
``@py``, this is an example of full, multi-line Python code. Those
triple-quoted strings are used for strings that have line breaks in
them. When they appear on their own like this, at the top of a python
module, class or similar they are called *doc strings*. Doc strings are
used for producing online help. By contrast, a line starting with ``#``
is a *comment* that is ignored completely by Python.

It’s important to remember that ``self`` is *not* standard Python! It is
only available because that’s how the ``@py`` command is designed (It is
very convenient though). The

Greeting the room
~~~~~~~~~~~~~~~~~

Understanding Errors
~~~~~~~~~~~~~~~~~~~~

Python is very good at creating informative error messages, called
*tracebacks*.

.. _gotten Evennia started: Getting-Started.html
.. _unicode: https://sv.wikipedia.org/wiki/Unicode
