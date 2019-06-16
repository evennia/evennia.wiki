Parsing command arguments, theory and best practices
====================================================

This tutorial will elaborate on the many ways one can parse command
arguments. The first step after `adding a command`_ usually is to parse
its arguments. There are lots of ways to do it, but some are indeed
better than others and this tutorial will try to present them.

If you’re a Python beginner, this tutorial might help you a lot. If
you’re already familiar with Python syntax, this tutorial might still
contain useful information. There are still a lot of things I find in
the standard library that come as a surprise, though they were there all
along. This might be true for others.

In this tutorial we will:

-  Parse arguments with numbers.
-  Parse arguments with delimiters.
-  Parse argument containing object names.
-  Take a look at optional arguments.

What are command arguments?
---------------------------

I’m going to talk about command arguments and parsing a lot in this
tutorial. So let’s be sure we talk about the same thing before going any
further:

    A command is an Evennia object that handles specific user input.

For instance, the default ``look`` is a command. After having created
your Evennia game, and connected to it, you should be able to type
``look`` to see what’s around. In this context, ``look`` is a command.

    Command arguments are additional text passed after the command.

Following the same example, you can type ``look self`` to look at
yourself. In this context, ``self`` is the text specified after
``look``. ``" self"`` is the argument to the ``look`` command.

Part of our task as a game developer is to connect user inputs (mostly
commands) with actions in the game. And most of the time, entering
commands is not enough, we have to rely on arguments for specifying
actions with more accuracy.

Take the ``say`` command. If you couldn’t specify what to say as a
command argument (``say hello!``), you would have trouble communicating
with others in the game. One would need to create a different command
for every kind of word or sentence, which is, of course, not practical.

Last thing: what is parsing?

    In our case, parsing is the process by which we convert command
    arguments into something we can work with.

We don’t usually use the command argument as is (which is just text, of
type ``str`` in Python). We need to extract useful information. We might
want to ask the user for a number, or the name of another character
present in the same room. We’re going to see how to do all that now.

Working with strings
--------------------

In object terms, when you write a command in Evennia (when you write the
Python class), the arguments are stored in the ``args`` attribute. Which
is to say, inside your ``func`` method, you can access the command
arguments in ``self.args``. For instance, look at this example:

.. code:: python

    class CmdTest(Command):

        """
        Test command.

        Syntax:
          test [argument]

        Enter any argument after test.

        """
        
        key = "test"
        
        def func(self):
            self.msg("You have entered: {}.".format(self.args))

If you add this command and test it, you will receive exactly what you
have entered without any parsing:

::

    > test Whatever
    You have entered:  Whatever.
    > test
    You have entered: .

    The lines starting with ``>`` indicate what you enter into your
    client. The other lines are what you receive from the game server.

Notice two things here:

#. The left space between our command key (“test”, here) and our command
   argument is not removed. That’s why there are two spaces in our
   output at line 2. Try entering something like “testok”.
#. Even if you don’t enter command arguments, the command will still be
   called with an empty string in ``self.args``.

Perhaps a slight modification to our code would be appropriate to see
what’s happening. We will force Python to display the command arguments
as a debug string using a little shortcut.

.. code:: python

    class CmdTest(Command):

        """
        Test command.

        Syntax:
          test [argument]

        Enter any argument after test.

        """
        
        key = "test"
        
        def func(self):
            self.msg("You have entered: {!r}.".format(self.args))

The only line we have changed is the last one, and we have added ``!r``
between our braces to tell Python to print the debug version of the
argument (the repr-ed version). Let’s see the result:

::

    > test Whatever
    You have entered: ' Whatever'.
    > test
    You have entered: ''.
    > test And something with '?
    You have entered: " And something with '?".

This displays the string in a way you could see it in the Python
interpreter. It might be easier to read… to debug, anyway.

I insist so much on that point because it’s crucial: the command
argument is just a string (of type ``str``) and we will use this to
parse it. What you will see is mostly not Evennia-specific, it’s
Python-specific and could be used in any other project where you have
the same need.

Stripping
~~~~~~~~~

As you’ve seen, our command arguments are stored with the space. And the
space between the command and the arguments is often of no importance.

    Why is it ever there?

Evennia will try its best to find a matching command. If the user enters
your command key with arguments (but omits the space), Evennia will
still be able to find and call the command. You might have seen what
happened if the user entered ``testok``. In this case, ``testok`` could
very well be a command (Evennia checks for that) but seeing none, and
because there’s a ``test`` command, Evennia calls it with the arguments
``"ok"``.

