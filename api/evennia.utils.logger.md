
**Source:** [evennia/utils/logger.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L0) | **[^up](evennia.utils)**

-------------------

Logging facilities

These are thin wrappers on top of Twisted's logging facilities; logs
are all directed either to stdout (if Evennia is running in
interactive mode) or to $GAME_DIR/server/logs.

The log_file() function uses its own threading system to log to
arbitrary files in $GAME_DIR/server/logs.

Note: All logging functions have two aliases, log_type() and
log_typemsg(). This is for historical, back-compatible reasons.

-------------------

**Module global variables**

- **LOG_FILE_HANDLES**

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

 **Module classes** (classes defined in this module are _**bold**_)

*No classes in this module.*

-------------------

### log_dep
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L103)]

```python
log_dep(depmsg)
```


 > Prints a deprecation message.

#### Args:
 - **depmsg** (str):  The deprecation message to log.


### log_dep
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L103)]

```python
log_dep(depmsg)
```


 > Prints a deprecation message.

#### Args:
 - **depmsg** (str):  The deprecation message to log.


### log_err
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L52)]

```python
log_err(errmsg)
```


 > Prints/logs an error message to the server log.

#### Args:
 - **errormsg** (str):  The message to be logged.


### log_err
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L52)]

```python
log_err(errmsg)
```


 > Prints/logs an error message to the server log.

#### Args:
 - **errormsg** (str):  The message to be logged.


### log_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L123)]

```python
log_file(msg, filename="game.log")
```


 > Arbitrary file logger using threads.

#### Args:
 - **filename** (str, optional):  Defaults to 'game.log'. All logs
  will appear in the logs directory and log entries will start
  on new lines following datetime info.


### log_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L88)]

```python
log_info(infomsg)
```


 > Prints any generic debugging/informative info that should appear in the log.

 > infomsg: (string) The message to be logged.


### log_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L88)]

```python
log_info(infomsg)
```


 > Prints any generic debugging/informative info that should appear in the log.

 > infomsg: (string) The message to be logged.


### log_trace
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L25)]

```python
log_trace(errmsg=None)
```


 > Log a traceback to the log. This should be called from within an
 > exception.

#### Args:
 - **errmsg** (str, optional):  Adds an extra line with added info
  at the end of the traceback in the log.


### log_trace
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L25)]

```python
log_trace(errmsg=None)
```


 > Log a traceback to the log. This should be called from within an
 > exception.

#### Args:
 - **errmsg** (str, optional):  Adds an extra line with added info
  at the end of the traceback in the log.


### log_warn
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L70)]

```python
log_warn(warnmsg)
```


 > Prints/logs any warnings that aren't critical but should be noted.

#### Args:
 - **warnmsg** (str):  The message to be logged.


### log_warn
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L70)]

```python
log_warn(warnmsg)
```


 > Prints/logs any warnings that aren't critical but should be noted.

#### Args:
 - **warnmsg** (str):  The message to be logged.



*No classes found*

