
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

    # tick myobj every 15 seconds
    TICKER_HANDLER.add(myobj, 15)
```

The handler will by default try to call a hook `at_tick()`
on the subscribing object. The hook's name can be changed
if the `hook_key` keyword is given to the `add()` method (only
one such alternate name per interval though). The
handler will transparently set up and add new timers behind
the scenes to tick at given intervals, using a TickerPool.

To remove:

```python
    TICKER_HANDLER.remove(myobj, 15)
```

The interval must be given since a single object can be subscribed
to many different tickers at the same time.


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L75)]


 > Represents a repeatedly running task that calls
 > hooks repeatedly. Overload `_callback` to change the
 > way it operates.



### Ticker.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L116)]

```python
__init__(self, interval)
```


 > Set up the ticker

#### Args:
 - **interval** (int):  The stepping interval.





### Ticker.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L149)]

```python
add(self, store_key, obj, *args, **kwargs)
```


 > Sign up a subscriber to this ticker.
#### Args:
 - **store_key** (str):  Unique storage hash for this ticker subscription.
 - **obj** (Object):  Object subscribing to this ticker.
 - **args** (any, optional):  Arguments to call the hook method with.

#### Kwargs:
 - **_start_delay** (int):  If set, this will be
  used to delay the start of the trigger instead of
  `interval`.
 - **_hooK_key** (str):  This carries the name of the hook method
  to call. It is passed on as-is from this method.

### Ticker.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L169)]

```python
remove(self, store_key)
```


 > Unsubscribe object from this ticker

#### Args:
 - **store_key** (str):  Unique store key.

### Ticker.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L180)]

```python
stop(self)
```


 > Kill the Task, regardless of subscriptions.

### Ticker.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L129)]

```python
validate(self, start_delay=None)
```


 > Start/stop the task depending on how many subscribers we have
 > using it.

#### Args:
 - **start_delay** (int):  Time to way before starting.



-------------------

## TickerHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L265)]


 > The Tickerhandler maintains a pool of tasks for subscribing
 > objects to various tick rates.  The pool maintains creation
 > instructions and and re-applies them at a server restart.



### TickerHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L274)]

```python
__init__(self, save_name="ticker_storage")
```


 > Initialize handler

 > save_name (str, optional): The name of the ServerConfig
  instance to store the handler state persistently.





### TickerHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L354)]

```python
add(self, obj, interval, idstring="", hook_key="at_tick", *args, **kwargs)
```


 > Add object to tickerhandler

#### Args:
 - **obj** (Object):  The object to subscribe to the ticker.
 - **interval** (int):  Interval in seconds between calling
  `hook_key` below.
 - **idstring** (str, optional):  Identifier for separating
  this ticker-subscription from others with the same
  interval. Allows for managing multiple calls with
  the same time interval
 - **hook_key** (str, optional):  The name of the hook method
  on `obj` to call every `interval` seconds. Defaults to
  `at_tick(*args, **kwargs`. All hook methods must
  always accept *args, **kwargs.
args, kwargs (optional): These will be passed into the
  method given by `hook_key` every time it is called.

#### Notes:
The combination of `obj`, `interval` and `idstring`
together uniquely defines the ticker subscription. They
must all be supplied in order to unsubscribe from it
later.

### TickerHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L442)]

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

### TickerHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L421)]

```python
clear(self, interval=None)
```


 > Stop/remove all tickers from handler.

#### Args:
 - **interval** (int):  Only stop tickers with this interval.

#### Notes:
This is the only supported way to kill tickers related to
non-db objects.

### TickerHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L387)]

```python
remove(self, obj, interval=None, idstring="")
```


 > Remove object from ticker or only remove it from tickers with
 > a given interval.

#### Args:
 - **obj** (Object):  The object subscribing to the ticker.
 - **interval** (int, optional):  Interval of ticker to remove. If
  `None`, all tickers on this object matching `idstring`
  will be removed, regardless of their `interval` setting.
 - **idstring** (str, optional):  Identifier id of ticker to remove.

### TickerHandler.restore
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L337)]

```python
restore(self)
```


 > Restore ticker_storage from database and re-initialize the
 > handler from storage. This is triggered by the server at
 > restart.

### TickerHandler.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L314)]

```python
save(self)
```


 > Save ticker_storage as a serialized string into a temporary
 > ServerConf field. Whereas saving is done on the fly, if called
 > by server when it shuts down, the current timer of each ticker
 > will be saved so it can start over from that point.



-------------------

## TickerPool
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L189)]


 > This maintains a pool of
 > `evennia.scripts.scripts.ExtendedLoopingCall` tasks for calling
 > subscribed objects at given times.



### TickerPool.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L198)]

```python
__init__(self)
```


 > Initialize the pool.





### TickerPool.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L205)]

```python
add(self, store_key, obj, interval, *args, **kwargs)
```


 > Add new ticker subscriber.

#### Args:
 - **store_key** (str):  Unique storage hash.
 - **obj** (Object):  Object subscribing.
 - **interval** (int):  How often to call the ticker.
 - **args** (any, optional):  Arguments to send to the hook method.

#### Kwargs:
 - **_start_delay** (int):  If set, this will be
  used to delay the start of the trigger instead of
  `interval`. It is passed on as-is from this method.
 - **_hooK_key** (str):  This carries the name of the hook method
  to call. It is passed on as-is from this method.

### TickerPool.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L232)]

```python
remove(self, store_key, interval)
```


 > Remove subscription from pool.

#### Args:
 - **store_key** (str):  Unique storage hash.
 - **interval** (int):  Ticker interval.

#### Notes:
A given subscription is uniquely identified both
via its `store_key` and its `interval`.

### TickerPool.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L248)]

```python
stop(self, interval=None)
```


 > Stop all scripts in pool. This is done at server reload since
 > restoring the pool will automatically re-populate the pool.

#### Args:
 - **interval** (int, optional):  Only stop tickers with this
  interval.





