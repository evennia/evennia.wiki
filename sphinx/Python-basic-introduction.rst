Python basic introduction
=========================

This is a guide to the basics of using Python with Evennia. It’s aimed
at you with limited or no programming/Python experience. But also if you
are an experienced programmer new to Evennia or Python you might still
pick up a thing or two. It is by necessity brief and low on detail.
There are countless Python guides and tutorials, books and videos out
there for learning more in-depth - use them!

**Contents:**

-  `Evennia Hello world`_
-  `Importing modules`_
-  `Parsing Python errors`_
-  `Our first function`_
-  `On the subject of objects`_
-  `Exploring the Evennia library`_
-  `Tweaking our Character class`_
-  `The Evennia shell`_
-  `Where to go from here`_

This quickstart assumes you have `gotten Evennia started`_. You should
make sure that you are able to see the output from the server in the
console from which you started it. Log into the game either with a mud
client on ``localhost:4000`` or by pointing a web browser to
``localhost:4001/webclient``. Log in as your superuser (the user you
created during install).

Below, lines starting with a single ``>`` means command input.

Evennia Hello world
~~~~~~~~~~~~~~~~~~~

The ``@py`` (or ``!`` which is an alias) command allows you as a
superuser to run raw Python from in-game. From the game’s input line,
enter the following:

.. code:: python

    > @py print("Hello World!")

You won’t see any return in Evennia though, instead you will just see:

::

    >>> print('Hello world!)'
    Done (use self.msg() if you want to catch output)

To understand what is going on: some extra info: The ``print(...)``
*function* is the basic, in-built way to output text in Python. The
quotes ``"..."`` means you are inputing a *string* (i.e. text). You
could also have used single-quotes ``'...'``, Python accepts both.

    Note: In Python 2 (which is what Evennia currently supports),
    ``print`` is sort of special and you can actually skip the
    parenthesis and just write ``print "Hello world!"``. It’s a good
    idea to get used to ``print(...)`` though, that’s the only way to
    print in later Python versions.

The first return line (with ``>>>``) is just ``@py`` echoing what you
input (we won’t include that in the examples henceforth) and the last
line just says the ``@py`` command finished. Where is our hello world?
In Evennia, ``print`` does not print in-game. Instead it prints to the
console or terminal you ran Evennia from. If you look at that window you
will find it next to the log time stamp:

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
in the path when importing).

    If you look in the folder you’ll also often find new files ending
    with ``.pyc``. These are compiled Python binaries that Python
    auto-creates when running code. Just ignore them, you should never
    edit those anyway.

When you import the module, the top “level” of it will execute. In this
case, it will print “Hello World” to the console window.

Parsing Python errors
~~~~~~~~~~~~~~~~~~~~~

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

This is called a *traceback*. Python is very friendly and will most of
the time be telling you exactly what and were things are wrong. It’s
important that you learn to parse tracebacks you see. Let’s look at this
one. A traceback is to be read from the bottom up. The last line is the
error Python balked at, while the two lines above it details exactly
where that error was encountered.

#. An error of type ``NameError`` is the problem …
#. … more specifically it is due to the variable ``me`` not being
   defined.
#. This happened on the line ``me.msg("Hellow world")`` …
#. … which is on line ``1`` of the file ``./world/test.py``.

In our case the traceback is short. There may be many more lines above
it, tracking just how different modules called each other until it got
to the faulty line. That can sometimes be useful information, but
reading from the bottom is always a good start.

The ``NameError`` we see here is due to a module being its own isolated
thing. It knows nothing about the environment into which it is imported.
It knew what ``print`` is because that is a special `reserved Python
keyword`_. But ``me`` is *not* such a reserved word. As far as the
module is concerned ``me`` is just coming from nowhere. hence the
``NameError``.

Our first function
~~~~~~~~~~~~~~~~~~

