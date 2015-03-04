
([evennia/utils/logger.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/logger.py#L0))                     (**[^](evennia.utils)**)

-------------------

(_**bold**_ classes are found in this module)

   - date
     - datetime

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



