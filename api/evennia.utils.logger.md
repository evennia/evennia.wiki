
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

*No variables found.*

-------------------

**Module functions**

- [log_dep](evennia.utils.logger#log_dep)
- [log_depmsg](evennia.utils.logger#log_depmsg)
- [log_err](evennia.utils.logger#log_err)
- [log_errmsg](evennia.utils.logger#log_errmsg)
- [log_file](evennia.utils.logger#log_file)
- [log_info](evennia.utils.logger#log_info)
- [log_infomsg](evennia.utils.logger#log_infomsg)
- [log_msg](evennia.utils.logger#log_msg)
- [log_sec](evennia.utils.logger#log_sec)
- [log_secmsg](evennia.utils.logger#log_secmsg)
- [log_server](evennia.utils.logger#log_server)
- [log_trace](evennia.utils.logger#log_trace)
- [log_tracemsg](evennia.utils.logger#log_tracemsg)
- [log_warn](evennia.utils.logger#log_warn)
- [log_warnmsg](evennia.utils.logger#log_warnmsg)
- [tail_log_file](evennia.utils.logger#tail_log_file)
- [timeformat](evennia.utils.logger#timeformat)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- date
  - datetime
- FileLogObserver
  - _**[PortalLogObserver](evennia.utils.logger#portallogobserver)**_
    - _**[ServerLogObserver](evennia.utils.logger#serverlogobserver)**_
- DailyLogFile
  - _**[WeeklyLogFile](evennia.utils.logger#weeklylogfile)**_
- LogFile
  - _**[EvenniaLogFile](evennia.utils.logger#evennialogfile)**_

-------------------

### log_dep
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L240)]

```python
log_dep(depmsg)
```


 *Prints a deprecation message.*

#### Args:
 - **depmsg** (str):  The deprecation message to log.


### log_dep
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L240)]

```python
log_dep(depmsg)
```


 *Prints a deprecation message.*

#### Args:
 - **depmsg** (str):  The deprecation message to log.


### log_err
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L169)]

```python
log_err(errmsg)
```


 *Prints/logs an error message to the server log.*

#### Args:
 - **errmsg** (str):  The message to be logged.


### log_err
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L169)]

```python
log_err(errmsg)
```


 *Prints/logs an error message to the server log.*

#### Args:
 - **errmsg** (str):  The message to be logged.


### log_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L375)]

```python
log_file(msg, filename="game.log")
```


 *Arbitrary file logger using threads.*

#### Args:
 - **msg** (str):  String to append to logfile.
 - **filename** (str, optional):  Defaults to 'game.log'. All logs
  will appear in the logs directory and log entries will start
  on new lines following datetime info.


### log_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L223)]

```python
log_info(infomsg)
```


 *Prints any generic debugging/informative info that should appear in the log.*

 *infomsg: (string) The message to be logged.*


### log_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L223)]

```python
log_info(infomsg)
```


 *Prints any generic debugging/informative info that should appear in the log.*

 *infomsg: (string) The message to be logged.*


### log_msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L124)]

```python
log_msg(msg)
```


 *Wrapper around log.msg call to catch any exceptions that might*
 *occur in logging. If an exception is raised, we'll print to*
 *stdout instead.*

#### Args:
 - **msg**:  The message that was passed to log.msg


### log_sec
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L257)]

```python
log_sec(secmsg)
```


 *Prints a security-related message.*

#### Args:
 - **secmsg** (str):  The security message to log.


### log_sec
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L257)]

```python
log_sec(secmsg)
```


 *Prints a security-related message.*

#### Args:
 - **secmsg** (str):  The security message to log.


### log_server
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L189)]

```python
log_server(servermsg)
```


 *This is for the Portal to log captured Server stdout messages (it's*
 *usually only used during startup, before Server log is open)*


### log_trace
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L140)]

```python
log_trace(errmsg=None)
```


 *Log a traceback to the log. This should be called from within an*
 *exception.*

#### Args:
 - **errmsg** (str, optional):  Adds an extra line with added info
  at the end of the traceback in the log.


### log_trace
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L140)]

```python
log_trace(errmsg=None)
```


 *Log a traceback to the log. This should be called from within an*
 *exception.*

#### Args:
 - **errmsg** (str, optional):  Adds an extra line with added info
  at the end of the traceback in the log.


### log_warn
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L203)]

```python
log_warn(warnmsg)
```


 *Prints/logs any warnings that aren't critical but should be noted.*

#### Args:
 - **warnmsg** (str):  The message to be logged.


### log_warn
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L203)]