But most of the time, we don’t really care about this left space, so you
will often see code to remove it. There are different ways to do it in
Python, but a command use case is the ``strip`` method on ``str`` and
its cousins, ``lstrip`` and ``rstrip``.

-  ``strip``: removes one or more characters (either spaces or other
   characters) from both ends of the string.
-  ``lstrip``: same thing but only removes from the left end (left
   strip) of the string.
-  ``rstrip``: same thing but only removes from the right end (right
   strip) of the string.

Some Python examples might help:

.. code:: python

    >>> '   this is '.strip() # remove spaces by default
    'this is'
    >>> "   What if I'm right?   ".lstrip() # strip spaces from the left
    "What if I'm right?   "
    >>> 'Looks good to me...'.strip('.') # removes '.'
    'Looks good to me'
    >>> '"Now, what is it?"'.strip('"?') # removes '"' and '?' from both ends
    'Now, what is it'

Usually, since we don’t need the space separator, but still want our
command to work if there’s no separator, we call ``lstrip`` on the
command line arguments:

.. code:: python

    class CmdTest(Command):

        """
        Test command.

        Syntax:
          test [argument]

        Enter any argument after test.

        """
        
        key = "test"
        
        def func(self):
            args = self.args.lstrip()
            self.msg("You have entered: {!r}.".format(args))

Let’s try it:

::

    > test Whatever
    You have entered: 'Whatever'.
    > test
    You have entered: ''.
    > test And something with '?
    You have entered: "And something with '?".
    > test     And something with lots of spaces
    You have entered: 'And something with lots of spaces'.

Spaces at the end of the string are kept, but all spaces at the
beginning are removed:

    ``strip``, ``lstrip`` and ``rstrip`` without arguments will strip
    spaces, line breaks and other common separators. You can specify one
    or more characters as a parameter. If you specify more than one
    character, all of them will be stripped from your original string.

Convert arguments to numbers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As pointed out, ``self.args`` is a string (of type ``str``). What if we
want the user to enter a number?

Let’s take a very simple example: creating a command, ``roll``, that
allows to roll a dice with just 6 figures. The player has to guess the
number, specifying the number as argument. To win, the player has to
match the number with the dice. Let’s see an example:

::

    > roll 3
    You roll a dice.  It lands on the number 4.
    You played 3, you have lost.
    > dice 1
    You roll a dice.  It lands on the number 2.
    You played 1, you have lost.
    > dice 1
    You roll a dice.  It lands on the number 1.
    You played 1, you have won!

If that’s your first commandd, it’s a good opportunity to try to write
it. A command with a simple and finite role always is a good starting
choice. Here’s how we could (first) write it… but it won’t work as is, I
warn you:

.. code:: python

    from random import randint

    from evennia import Command

    class CmdRoll(Command):

        """
        Play random, enter a number and try your luck.
        
        Usage:
          roll <number>
        
        Enter a valid number as argument.  A random dice will be rolled and you
        will win if you have specified the correct number.
        
        Example:
          roll 3
        
        """
        
        key = "roll"
        
        def func(self):
            args = self.args.lstrip()
            
            # Roll a random dice
            figure = randint(1, 6) # return a pseudo-randon number between 1 and 6, including both
            self.msg("You roll a dice.  It lands on the number {}.".format(figure))
            
            if args == figure: # THAT WILL BREAK!
                self.msg("You played {}, you have lost.".format(args))
            else:
                self.msg("You played {}, you have won!".format(args))

If you try this code, Python will complain that you try to compare a
number with a string: ``figure`` is a number and ``self.args`` is a
string and can’t be compared as-is in Python. Python doesn’t do
“implicit converting” as some languages do. By the way, this might be
annoying sometimes, and other times you will be glad it tries to
encourage you to be explicit rather than implicit about what to do. This
is an ongoing debate between programmers. let’s move on!

So we need to convert the command argument from a ``str`` into an
``int``. There are a few ways to do it. If you have read the `Python
documentation about the str methods`_, you might have noticed
``isdigit`` and ``isdecimal``. And here’s why we won’t use either:

    | str.isdecimal()
    | Return true if all characters in the string are decimal characters
      and there is at least one character, false otherwise.

