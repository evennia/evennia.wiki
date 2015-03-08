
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

    from evennia.scripts.tickerhandler import TICKER_HANDLER

    # tick myobj every 15 seconds
    TICKER_HANDLER.add(myobj, 15)

The handler will by default try to call a hook "at_tick()"
on the subscribing object. The hook's name can be changed
if the "hook_key" keyword is given to the add() method (only
one such alternate name per interval though). The
handler will transparently set up and add new timers behind
the scenes to tick at given intervals, using a TickerPool.

To remove:

    TICKER_HANDLER.remove(myobj, 15)

The interval must be given since a single object can be subcribed
to many different tickers at the same time.


The TickerHandler's functionality can be overloaded by modifying the
Ticker class and then changing TickerPool and TickerHandler to use the
custom classes

class MyTicker(Ticker):
    # [doing custom stuff]

class MyTickerPool(TickerPool):
    ticker_class = MyTicker
class MyTickerHandler(TickerHandler):
    ticker_pool_class = MyTickerPool

If one wants to duplicate TICKER_HANDLER's auto-saving feature in
a  custom handler one can make a custom AT_STARTSTOP_MODULE entry to
call the handler's save() and restore() methods when the server reboots.

-------------------

**Module global variables**

- **TICKER_HANDLER**

-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - _**[Ticker](evennia.scripts.tickerhandler#ticker)**_
  - _**[TickerHandler](evennia.scripts.tickerhandler#tickerhandler)**_
  - _**[TickerPool](evennia.scripts.tickerhandler#tickerpool)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)
- Exception
  - ObjectDoesNotExist
- LoopingCall
  - [ExtendedLoopingCall](evennia.scripts.scripts#extendedloopingcall)

_(classes found in this module are **bold**)_

-------------------



-------------------

## Ticker
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L68)]


 > Represents a repeatedly running task that calls
 > hooks repeatedly. Overload _callback to change the
 > way it operates.

('Ticker', '### Ticker.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L102)]\n\n```python\n`__init__`(self, interval=None)\n```\n\n\n > Set up the ticker\n\n')





### Ticker.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L127)]

```python
add(self, store_key, obj=None, *args, **kwargs)
```


 > Sign up a subscriber to this ticker. If kwargs contains
 > a keyword _start_delay, this will be used to delay the start
 > of the trigger instead of interval.

### Ticker.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L137)]

```python
remove(self, store_key=None)
```


 > Unsubscribe object from this ticker

### Ticker.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L144)]

```python
stop(self)
```


 > Kill the Task, regardless of subscriptions

### Ticker.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L111)]

```python
validate(self, start_delay=None)
```


 > Start/stop the task depending on how many
 > subscribers we have using it.



-------------------

## TickerHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L196)]


 > The Tickerhandler maintains a pool of tasks for subscribing
 > objects to various tick rates.  The pool maintains creation
 > instructions and and re-applies them at a server restart.

('TickerHandler', '### TickerHandler.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L204)]\n\n```python\n`__init__`(self, save_name="ticker_storage")\n```\n\n\n > Initialize handler\n\n')





### TickerHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L271)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L352)]

```python
all(self, interval=None)
```


 > Get the subsciptions for a given interval. If interval
 > is not given, return a dictionary with lists for every
 > interval in the tickerhandler.

### TickerHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L338)]

```python
clear(self, interval=None)
```


 > Stop/remove all tickers from handler, or the ones
 > with a given interval. This is the only supported
 > way to kill tickers for non-db objects. If interval
 > is given, only stop tickers with this interval.

### TickerHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L304)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L256)]

```python
restore(self)
```


 > Restore ticker_storage from database and re-initialize the handler from storage. This is triggered by the server at restart.

### TickerHandler.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L234)]

```python
save(self)
```


 > Save ticker_storage as a serialized string into a temporary
 > ServerConf field. Whereas saving is done on the fly, if called by
 > server when it shuts down, the current timer of each ticker will be
 > saved so it can start over from that point.



-------------------

## TickerPool
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L152)]


 > This maintains a pool of Twisted LoopingCall tasks
 > for calling subscribed objects at given times.

('TickerPool', '### TickerPool.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L159)]\n\n```python\n`__init__`(self)\n```\n\n\n > Initialize the pool\n\n')





### TickerPool.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L163)]

```python
add(self, store_key, obj, interval=None, *args, **kwargs)
```


 > Add new ticker subscriber

### TickerPool.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L176)]

```python
remove(self, store_key, interval=None)
```


 > Remove subscription from pool

### TickerPool.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/tickerhandler.py#L183)]

```python
stop(self, interval=None)
```


 > Stop all scripts in pool. This is done at server reload since
 > restoring the pool will automatically re-populate the pool.
 > If interval is given, only stop tickers with that interval.





