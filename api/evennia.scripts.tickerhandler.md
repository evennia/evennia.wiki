
**Source:** [evennia/scripts/tickerhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L0) | **[^up](evennia.scripts)**

-------------------

TickerHandler

This implements an efficient Ticker which uses a subscription
model to 'tick' subscribed objects at regular intervals.

The ticker mechanism is used by importing and accessing
the instantiated TICKER_HANDLER instance in this module. This
instance is run by the server; it will save its status across
server reloads and be started automaticall on boot.

Example:

```python
    from evennia.scripts.tickerhandler import TICKER_HANDLER

    # call tick myobj.at_tick(*args, **kwargs) every 15 seconds
    TICKER_HANDLER.add(15, myobj.at_tick, *args, **kwargs)
```

You supply the interval to tick and a callable to call regularly with
any extra args/kwargs. The callable should either be a stand-alone
function in a module *or* the method on a *typeclassed* entity (that
is, on an object that can be safely and stably returned from the
database).  Functions that are dynamically created or sits on
in-memory objects cannot be used by the tickerhandler (there is no way
to reference them safely across reboots and saves).

The handler will transparently set
up and add new timers behind the scenes to tick at given intervals,
using a TickerPool - all callables with the same interval will share
the interval ticker.

To remove:

```python
    TICKER_HANDLER.remove(15, myobj.at_tick)
```

Both interval and callable must be given since a single object can be subscribed
to many different tickers at the same time. You can also supply `idstring`
as an identifying string if you ever want to tick the callable at the same interval
but with different arguments (args/kwargs are not used for identifying the ticker). There
is also `persistent=False` if you don't want to make a ticker that don't survive a reload.
If either or both `idstring` or `persistent` has been changed from their defaults, they
must be supplied to the `TICKER_HANDLER.remove` call to properly identify the ticker
to remove.

The TickerHandler's functionality can be overloaded by modifying the
Ticker class and then changing TickerPool and TickerHandler to use the
custom classes

```python
class MyTicker(Ticker):
    # [doing custom stuff]

class MyTickerPool(TickerPool):
    ticker_class = MyTicker
class MyTickerHandler(TickerHandler):
    ticker_pool_class = MyTickerPool
```

If one wants to duplicate TICKER_HANDLER's auto-saving feature in
a  custom handler one can make a custom `AT_STARTSTOP_MODULE` entry to
call the handler's `save()` and `restore()` methods when the server reboots.

-------------------

**Module global variables**

- **TICKER_HANDLER**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - ObjectDoesNotExist
- object
  - _**[Ticker](evennia.scripts.tickerhandler#ticker)**_
  - _**[TickerHandler](evennia.scripts.tickerhandler#tickerhandler)**_
  - _**[TickerPool](evennia.scripts.tickerhandler#tickerpool)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)
- LoopingCall
  - [ExtendedLoopingCall](evennia.scripts.scripts#extendedloopingcall)

-------------------

*No functions found.*

-------------------

## Ticker
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L89)]


 *Represents a repeatedly running task that calls*
 *hooks repeatedly. Overload `_callback` to change the*
 *way it operates.*



### Ticker.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L149)]

```python
__init__(self, interval)
```


 *Set up the ticker*

#### Args:
 - **interval** (int):  The stepping interval.







-------------------

## TickerHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L293)]


 *The Tickerhandler maintains a pool of tasks for subscribing*
 *objects to various tick rates.  The pool maintains creation*
 *instructions and and re-applies them at a server restart.*



### TickerHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L302)]

```python
__init__(self, save_name="ticker_storage")
```


 *Initialize handler*

 *save_name (str, optional): The name of the ServerConfig*
  instance to store the handler state persistently.







-------------------

## TickerPool
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L228)]


 *This maintains a pool of*
 *`evennia.scripts.scripts.ExtendedLoopingCall` tasks for calling*
 *subscribed objects at given times.*



### TickerPool.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L237)]

```python
__init__(self)
```


 *Initialize the pool.*









