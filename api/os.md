
**Source:** [evennia/utils/logger.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L0) | **[^up](evennia.utils)**

-------------------

> Logging facilities
> 
> These are thin wrappers on top of Twisted's logging facilities; logs
> are all directed either to stdout (if Evennia is running in
> interactive mode) or to game/logs.
> 
> The log_file() function uses its own threading system to log to
> arbitrary files in game/logs.
> 
> Note: All logging functions have two aliases, log_type() and
> log_typemsg(). This is for historical, back-compatible reasons.

-------------------

**Module functions**

- [log_dep](evennia.utils.logger#log_dep)
- [log_depmsg](evennia.utils.logger#log_depmsg)
- [log_err](evennia.utils.logger#log_err)
- [log_errmsg](evennia.utils.logger#log_errmsg)
- [log_file](evennia.utils.logger#log_file)
- [log_info](evennia.utils.logger#log_info)
- [log_infomsg](evennia.utils.logger#log_infomsg)
- [log_trace](evennia.utils.logger#log_trace)
- [log_tracemsg](evennia.utils.logger#log_tracemsg)
- [log_warn](evennia.utils.logger#log_warn)
- [log_warnmsg](evennia.utils.logger#log_warnmsg)

-------------------

 **Module classes**

- date
  - datetime

_(classes found in this module are **bold**)_

-------------------

### log_dep

```python
log_dep(depmsg=None)
```
**Source:** [evennia/utils/logger.py#L94](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L94)

> Prints a deprecation message


### log_dep

```python
log_dep(depmsg=None)
```
**Source:** [evennia/utils/logger.py#L94](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L94)

> Prints a deprecation message


### log_err

```python
log_err(errmsg=None)
```
**Source:** [evennia/utils/logger.py#L47](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L47)

> Prints/logs an error message to the server log.
> 
> errormsg: (string) The message to be logged.


### log_err

```python
log_err(errmsg=None)
```
**Source:** [evennia/utils/logger.py#L47](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L47)

> Prints/logs an error message to the server log.
> 
> errormsg: (string) The message to be logged.


### log_file

```python
log_file(msg, filename="game.log")
```
**Source:** [evennia/utils/logger.py#L111](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L111)

> Arbitrary file logger using threads.  Filename defaults to
> 'game.log'. All logs will appear in the logs directory and log
> entries will start on new lines following datetime info.


### log_info

```python
log_info(infomsg=None)
```
**Source:** [evennia/utils/logger.py#L79](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L79)

> Prints any generic debugging/informative info that should appear in the log.
> 
> infomsg: (string) The message to be logged.


### log_info

```python
log_info(infomsg=None)
```
**Source:** [evennia/utils/logger.py#L79](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L79)

> Prints any generic debugging/informative info that should appear in the log.
> 
> infomsg: (string) The message to be logged.


### log_trace

```python
log_trace(errmsg=None)
```
**Source:** [evennia/utils/logger.py#L24](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L24)

> Log a traceback to the log. This should be called
> from within an exception. errmsg is optional and
> adds an extra line with added info.


### log_trace

```python
log_trace(errmsg=None)
```
**Source:** [evennia/utils/logger.py#L24](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L24)

> Log a traceback to the log. This should be called
> from within an exception. errmsg is optional and
> adds an extra line with added info.


### log_warn

```python
log_warn(warnmsg=None)
```
**Source:** [evennia/utils/logger.py#L63](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L63)

> Prints/logs any warnings that aren't critical but should be noted.
> 
> warnmsg: (string) The message to be logged.


### log_warn

```python
log_warn(warnmsg=None)
```
**Source:** [evennia/utils/logger.py#L63](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L63)

> Prints/logs any warnings that aren't critical but should be noted.
> 
> warnmsg: (string) The message to be logged.