Let’s see if we can resolve that ``NameError`` from the previous
section. We know that ``me`` is defined at the time we use the ``@py``
command. We know this because if we do
``me.msg("Hello World") directly in-game it works fine. What if we could *send* that``\ me\ ``to the``\ test.py\`
module so it knows what it is? One way to do this is with a *function*.

Change your ``mygame/world/test.py`` file to look like this:

.. code:: python

    def hello_world(who):
        who.msg("Hello World!")

There are some important things to remember when writing these lines of
code:

-  Capitalization matters in Python. So it must be ``def`` and not
   ``DEF``, ``who`` is not the same as ``Who`` etc.
-  Indentation matters in Python. The second line must be indented or
   it’s not valid code. You should also use a consistent indentation
   length. We *strongly* recommend that you set up your editor to always
   indent 4 spaces (not tabs) when you press the TAB key - it will make
   your life a lot easier.
-  ``def`` is short for ``define`` and defines a *function* (or a
   *method*, if sitting on an object). This is a `reserved Python
   keyword`_.
-  A function name can not have spaces but otherwise we could have
   called it almost anything. To know what the function does we call it
   ``hello_world``. Evennia follows `Python’s standard naming style`_
   with lowercase letters and underscores.
-  ``who`` is what we call the *argument* to our function. We could have
   named it anything and we could also have multiple arguments seprated
   by commas. What ``who`` is depends on what we pass to this function
   when we *call* it later (read on).
   The colon (``:``) at the end of the first line indicates that the
   header of the function is complete.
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

    > @reload
    > @py import world.test

You’ll find that *nothing* happens. That is because the function in our
module won’t do anything just by importing it. It will only act when we
*call* it. We will need to enter the module we just imported and do so.

.. code:: python

    > @py import world.test ; world.test.hello_world(me)
    Hello world!
     Done (use self.msg() if you want to catch output)

There is our “Hello World”! The ``;`` is the way to put multiple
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
    error that these things have no attribute ``msg``. If you are
    familiar with other programming languages you may be tempted to
    start *validating* ``who`` to make sure it works as expected. This
    is usually not recommended in Python which suggests it’s better to
    `handle`_ the error if it happens rather than to make a lot of code
    to prevent it from happening. See also `duck typing`_.

On the subject of objects
~~~~~~~~~~~~~~~~~~~~~~~~~

Let’s learn some more about this ``me`` thing that we are passing around
all over the place. In the following we assume that we named our
superuser Character “Christine”.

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

A *class* is like a “factory” or blueprint. From a class you then create
individual *instances*. So if class is\ ``Dog``, an instance of ``Dog``
might be ``fido``. Our in-game persona is of a class ``Character``. The
superuser ``christine`` is an *instance* of the ``Character`` class.
This is an important concept in *object oriented programming*. You are
wise to `familiarize yourself with it`_ a little.

The string ‘typeclasses.characters.Character’ we got from the ``type()``
function is not arbitrary. It exactly describes where to find the python
code describing this class. Python treats source code files on your hard
drive (known as *modules*) as well as folders (known as *packages*) as
objects that you access with the ``.`` operator. It starts looking at a
place that Evennia has set up for you - namely the root of your own game
directory.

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
    (Doc string for module)
    """

    from evennia import DefaultCharacter

    class Character(DefaultCharacter):
        """
        (Doc string for class)
        """
        pass

Similarly to the little ``hello.py`` we did before, this is an example
of full, multi-line Python code. Those triple-quoted strings are used
for strings that have line breaks in them. When they appear on their own
like this, at the top of a python module, class or similar they are
called *doc strings*. Doc strings are read by Python and is used for
producing online help about the function/method/class/module. By
contrast, a line starting with ``#`` is a *comment*. It is ignored
completely by Python and is only useful to help guide a human to
understand the code.

The line

.. code:: python

        class Character(DefaultCharacter):

means that the class ``Character`` is a *child* of the class
``DefaultCharacter``. This is called *inheritance* and is another
fundamental concept. Note that the only piece of code in the class
(except the doc string) is ``pass``. The ``pass`` literally means “do
nothing”. It’s a filler statement. But you can log in and use Characters
just fine out of the box. Where’s all the code?

The answer is that the code is *inherited* from its parent,
``DefaultCharacter``. And that in turn may inherit from *its* parent(s).
Since our child, ``Character`` is empty, its functionality is *exactly
identical* to that of its parent. However, the moment we add new things
to Character, these will take precedence. And if we add something that
already existed in the parent, our child-version will *override* the
version in the parent. This is very practical: It means that we can let
the parent do the heavy lifting and only tweak the things we want to
change. It also means that we could easily have many different Character
classes, all inheriting from ``DefaultCharacter`` but changing different
things. And those can in turn also have children …

Exploring the Evennia library
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Let’s figure out how to tweak ``Character``. Right now we don’t know
much about ``DefaultCharacter`` though. Without knowing that we don’t
know what to override. At the top of the file you find

.. code:: python

    from evennia import DefaultCharacter

This is an ``import`` statement again, but on a different form.
``from ... import ...`` is very commonly used and allows you to
precisely dip into a module to extract just the component you need to
use. In this case we head into the ``evennia`` package to get
``DefaultCharacter``.

Where is ``evennia``? To find it you need to go to the ``evennia``
folder (repository) you originally cloned from us. If you open it, this
is how it looks:

::

    evennia/
       __init__.py
       bin/
       CHANGELOG.txt etc.
       ...
       evennia/ 
       ...

There are lots of things in there. There are some docs but most of those
have to do with the distribution of Evennia and does not concern us
right now. The ``evennia`` subfolder is what we are looking for. *This*
is what you are accessing when you do ``from evennia import ...``,
because this is what Evennia sets up when it starts. The exact layout of
the Evennia library `is covered by our directory overview`_. You can
also explore it `online on github`_.

The structure of the library directly reflects how you import from it.

-  To, for example, import `the text justify function`_ from
   ``evennia/utils/utils.py`` you would do
   ``from evennia.utils.utils import justify``. In your code you could
   then just call ``justify(...)`` to access its functionality.
-  You could also do ``from evennia.utils import utils``. In code you
   would then have to write ``utils.justify(...)``. This is practical if
   want a lot of stuff from that ``utils.py`` module and don’t want to
   import each component separately.
-  You could also do ``import evennia``. You would then have to enter
   the full ``evennia.utils.utils.justify(...)`` every time. Using
   ``from`` is usually easier and better.
-  See `this overview`_ about the different ways to import in Python.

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
    ``import evennia.DefaultCharacter`` will not work. See `more about
    the Flat API here`_.

Tweaking our Character class
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the previous section we traced the parent of our ``Character`` class
to be ``DefaultCharacter`` in `evennia/objects/objects.py`_. Open that
file find the ``DefaultCharacter`` class. It’s quite a bit down in this
module so you might want to search using your editor’s (or browser’s)
search function. Once you find it, you’ll find that the class starts
like this:

.. code:: python

    class DefaultCharacter(DefaultObject):
        ...

So ``DefaultCharacter`` is in *itself* a child of something called
``DefaultObject``! If you look at the class, you’ll find that it defines
a few methods that do specific things for Characters (follow in the code
to see if you can see roughly where things happen):

-  ``basetype_setup`` is called by Evennia only once, when a Character
   is first created. In the ``DefaultCharacter`` class it sets some
   particular `Locks`_ so that people can’t pick up and puppet
   Characters just like that. It also adds the `Character Cmdset`_ so
   that Characters always can accept command-input (this should usually
   not be modified - the normal hook to override is
   ``at_object_creation``, which is called after ``basetype_setup``
   (it’s in the parent)).
-  ``at_after_move`` makes it so that every time the Character moves,
   the ``look`` command is autimatically fired (this would not make
   sense for just any regular Object).
-  ``at_pre_puppet`` is called when an Account begins to puppet this
   Character. When not puppeted, the Character is hidden away to a
   ``None`` location. This brings it back to the location it was in
   before. Without this, “headless” Characters would remain in the game
   world just standing around.
-  ``at_post_puppet`` is called when puppeting is complete. It echoes a
   message to the room that his Character has now connected.
-  ``at_post_unpuppet`` is called once stopping puppeting of the
   Character. This hides away the Character to a ``None`` location
   again.
-  There are also some utility properties which makes it easier to get
   some time stamps from the Character.

We won’t override any of these, instead we’ll look at what is provided
by the ``DefaultObject`` parent. It’s in the same module as
``DefaultCharacter``, you just need to scroll up near the top:

.. code:: python

    class DefaultObject(with_metaclass(TypeclassBase, ObjectDB)):
        ...

    As can be seen ``DefaultObject`` also has (multiple) parents. We
    won’t go into the details of [Multiple
    Inheritance)[https://docs.python.org/2/tutorial/classes.html#multiple-inheritance]
    or `Metaclasses`_ in this introduction. The general rule is that if
    you realize that you need them, you already know enough to use them.
    If you are interested to look, you can find ``TypeclassBase`` in
    `evennia/typeclasses/models.py`_ and ``ObjectDB`` in
    `evennia/objects/models.py`_.

As mentioned, due to inheritance, our ``Character`` class (back in our
game folder) has access to all of the methods of its parents. And those
parents have access to the methods of *their* parents. Remember the
``at_pre_puppet`` we looked at in ``DefaultCharacter``? If you look at
the ``at_pre_puppet`` hook as defined in ``DefaultObject`` you’ll find
it to be completely empty (just a ``pass``). So if you puppet a regular
object it won’t be hiding/retrieving the object when you unpuppet it.
The ``DefaultCharacter`` class *overrides* its parent’s functionality
with a version of its own. And since it’s ``DefaultCharacter`` that our
``Character`` class inherits back in our game dir, that version of
``at_pre_puppet`` is what we’ll get. Anything not explicitly overridden
will be passed down as-is.

We should never modify anything inside the ``evennia`` folder. Only time
you would want that is if you are planning to release a bug fix or new
feature for Evennia itself. Instead you *override* the default
functionality from your game dir.

To conclude our little forray into classes, objects and inheritance,
let’s edit our ``Character`` class to override a method. In
``DefaultObject``, locate the ``at_before_say`` method:

.. code:: python

        def at_before_say(self, message, **kwargs):
            """
            (doc string here)
            """
            return message

If you read the doc string you’ll find that this can be used to modify
the output of ``say`` before it goes out. By default it doesn’t do
anything. It just takes the ``message`` input and ``return``\ s it back
just the way it was. The ``return`` is another reserved Python word.

    We won’t go into ``self`` and ``**kwargs`` here, but they are also
    important to understand. To understand the ``self``, `look here for
    an explanation about methods`_ and `here for ``**kwargs```_.

Now, open your game folder and edit
``mygame/typeclasses/characters.py``. Locate your ``Character`` class
and modify it as such:

.. code:: python

    class Character(DefaultCharacter):
        """
        (docstring here)
        """
        def at_before_say(self, message, **kwargs):
            "Called before say, allows for tweaking message"
            return "{} ...".format(message)

You could also copy&paste the relevant method from ``DefaultObject``
here to get the full doc string. For more complex methods, or if you
only want to change some small part of the default behavior,
copy&pasting may be the sanest way to go.

What is new here is that we return a formatted string with ``return``.
Inserting ``{}`` in the string acts a place holders for the
``.format()`` method’s arguments. In this case we are inserting the
original ``message`` into the place of the ``{}``, returning a new
string where that message is always followed by an ellipsis (``...``).

In-game, now try

::

    > @reload
    > say Hello
    You say, "Hello ..."

An ellipsis ``...`` is added to what you said! This is a silly example
but you have just made your first code change to core functionality -
without touching any of Evennia’s original code!

    For sane overriding of parent methods you should also be aware of
    Python’s `super`_, which allows you to call the methods defined on a
    parent in your child class.

The Evennia shell
~~~~~~~~~~~~~~~~~

We have so far explored using ``@py`` for inserting Python directly
in-game. We have also tried to modify external code modules. There is a
third way for conveniently explore Evennia and Python - the Evennia
shell.

First ``cd`` to your game folder and make sure any needed virtualenv is
running.

::

    > pip install ipython      # only needed once
    > evennia shell

The ``ipython`` program is just a nicer interface to the Python
interpreter - you only need to install it once, after which Evennia will
use it automatically. You will now be in a Python prompt.

::

    IPython ...
    ...
    In [1]:

IPython has some very nice ways to explore what Evennia has to offer.

.. code:: python

    > import evennia
    > evennia.<TAB>

That is, write ``evennia.`` and press the Tab key. You will be presented
with a list of all available resources in the Evennia Flat API.

.. code:: python

    > from evennia import DefaultCharacer
    > DefaultChracter.at_before_say?

A single ``?`` will show you the help string we looked at earlier. Use
``??`` to get the source code for the ``at_before_say``. This is very
convenient for exploring the code.

Where to go from here
~~~~~~~~~~~~~~~~~~~~~

This should give you a good start using Python with Evennia. From here
on you are wise to head back to the `Tutorials`_ page.

If you are completely new to programming or Python you might want to
look at a more formal Python tutorial. After that, head onto one of the
beginning-level Evennia tutorials to gradually build up your
understanding.

Good luck!

.. _Evennia Hello world: #evennia-hello-world
.. _Importing modules: #importing-modules
.. _Parsing Python errors: #parsing-python-errors
.. _Our first function: #our-first-function
.. _On the subject of objects: #on-the-subject-of-objects
.. _Exploring the Evennia library: #exploring-the-evennia-library
.. _Tweaking our Character class: #tweaking-our-character-class
.. _The Evennia shell: #the-evennia-shell
.. _Where to go from here: #where-to-go-from-here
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
.. _this overview: http://effbot.org/zone/import-confusion.htm
.. _the “flat” API: https://github.com/evennia/evennia/wiki/Evennia-API
.. _just look at the documenation: https://github.com/evennia/evennia/wiki/evennia#typeclasses
.. _is imported from: https://github.com/evennia/evennia/blob/master/evennia/__init__.py#L137
.. _more about the Flat API here: https://github.com/evennia/evennia/wiki/Evennia-API
.. _evennia/objects/objects.py: https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py
.. _Locks: Locks.html
.. _Character Cmdset: Command-Sets.html
.. _Metaclasses: http://www.onlamp.com/pub/a/python/2003/04/17/metaclasses.html
.. _evennia/typeclasses/models.py: https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L72
.. _evennia/objects/models.py: https://github.com/evennia/evennia/blob/master/evennia/objects/models.py
.. _look here for an explanation about methods: https://stackoverflow.com/questions/3786881/what-is-a-method-in-python
.. _here for ``**kwargs``: https://stackoverflow.com/questions/1769403/understanding-kwargs-in-python
.. _super: https://docs.python.org/2/library/functions.html#super
.. _Tutorials: https://github.com/evennia/evennia/wiki/Tutorials
