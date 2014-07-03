Profiling
=========

*This is considered an advanced topic mainly of interest to server
developers.*

Evennia offers several ways to test the performance of the server.

Simple timer tests
------------------

Python’s ``timeit`` module is very good for testing small things. For
example, in order to test if it is faster to use a ``for`` loop or a
list comprehension you could use the following code:

.. code:: python

        import timeit
        # Time to do 1000000 for loops
        timeit.timeit("for i in range(100):\n    a.append(i)", setup="a = []")
       <<< 10.70982813835144
        # Time to do 1000000 list comprehensions
        timeit.timeit("a = [i for i in range(100)]")
       <<<  5.358283996582031

The ``setup`` keyword is used to set up things that should not be
included in the time measurement, like ``a = []`` in the first call.

By default the ``timeit`` function will run each test 1000000 times and
give you the total time to do this. A hint is to not use the default for
testint something that includes database writes, for that you may want
to set a lower number using the ``number`` keyword.

Using cProfile
--------------

Python comes with its own profiler, named cProfile (this is for cPython,
no tests have been done with ``pypy`` at this point). Due to the way
Evennia’s processes are handled, there is no point in using the normal
way to start the profiler (``python -m cProfile evennia.py``). Instead
you have to use the ``game/runner.py`` that is actually called by
``evennia.py`` when the server starts (and which monitors server
restarts and shutdowns). The runner has options for starting the
profiler correctly.

::

    python runner.py --profile-server start

This will start Evennia with the Server component running under
cProfile. You could instead try ``--profile-portal`` to profile the
Portal, but this is rarely something you need.

Please note that while the profiler is running, your process will use a
lot more memory than usual - and memory usage will usually climb over
time. So don’t leave it running but monitor it carefully.

Once you have run the server for a while, you need to stop it so the
profiler can give its report. Do *not* kill the program from your task
manager or by sending it a kill signal - this will most likely also mess
with the profiler. Instead either use ``evennia.py stop`` or (which may
be even better), use ``@shutdown`` from inside the game.

Once the server have shut down you will find a new file
``game/server.prof`` that the profiler created.

Analyzing the profile
---------------------

The ``server.prof`` file is a binary file. There are many ways to
analyze and display its contents, all of which has only been tested in
Linux (If you are a Windows/Mac user, let us know what works).

We recommend the `Runsnake`_ visualizer to see the processor usage of
different processes in a graphical form. For more detailed listing of
usage time, you can use `KCachegrind`_. To make KCachegrind work with
Python profiles you also need the wrapper script `pyprof2calltree`_. You
can get pyprof2calltree via ``pip`` whereas KCacheGrind is something you
need to get via your package manager or their homepage.

How to analyze and interpret profiling data is not a trivial issue and
depends on what you profiling for. Ask on the mailing list if you need
help and be ready to be able to supply your ``server.prof`` file for
comparison, along with the exact conditions under which it was obtained.

The dummyrunner
---------------

It is difficult to test “actual” game performance without having players
in your game. Evennia comes with a way to have simulated players (“bots”
or “dummies”) log into your game. This called the *Dummyrunner* system
and sits in ``src/utils/dummyrunner/``.

The dummyrunner is a separate program that spawns a number of fake
players and has them log into the game on whichever port you define.
Once logged in, they will start to randomly perform various actions.
Just what “profile” of player you want to emulate is defined in
``src/utils/dummyrunner/dummyrunner_actions.py``. There are a range of
them, comment out the one desired. See the header of
``dummyrunner_actions.py`` for information. You can make your own custom
``dummyrunner_actions" module by defining``\ settings.DUMMYRUNNER\_ACTIONS\_MODULE\`
to point to your own module.

Here is how to use the dummyrunner:

#. Make sure you are not running on a production system. There will be a
   lot of spammy new objects created in the database. Use an empty- or
   testing database.
#. Make sure all players have ``Builders`` permission by default by
   adding ``PERMISSION_PLAYER_DEFAULT = "Builders"`` to your
   ``game/settings.py`` file.
#. Start the evennia server (eventually with profiling active, see
   above).
#. Run ``python dummyrunner.py 20`` to start a game with 20 players.
#. Use ``Ctrl-C`` (on Linux) to kill the dummyrunner when finished using
   it.

Each dummy player will create a new account and log in. Each player will
then immediately build a new room to which it teleports. From there on
their actions become more random as defined by the dummyrunner\_actions
module. This connection sequence allows us to keep the default login
location (*Limbo* by default) uncluttered. But it also means that if you
try to connect more than a hundred dummy players you *will* probably
notice a slowdown as all players are created and log in *at exactly the
same time*. This is usually not really representative of real-world
usage.

As a benchmark, vanilla Evennia has been tested with up to 1000
“normal-usage” dummy players. After the inevitable initial slowdown
(while all those players connect), the game is usually fully playable.
Remember that most MUD games will realistically never see more than
20-50 online players at the same time, so take this into account for
your testing.

Generally, the dummyrunner system makes for a decent test of general
performance; but it is of course hard to actually mimic actual user
behavior. For this actual real-game testing is required.

.. _Runsnake: http://www.vrplumber.com/programming/runsnakerun/
.. _KCachegrind: http://kcachegrind.sourceforge.net/html/Home.html
.. _pyprof2calltree: https://pypi.python.org/pypi/pyprof2calltree/
