Debugging
=========

If you’ve ever created an error in your game, in a command, a typeclass,
or some other parts of your code, and if you couldn’t understand the
error without adding an incredible quantity of ``print`` statements,
debugging will earn you considerable time. Debugging is a process in
which you ask the running program to stop at one point and explain you,
in details, what it does, in order to understand why an error occurs.
This tutorial is dedicated to ``pdb``, `the Python debugger`_ available
out-of-the-box, no matter what platform your game runs on. There’s no
need to install a fancy IDE to run a good debugger. ``pdb`` works with
Evennia code, with a few little quirks to keep in mind.

Evennia and pdb
---------------

Being `the Python debugger`_ available in the standard library, ``pdb``
works on most projects using Python without problem. Evennia is no
exception. There are actually two steps to use the debugger in your game
(the next step is detailed in the rest of the documentation, since it’s
the most important one):

#. Run Evennia in interactive mode (with the ``-i`` option). This is a
   requirement, because ``pdb`` will try to dialogue with you, the
   developer, using a prompt not unlike the one you can see in the
   Python interpreter. So you need to start Evennia and have Evennia’s
   input directly linked (to your keyboard, in this case):
   ``evennia start -i``
#. Choose a breaking point: if you have an error in your code, you’ll
   need to decide at which point you want to start “debugging” and see
   what happens. You don’t want to watch every single line being
   executed starting with Evennia’s start, not very often anyway.

    DO NOT INSTALL pdb. It is part of the Python standard library, and
    as such, you don’t need to run ``pip`` or anything. To be sure it’s
    there, you can open your Python terminal and type ``import pdb``.

A simple line to begin debugging
--------------------------------

When you get an error and a nice, clean traceback, that will give you
some information regarding where the error occurs. If not, the error
itself could help. You know, for instance, that you have added a command
but whenever it runs, it crashes. Put the following line to start
debugging just before the part that, in your opinion, generates an
error:

.. code:: python

    import sys, pdb;dbg = pdb.Pdb(stdout=sys.__stdout__);dbg.set_trace()

The advantage of having everything on a single line is that it’s easy to
insert when you need it, and easy to remove when you don’t need it
anymore. If you’re curious, you can read the following paragraph
explaining what this line does, but you don’t have to, and can skip it
to see its result.

#. We first import ``pdb`` and ``sys``. ``pdb`` is the debugger itself,
   ``sys`` is one of the way to reach the system with Python.
#. We create a debugger instance, named ``dbg``. That’s where the steps
   might differ from another tutorial. The reason for doing it this way
   is that we have to create a debugger that will use standard output.
   If you don’t create the debugger and use ``pdb.set_trace()``
   directly, the ``pdb`` outputs will be displayed like lines in logs,
   including the prompt, which doesn’t make debugging as easy.
#. We then use the ``set_trace()`` method on the debugger, which is one
   of several ways to set a breaking point at this very line and ask the
   debugger to show us what will happen afterward.

A simple example
----------------

The debugger could be useful in different cases, but to begin with,
let’s see it working in a command. You can type or learn from the
following simple “test” command:

.. code:: python

    # In commands/command.py
    # ...

    class CmdTest(Command):

        """
        A test command just to test pdb.

        Usage:
            test

        """

        key = "test"

        def func(self):
            import sys, pdb;dbg = pdb.Pdb(stdout=sys.__stdout__);dbg.set_trace()
            obj = self.search(self.args)
            self.msg("You've found {}.".format(obj.get_display_name()))

There are purposefully some errors in this command. You can add it,
however, to your character command set.

If you type ``test`` in your game, everything will freeze. You won’t get
any feedback from the game, and you won’t be able to enter any command
(nor anyone else). It’s because the debugger has started in your
console, and you will find it here.

::

    ...
    > .../mygame/commands/command.py(79)func()
    -> obj = self.search(self.args)
    (Pdb)

``pdb`` welcomes you to debugging in a pleasant way by reminding you
where it has stopped execution, what line is about to be executed (in
our case, ``obj = self.search(self.args)``), and ask what you would like
to do. What you would like to do, obviously, is understand the error
through examining the code, and ``pdb`` gives you several commands to do
so.