Looks good so far…

    Decimal characters are those that can be used to form numbers in
    base 10, e.g. U+0660, ARABIC-INDIC DIGIT ZERO. Formally a decimal
    character is a character in the Unicode General Category “Nd”.

Hu, not so good. So basically, if we used ``isdecimal``, it would return
``True`` if the user specified Arabic digits which is probably not what
you want.

You might want to turn toward regular expressions but you might also
think that’s overkill for such a simple step. Admittedly, you could use
regular expressions for command parsing, but you’ll have to decide if it
really makes your code cleaner and easier to debug.

So… ``isdecimal`` and ``isdigit`` are out. You might think, “well, I
don’t really care, I’ll work with ASCII anyway”, but at this time with
international users, it might not be a wise step to assume everybody
uses ASCII, even if your game is in English.

Python has a philosophy which might be worth learning for it might make
your life easier while coding in Python (no, it might not help for
anything else, unfortunately). One of its principles is the following:

    It’s easier to ask for forgiveness than permission.

What it means is that instead of looking at the ``str`` method for ways
to identify a number, let’s try to convert. And be ready in case it
doesn’t work. In other words: let’s be ready for the exception
(forgiveness) rather than ask for permission (with a condition).

Converting a ``str`` into an ``int`` in Python is extremely simple: just
use the ``int`` method, give it the string and it returns an integer, if
it could. If it can’t, it will raise ``ValueError``. So we’ll need to
catch that. Here’s a new attempt at our command with this converting:

.. code:: python

    from random import randint

    from evennia import Command

    class CmdRoll(Command):

        """
        Play random, enter a number and try your luck.
        
        Usage:
          roll <number>
        
        Enter a valid number as argument.  A random dice will be rolled and you
        will win if you have specified the correct number.
        
        Example:
          roll 3
        
        """
        
        key = "roll"
        
        def func(self):
            args = self.args.lstrip()
            
            # Convert to int if possible
            try:
                entered = int(args)
            except ValueError:
                self.msg("{} is not a valid number.".format(args))
                return
            
            # Roll a random dice
            figure = randint(1, 6) # return a pseudo-randon number between 1 and 6, including both
            self.msg("You roll a dice.  It lands on the number {}.".format(figure))
            
            if entered == figure: # THAT WILL BREAK!
                self.msg("You played {}, you have lost.".format(args))
            else:
                self.msg("You played {}, you have won!".format(args))

If you try this command, it will work as expected this time: the number
ifs converted as it should and compared to the dice roll. You might
spend some minutes playing this game. Time out!

Something else we could want to address: in our small example, we only
want the user to enter a positive number between 1 and 6. And the user
can enter ``roll 0`` or ``roll -8`` or ``roll 208`` for that matter, the
game still works. It might be worth addressing. Again, you could write a
condition to do that, but since we’re catching an exception, we might
end up with something cleaner by grouping:

.. code:: python

    from random import randint

    from evennia import Command

    class CmdRoll(Command):

        """
        Play random, enter a number and try your luck.
        
        Usage:
          roll <number>
        
        Enter a valid number as argument.  A random dice will be rolled and you
        will win if you have specified the correct number.
        
        Example:
          roll 3
        
        """
        
        key = "roll"
        
        def func(self):
            args = self.args.lstrip()
            
            # Convert to int if possible
            try:
                entered = int(args)
                if not 0 < entered <= 6: raise ValueError
            except ValueError:
                self.args("{} is not a valid number.".format(args))
                return
            
            # Roll a random dice
            figure = randint(1, 6) # return a pseudo-randon number between 1 and 6, including both
            self.msg("You roll a dice.  It lands on the number {}.".format(figure))
            
            if entered == figure: # THAT WILL BREAK!
                self.msg("You played {}, you have lost.".format(args))
            else:
                self.msg("You played {}, you have won!".format(args))

Using grouped exceptions like that makes our code easier to read, but if
you feel more comfortable checking, afterward, that the number the user
entered is in the right range, you can do so in a latter condition.

Several arguments
-----------------

Spaces and other delimiters
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Splitting
~~~~~~~~~

Parsing object names
--------------------

Searching for one object
~~~~~~~~~~~~~~~~~~~~~~~~

Searching for several objects
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _adding a command: Adding-Command-Tutorial.html
.. _Python documentation about the str methods: https://docs.python.org/3/library/stdtypes.html
