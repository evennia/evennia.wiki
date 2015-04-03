Profiling
=========

*This is considered an advanced topic mainly of interest to server
developers.*

Evennia offers several ways to test the performance of the server.

Simple timer tests
------------------

| Python’s ``timeit`` module is very good for testing small things. For
| example, in order to test if it is faster to use a ``for`` loop or a
| list comprehension you could use the following code:

.. code:: python

        import timeit
        # Time to do 1000000 for loops
        timeit.timeit("for i in range(100):\n    a.append(i)", setup="a = []")
       <<< 10.70982813835144
        # Time to do 1000000 list comprehensions
        timeit.timeit("a = [i for i in range(100)]")
       <<<  5.358283996582031

| The ``setup`` keyword is used to set up things that should not be
| included in the time measurement, like ``a = []`` in the first call.

| By default the ``timeit`` function will run each test 1000000 times
and
| give you the total time to do this. A hint is to not use the default
| for testint something that includes database writes, for that you may
| want to set a lower number using the ``number`` keyword.

Using cProfile
--------------

| Python comes with its own profiler, named cProfile (this is for
| cPython, no tests have been done with ``pypy`` at this point). Due to
| the way Evennia’s processes are handled, there is no point in using
| the normal way to start the profiler
(``python -m cProfile evennia.py``). Instead you start the profiler
through the launcher:

evennia –profiler start

| This will start Evennia with the Server component running (in daemon
| mode) under cProfile. You could instead try ``--profile`` with the
| ``portal`` argument to profile the Portal (you would then need to
start
| the Server separately).

| Please note that while the profiler is running, your process will use
| a lot more memory than usual - and memory usage will usually climb
| over time. So don’t leave it running but monitor it carefully.

| Once you have run the server for a while, you need to stop it so the
| profiler can give its report. Do *not* kill the program from your task
| manager or by sending it a kill signal - this will most likely also
| mess with the profiler. Instead either use ``evennia.py stop`` or
(which
| may be even better), use ``@shutdown`` from inside the game.

| Once the server have shut down you will find a new file
| ``mygame/server/logs/server.prof`` that the profiler created.

Analyzing the profile
---------------------

| The ``server.prof`` file is a binary file. There are many ways to
| analyze and display its contents, all of which has only been tested in
| Linux (If you are a Windows/Mac user, let us know what works).

| We recommend the
| `Runsnake`_
| visualizer to see the processor usage of different processes in a
| graphical form. For more detailed listing of usage time, you can use
| `KCachegrind`_. To
| make KCachegrind work with Python profiles you also need the wrapper
| script `pyprof2calltree`_. You
| can get pyprof2calltree via ``pip`` whereas KCacheGrind is something
you
| need to get via your package manager or their homepage.

| How to analyze and interpret profiling data is not a trivial issue and
| depends on what you profiling for. Ask on the mailing list if you need
| help and be ready to be able to supply your ``server.prof`` file for
| comparison, along with the exact conditions under which it was
| obtained.

The dummyrunner
---------------

| It is difficult to test “actual” game performance without having
| players in your game. Evennia comes with a way to have simulated
| players (“bots” or “dummies”) log into your game. This called the
| *Dummyrunner* system and sits in ``evennia/server/profiling/``.

    | Warning: You should not run the dummyrunner on a production
    | database. It will spawn many objects and also needs to run with
    | general permissions.

| To launch the dummyrunner, first start your server normally (with
| or without profiling, as above). It’s usually best to run the
following
| command in a new terminal (make sure to start the virtualenv in it
first):

::

    evennia --dummyrunner 10

| This will start 10 dummy players trying to connect to your game on
| default ports.

    | You will most likely get a warning from dummyrunner that your
    settings
    | file is not properly set up. It will tell you to copy an import
    string
    | to the end of your settings file. Do so, restart Evennia and try
    the
    | dummyrunner command again. Make sure to remove this line when
    running
    | a public server.

| The dummyrunner is a separate program that spawns a number of fake
| players and has them log into the game on whichever port you define.
| Once logged in, they will start to randomly perform various actions.
| Just what “profile” of player you want to emulate is defined by
| your ``dummyrunner_settings`` file.

| The default dummyrunner settings file is
``server/server/profiling/dummyrunner_settings.py`` but
| you shouldn’t modify those directly. Rather create / copy this file
| to your own game folder, in ``mygame/server/conf/`` and modify it
there. Lastly
| you add the folowing line to your settings file:

.. code:: python

    DUMMYRUNNER_SETTINGS_MODULE = "server/conf/dummyrunner_settings.py"

| Hint: Don’t start with too many dummies. The dummyrunner is very
intensive
| for the server, running much more intensely than an equal number of
| human players. A good start number is 10-100.

Once you have the dummyrunner running, stop it with ``Ctrl-C``.

| Generally, the dummyrunner system makes for a decent test of general
| performance; but it is of course hard to actually mimic actual user
| behavior. For this actual real-game testing is required.

.. _Runsnake: http://www.vrplumber.com/programming/runsnakerun/
.. _KCachegrind: http://kcachegrind.sourceforge.net/html/Home.html
.. _pyprof2calltree: https://pypi.python.org/pypi/pyprof2calltree/
