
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

- object (_builtin_)
  - newobject
    - _**[Ticker](evennia.scripts.tickerhandler#ticker)**_
    - _**[TickerHandler](evennia.scripts.tickerhandler#tickerhandler)**_
    - _**[TickerPool](evennia.scripts.tickerhandler#tickerpool)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)
- Exception
  - ObjectDoesNotExist
- LoopingCall
  - [ExtendedLoopingCall](evennia.scripts.scripts#extendedloopingcall)

-------------------

*No functions found.*

-------------------

## Ticker
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L88)]


 > Represents a repeatedly running task that calls
 > hooks repeatedly. Overload `_callback` to change the
 > way it operates.



### Ticker.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L149)]

```python
__init__(self, interval)
```


 > Set up the ticker

#### Args:
 - **interval** (int):  The stepping interval.





### Ticker.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L181)]

```python
add(self, store_key, *args, **kwargs)
```


 > Sign up a subscriber to this ticker.
#### Args:
 - **store_key** (str):  Unique storage hash for this ticker subscription.
 - **args** (any, optional):  Arguments to call the hook method with.

#### Kwargs:
 - **_start_delay** (int):  If set, this will be
  used to delay the start of the trigger instead of
  `interval`.

### Ticker.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L203)]

```python
remove(self, store_key)
```


 > Unsubscribe object from this ticker

#### Args:
 - **store_key** (str):  Unique store key.

### Ticker.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L219)]

```python
stop(self)
```


 > Kill the Task, regardless of subscriptions.

### Ticker.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L165)]

```python
validate(self, start_delay=None)
```


 > Start/stop the task depending on how many subscribers we have
 > using it.

#### Args:
 - **start_delay** (int):  Time to way before starting.



-------------------

## TickerHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L293)]


 > The Tickerhandler maintains a pool of tasks for subscribing
 > objects to various tick rates.  The pool maintains creation
 > instructions and and re-applies them at a server restart.



### TickerHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L302)]

```python
__init__(self, save_name="ticker_storage")
```


 > Initialize handler

 > save_name (str, optional): The name of the ServerConfig
  instance to store the handler state persistently.





### TickerHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L461)]

```python
add(self, interval=60, callback=None, idstring="", persistent=True, *args, \
    **kwargs)
```


 > Add subscription to tickerhandler

#### Args:
 - **interval** (int, optional):  Interval in seconds between calling
  `callable(*args, **kwargs)`
 - **callable** (callable function or method, optional):  This
  should either be a stand-alone function or a method on a
  typeclassed entity (that is, one that can be saved to the
  database).
 - **idstring** (str, optional):  Identifier for separating
  this ticker-subscription from others with the same
  interval. Allows for managing multiple calls with
  the same time interval and callback.
 - **persistent** (bool, optional):  A ticker will always survive
  a server reload. If this is unset, the ticker will be
  deleted by a server shutdown.
args, kwargs (optional): These will be passed into the
  callback every time it is called. This must be data possible
  to pickle!

#### Notes:
The callback will be identified by type and stored either as
as combination of serialized database object + methodname or
as a python-path to the module + funcname. These strings will
be combined iwth `interval` and `idstring` to define a
unique storage key for saving. These must thus all be supplied
when wanting to modify/remove the ticker later.

### TickerHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L548)]

```python
all(self, interval=None)
```


 > Get all subscriptions.

#### Args:
 - **interval** (int):  Limit match to tickers with this interval.

#### Returns:
 - **tickers** (list):  If `interval` was given, this is a list of
  tickers using that interval.
 - **tickerpool_layout** (dict):  If `interval` was *not* given,
  this is a dict {interval1: [ticker1, ticker2, ...],  ...}

### TickerHandler.all_display
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L573)]

```python
all_display(self)
```


 > Get all tickers on an easily displayable form.

#### Returns:
 - **tickers** (dict):  A list of all storekeys

### TickerHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L527)]

```python
clear(self, interval=None)
```


 > Stop/remove tickers from handler.

#### Args:
 - **interval** (int):  Only stop tickers with this interval.

#### Notes:
This is the only supported way to kill tickers related to
non-db objects.

### TickerHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L504)]

```python
remove(self, interval=60, callback=None, idstring="", persistent=True)
```


 > Remove object from ticker or only remove it from tickers with
 > a given interval.

#### Args:
 - **interval** (int, optional):  Interval of ticker to remove.
 - **callback** (callable function or method):  Either a function or
  the method of a typeclassed object.
 - **idstring** (str, optional):  Identifier id of ticker to remove.

### TickerHandler.restore
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L407)]

```python
restore(self, server_reload=True)
```


 > Restore ticker_storage from database and re-initialize the
 > handler from storage. This is triggered by the server at
 > restart.

#### Args:
 - **server_reload** (bool, optional):  If this is False, it means
  the server went through a cold reboot and all
  non-persistent tickers must be killed.

### TickerHandler.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L378)]

```python
save(self)
```


 > Save ticker_storage as a serialized string into a temporary
 > ServerConf field. Whereas saving is done on the fly, if called
 > by server when it shuts down, the current timer of each ticker
 > will be saved so it can start over from that point.



-------------------

## TickerPool
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L228)]


 > This maintains a pool of
 > `evennia.scripts.scripts.ExtendedLoopingCall` tasks for calling
 > subscribed objects at given times.



### TickerPool.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L237)]

```python
__init__(self)
```


 > Initialize the pool.





### TickerPool.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L244)]

```python
add(self, store_key, *args, **kwargs)
```


 > Add new ticker subscriber.

#### Args:
 - **store_key** (str):  Unique storage hash.
 - **args** (any, optional):  Arguments to send to the hook method.

### TickerPool.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L262)]

```python
remove(self, store_key)
```


 > Remove subscription from pool.

#### Args:
 - **store_key** (str):  Unique storage hash to remove

### TickerPool.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L276)]

```python
stop(self, interval=None)
```


 > Stop all scripts in pool. This is done at server reload since
 > restoring the pool will automatically re-populate the pool.

#### Args:
 - **interval** (int, optional):  Only stop tickers with this
  interval.