pdb’s main commands
-------------------

Listing surrounding lines of code
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When you have the ``pdb`` prompt ``(Pdb)``, you can type in different
commands to explore the code. The first one you should know is ``list``
(you can type ``l`` for short):

::

    (Pdb) l
     74
     75         key = "test"
     76
     77         def func(self):
     78             import sys, pdb;dbg = pdb.Pdb(stdout=sys.__stdout__);dbg.set_tra
    ce()
     79  ->         obj = self.search(self.args)
     80             self.msg("You've found {}.".format(obj.get_display_name()))
    [EOF]
    (Pdb) 

Okay, this didn’t do anything spectacular, but when you become more
confident with ``pdb`` and find yourself in lots of different files, you
sometimes need to see what’s around in code. Notice that there is a
little arrow (``->``) before the line that is about to be executed.

This is important: **about to be**, not **has just been**. You need to
tell ``pdb`` to go on (we’ll soon see how).

Examining variables
~~~~~~~~~~~~~~~~~~~

``pdb`` allows you to examine variables (or really, to run any Python
instruction). It is very useful to know the values of variables at a
specific line. To see a variable, just type its name (as if you were in
the Python interpreter, which is not exactly wrong):

::

    (Pdb) self
    <commands.command.CmdTest object at 0x045A0990>
    (Pdb) self.args
    u''
    (Pdb) self.caller
    <Character: XXX>
    (Pdb) 

If you try to see the variable ``obj``, you’ll get an error:

::

    (Pdb) obj
    *** NameError: name 'obj' is not defined
    (Pdb) 

That figures, since at this point, we haven’t created the variable yet.

    Examining variable in this way is quite powerful. You can even run
    Python code and keep on executing, which can help to check that your
    fix is actually working when you have identified an error. If you
    have variable names that will conflict with ``pdb`` commands (like a
    ``list`` variable), you can prefix your variable with ``!``, to tell
    ``pdb`` that what follows is Python code.

Executing the current line
~~~~~~~~~~~~~~~~~~~~~~~~~~

It’s time we asked ``pdb`` to execute the current line, don’t you think?

To do so, use the ``next`` command. You can shorten it by just typing
``n``:

::

    (Pdb) n
    AttributeError: "'CmdTest' object has no attribute 'search'"
    > .../mygame/commands/command.py(79)func()
    -> obj = self.search(self.args)
    (Pdb)

Hu ho, an error already? ``pdb`` is complaining that you try to call the
``search`` method on a command… whether there’s no ``search`` method on
commands. The character executing the command is in ``self.caller``, so
we might change our line:

.. code:: python

    obj = self.caller.search(self.args)

Letting the program run
~~~~~~~~~~~~~~~~~~~~~~~

``pdb`` is waiting to execute the same instruction… it provoked an error
but it’s ready to try again, just in case. We have fixed it in theory,
but we need to reload, so we need to enter a command. To tell ``pdb`` to
terminate and keep on running the program, use the ``continue`` (or
``c``) command:

::

    (Pdb) c
    ...

You see an error being caught, that’s the error we have fixed… or hope
to have. Let’s reload the game and try again.

After ``@reload``, and entering the ``test`` command without parameters,
you will be again frozen in place, and the debugger will again open in
the console.

::

    > .../mygame/commands/command.py(79)func()
    -> obj = self.caller.search(self.args)
    (Pdb)

All right, ``pdb`` is about to run the right line (at least we hope it
will work). So let’s go ahead:

::

    (Pdb) n
    > .../mygame/commands/command.py(80)func()
    -> self.msg("You've found {}.".format(obj.get_display_name()))
    (Pdb)

This time the line ran without error. Let’s see what is in the ``obj``
variable:

::

    (Pdb) obj
    (Pdb) print obj
    None
    (Pdb)

Hu?! Well yeah, we have entered the ``test`` command without parameter,
so no object could be found in the search ( ``self.args`` is an empty
string).