```python
log_warn(warnmsg)
```


 *Prints/logs any warnings that aren't critical but should be noted.*

#### Args:
 - **warnmsg** (str):  The message to be logged.


### tail_log_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L405)]

```python
tail_log_file(filename, offset, nlines, callback=None)
```


 *Return the tail of the log file.*

#### Args:
 - **filename** (str):  The name of the log file, presumed to be in
  the Evennia log dir.
 - **offset** (int):  The line offset *from the end of the file* to start
  reading from. 0 means to start at the latest entry.
 - **nlines** (int):  How many lines to return, counting backwards
  from the offset. If file is shorter, will get all lines.
 - **callback** (callable, optional):  A function to manage the result of the
  asynchronous file access. This will get a list of lines. If unset,
  the tail will happen synchronously.

#### Returns:
 - **lines** (deferred or list):  This will be a deferred if `callable` is given,
  otherwise it will be a list with The nline entries from the end of the file, or
  all if the file is shorter than nlines.


### timeformat
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L36)]

```python
timeformat(when=None)
```


 *This helper function will format the current time in the same*
 *way as the twisted logger does, including time zone info. Only*
 *difference from official logger is that we only use two digits*
 *for the year and don't show timezone for CET times.*

#### Args:
 - **when** (int, optional):  This is a time in POSIX seconds on the form
  given by time.time(). If not given, this function will
  use the current time.

#### Returns:
 - **timestring** (str):  A formatted string of the given time.



-------------------

## EvenniaLogFile
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L277)]


 *A rotating logfile based off Twisted's LogFile. It overrides*
 *the LogFile's rotate method in order to append some of the last*
 *lines of the previous log to the start of the new log, in order*
 *to preserve a continuous chat history for channel log files.*



### EvenniaLogFile.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/twisted/python/logfile.py#L152)]

```python
__init__(self, name, directory, rotateLength=1000000, defaultMode=None, \
    maxRotatedFiles=None)
```


 *Create a log file rotating on length.*

 *@param name: file name.*
 *@type name: C{str}*
 *@param directory: path of the log file.*
 *@type directory: C{str}*
 *@param rotateLength: size of the log file where it rotates. Default to*
  1M.
 *@type rotateLength: C{int}*
 *@param defaultMode: mode used to create the file.*
 *@type defaultMode: C{int}*
 *@param maxRotatedFiles: if not None, max number of log files the class*
  creates. Warning: it removes all log files above this number.
 *@type maxRotatedFiles: C{int}*





### EvenniaLogFile.readlines
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L316)]

```python
readlines(self, *args, **kwargs)
```


 *Convenience method for accessing our _file attribute's readlines method,*
 *which is used in tail_log_function.*
#### Args:
  *args: same args as file.readlines
  **kwargs: same kwargs as file.readlines

#### Returns:
 - **lines** (list):  lines from our _file attribute.

### EvenniaLogFile.rotate
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L292)]

```python
rotate(self)
```


 *Rotates our log file and appends some number of lines from*
 *the previous log to the start of the new one.*

### EvenniaLogFile.seek
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L306)]

```python
seek(self, *args, **kwargs)
```


 *Convenience method for accessing our _file attribute's seek method,*
 *which is used in tail_log_function.*
#### Args:
  *args: Same args as file.seek
  **kwargs: Same kwargs as file.seek



-------------------

## PortalLogObserver
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L93)]


 *Reformat logging*



### PortalLogObserver.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/twisted/python/log.py#L491)]

```python
__init__(self, f)
```








### PortalLogObserver.emit
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L100)]

```python
emit(self, eventDict)
```


 *Copied from Twisted parent, to change logging output*



-------------------

## ServerLogObserver
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L120)]






### ServerLogObserver.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/twisted/python/log.py#L491)]

```python
__init__(self, f)
```








### ServerLogObserver.emit
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L100)]

```python
emit(self, eventDict)
```


 *Copied from Twisted parent, to change logging output*



-------------------

## WeeklyLogFile
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L73)]


 *Log file that rotates once per week*



### WeeklyLogFile.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/twisted/python/logfile.py#L29)]

```python
__init__(self, name, directory, defaultMode=None)
```


 *Create a log file.*

 *@param name: name of the file*
 *@param directory: directory holding the file*
 *@param defaultMode: permissions used to create the file. Default to*
 *current permissions of the file if the file exists.*





### WeeklyLogFile.shouldRotate
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L80)]

```python
shouldRotate(self)
```


 *Rotate when the date has changed since last write*

### WeeklyLogFile.write
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L87)]

```python
write(self, data)
```


 *Write data to log file*





