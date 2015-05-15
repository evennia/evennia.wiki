TickerHandler
=============

| One way to implement a dynamic MUD is by using “tickers”, also known
| as “heartbeats”. A ticker is a timer that fires (“ticks”) at a given
| interval. The tick triggers updates in various game systems.

About Tickers
-------------

| Tickers are very common or even unavoidable in other mud code bases.
| Certain code bases are even hard-coded to rely on the concept of the
| global ‘tick’. Evennia has no such notion - the decision to use
| tickers is very much up to the need of your game and which
| requirements you have. The “ticker recipe” is just one way of cranking
| the wheels.

| The most fine-grained way to manage the flow of time is of course to
| use `Scripts`_. Many types of operations (weather being the
| classic example) are however done on multiple objects in the same way
| at regular intervals, and for this, storing separate Scripts on each
| object is inefficient. The way to do this is to use a ticker with a
| “subscription model” - let objects sign up to be triggered at the same
| interval, unsubscribing when the updating is no longer desired.

| Evennia offers an optimized implementation of the subscription model -
| the *TickerHandler*. This is a global handler reachable from
``evennia.TICKER_HANDLER``.
| Typeclassed objects add themselves (“subscribe”) to this handler. It
| will then call a hook method on them (called ``at_tick`` by default)
at
| regular intervals, using the arguments you specify. This continues
| until the object un-subscribes from the ticker. The handler survives a
| reboot and is highly optimized in resource usage.

Here is an example of its use:

.. code:: python

        # we assume that obj already has a hook "at_tick" defined on itself
        from evennia import TICKER_HANDLER
     
        TICKER_HANDLER.add(obj, 20)

That’s it - from now on, ``obj.at_tick()`` will be called every 20
seconds.

.. code:: python

        TICKER_HANDLER.remove(obj, 20)

| Note that you have to also supply ``interval`` to identify which
| subscription to remove. This is because the TickerHandler maintains a
| pool of tickers and a given object can subscribe to be ticked at any
| number of different intervals.

The full definition of the ``tickerhandler.add`` method is

.. code:: python

        TICKER_HANDLER.add(obj, interval, idstring="", hook_key="at_tick", *args, **kwargs)

| You can customize your tickers further, for example to call an object
| method with another name:

.. code:: python

        TICKER_HANDLER.add(obj, 10, hook_key="at_ten_seconds")

| And finally, you can identify different tickers for the same interval,
| using the ``idstring`` keyword:

.. code:: python

        tickerhandler.add(obj, 10, idstring="ticker1")
        tickerhandler.add(obj, 10, idstring="ticker2")

| Tickers are identified and stored as a combination of the ``obj``,
their
| interval and their ``idstring`` (the latter being an empty string
| when not given explicitly). Note that the ``hook_key`` is not part of
this
| identification, so if you add two tickers with the same interval and
| want them to call different hooks, you must use ``idstring`` to
| separate them, otherwise the second ticker you add will overwrite the
first one.
| So to delete remove an object from a specific ticker later you must
specify it completely:

.. code:: python

        tickerhandler.remove(obj, 10, idstring="ticker1")
        tickerhandler.remove(obj, 10, idstring="ticker2")

| The hook method, which you have to manually pre-define on your
| `Typeclass`_, is by default expected to have the name ``at_tick`` and
| the form

.. code:: python

        at_tick(*args, **kwargs)`

where arguments are optional and can be skipped. The arguments and
keywords are any extra arguments or keywards given to the
``tickerhandler.add()`` call.

    | Note that these arguments are stored in
    | *text* form in order for the system to survive a reboot, so you
    may
    | *not* use database objects as arguments or keywords; this will
    lead to
    | unexpected results!

| When testing, you can stop all tickers in the entire game with
| ``tickerhandler.clear()``. You can also view the currently subscribed
| objects with ``tickerhandler.all()``.

| See the `Weather Tutorial`_ for an example of using
| the TickerHandler.

When *not* to use TickerHandler
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Using the TickerHandler may sound very useful but it is important to
| consider when not to use it. Even if you are used to habitually
| relying on tickers for everything in other code bases, stop and think
| about what you really need it for. This is the main point:

    You should *never* use a ticker to catch *changes*.

| Think about it - you might have to run the ticker every second to
| react to the change fast enough. Most likely nothing will have changed
| at a given moment. So you are doing pointless calls (since skipping
the
| call gives the same result as doing it). Making sure nothing’s changed
| might even be computationally expensive depending on the complexity of
| your system. Not to mention that you might need to run the check *on
every object in the database*. Every second. Just to maintain status
| quo …

| Rather than checking over and over on the off-chance that something
| changed, consider a more proactive approach. Could you implement
| your rarely changing system to *itself* report when its status
changes?
| It’s almost always much cheaper/efficient if you can do
| things “on demand”. Evennia itself uses hook methods for this very
| reason.

| So, if you consider a ticker that will fire very often but which you
| expect to have no effect 99% of the time, consider handling things
| things some other way. A self-reporting on-demand solution is usually
| cheaper also for fast-updating properties. Also remember that some
| things may not need to be updated until someone actually is examining
| or using them - any interim changes happening up to that moment are
| pointless waste of computing time.

| The main reason for needing a ticker is when you want things to happen
| to multiple objects at the same time without input from something
| else.

Extending TickerHandler
~~~~~~~~~~~~~~~~~~~~~~~

*This is considered an advanced topic.*

| The TickerHandler is meant for efficiently updating large swathes of
| objects at the same time. Everything you do with the TickerHandler you
| could also implement using `Scripts`_, which are considerably
| more flexible.

| You might however decide to make a child of TickerHandler for some
| reason, so here is how that is done.

| The main ``TickerHandler`` class sits in
``src/scripts/tickerhandler.py``.
| It doesn’t actually use Scripts, but Twisted primitives directly. It
| consists of three parts. The upper level is the ``TickerHandler``
class
| itself, which offers the API towards the user. This makes use of a
| ``TickerPool``. The pool dynamically grows and shrinks with
``Tickers``
| running at the requested intervals. When a user adds a new
| subscription and update interval, the Pool makes sure that the
| subscribing object is either added to the subscription of an existing
| ticker or a new one is created for the requested time interval. When a
| ticker has no more subscriptions is it quietly killed.

| If one wanted to implement some other functionality of TickerHandler
| (such as not calling hook methods on objects in the database but on
| some other entity), some or all of the three components can be
| overloaded to use custom versions of the underlying parts.

| By default your custom Tickerhandler will not survive a server reboot.
| For it to do so, you must also do the following:

-  Specify a unique save-name for the handler’s data. This is the lone
    argument to instantiating the handler:
   ``myhandler =     MyTickerHandler("mytickerhandler_storage")`` When
   this is set, the
    handler will save its data as it is updated (there is no need to
    call ``myhandler.save()`` explicitly).
-  Make sure that ``myhandler.restore()`` is called when the server
    starts. For this you need to set up the
    `at\_server\_startstop.py`_
    plugin module to make the call.

.. _Scripts: Scripts.html
.. _Typeclass: Typeclasses.html
.. _Weather Tutorial: Weather-Tutorial.html
.. _at\_server\_startstop.py: https://github.com/evennia/evennia/wiki/Server%20Conf