Let’s allow the command to continue and try to use an object name as
parameter (although, we should fix that bug too, it would be better):

::

    (Pdb) c
    ...

Notice that you’ll have an error in the game this time. Let’s try with a
valid parameter. I have another character, ``barkeep``, in this room:

``test barkeep``

And again, the command freezes, and we have the debugger opened in the
console.

Let’s execute this line right away:

::

    > .../mygame/commands/command.py(79)func()
    -> obj = self.caller.search(self.args)
    (Pdb) n
    > .../mygame/commands/command.py(80)func()
    -> self.msg("You've found {}.".format(obj.get_display_name()))
    (Pdb) obj
    <Character: barkeep>
    (Pdb)

At least this time we have found the object. Let’s process…

::

    (Pdb) n
    TypeError: 'get_display_name() takes exactly 2 arguments (1 given)'
    > .../mygame/commands/command.py(80)func()
    -> self.msg("You've found {}.".format(obj.get_display_name()))
    (Pdb)

I’ll let you fix this error, reload and run the debugger again. Nothing
better than some experimenting!

Your debugging will often follow the same strategy:

#. Receive an error you don’t understand.
#. Put a breaking point **BEFORE** the error occurs.
#. Run the code again and see the debugger open.
#. Run the program line by line,examining variables, checking the logic
   of instructions.
#. Continue and try again, each step a bit further toward the truth and
   the working feature.

Stepping through a function
~~~~~~~~~~~~~~~~~~~~~~~~~~~

``n`` is useful, but it will avoid stepping inside of functions if it
can. But most of the time, when we have an error we don’t understand,
it’s because we use functions or methods in a way that wasn’t intended
by the developer of the API. Perhaps using wrong arguments, or calling
the function in a situation that would cause a bug. When we have a line
in the debugger that calls a function or method, we can “step” to
examine it further. For instance, in the previous example, when ``pdb``
was about to execute ``obj = self.caller.search(self.args)``, we may
want to see what happens inside of the ``search`` method.

To do so, use the ``step`` (or ``s``) command. This command will show
you the definition of the function/method and you can then use ``n`` as
before to see it line-by-line. In our little example, stepping through a
function or method isn’t that useful, but when you have an impressive
set of commands, functions and so on, it might really be handy to
examine some feature and make sure they operate as planned.

Cheat-sheet of pdb commands
---------------------------

If you already know ``pdb`` and just need the relevant information, here
it is:

#. Remember to use Evennia in interactive mode (with the ``-i`` option).
#. To set a breaking point at this line and run the debugger, use the
   following line:
   ``import sys, pdb;dbg = pdb.Pdb(stdout=sys.__stdout__);dbg.set_trace()``

Here are the main ``pdb`` commands you will need:

+--------------+-------------+
| Pdb command  | To do what  |
+==============+=============+
| list (or l)  | List the    |
|              | lines       |
|              | around the  |
|              | point of    |
|              | execution.  |
+--------------+-------------+
| print (or p) | Display one |
|              | or several  |
|              | variables.  |
+--------------+-------------+
| ``!``        | Run Python  |
|              | code (using |
|              | a ``!`` is  |
|              | often       |
|              | optional).  |
+--------------+-------------+
| continue (or | Continue    |
| c)           | execution   |
|              | and         |
|              | terminate   |
|              | the         |
|              | debugger    |
|              | for this    |
|              | time.       |
+--------------+-------------+
| next (or n)  | Execute the |
|              | current     |
|              | line and    |
|              | goes to the |
|              | next one.   |
+--------------+-------------+
| step (or s)  | Step inside |
|              | of a        |
|              | function or |
|              | method to   |
|              | examine it. |
+--------------+-------------+
| ``<RETURN>`` | Repeat the  |
|              | last        |
|              | command     |
|              | (don’t type |
|              | ``n``       |
|              | repeatedly, |
|              | just type   |
|              | it once and |
|              | then press  |
|              | ``<RETURN>` |
|              | `           |
|              | to repeat   |
|              | it).        |
+--------------+-------------+

.. _the Python debugger: https://docs.python.org/2/library/pdb.html
