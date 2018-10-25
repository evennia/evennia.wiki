
**Source:** [evennia/server/throttle.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/throttle.py#L0) | **[^up](evennia.server)**

-------------------

*No documentation found for this module.*

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
  - deque
  - _**[Throttle](evennia.server.throttle#throttle)**_

-------------------

*No functions found.*

-------------------

## Throttle
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/throttle.py#L6)]


 *Keeps a running count of failed actions per IP address.*

 *Available methods indicate whether or not the number of failures exceeds a*
 *particular threshold.*

 *This version of the throttle is usable by both the terminal server as well*
 *as the web server, imposes limits on memory consumption by using deques*
 *with length limits instead of open-ended lists, and removes sparse keys when*
 *no recent failures have been recorded.*



### Throttle.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/throttle.py#L21)]

```python
__init__(self, **kwargs)
```


 *Allows setting of throttle parameters.*

#### Kwargs:
 - **limit** (int):  Max number of failures before imposing limiter
 - **timeout** (int):  number of timeout seconds after
  max number of tries has been reached.
 - **cache_size** (int):  Max number of attempts to record per IP within a
  rolling window; this is NOT the same as the limit after which
  the throttle is imposed!





### Throttle.check
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/throttle.py#L84)]

```python
check(self, ip)
```


 *This will check the session's address against the*
 *storage dictionary to check they haven't spammed too many*
 *fails recently.*

#### Args:
 - **ip** (str):  IP address of requestor

#### Returns:
 - **throttled** (bool):  True if throttling is active,
  False otherwise.

### Throttle.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/throttle.py#L37)]

```python
get(self, ip=None)
```


 *Convenience function that returns the storage table, or part of.*

#### Args:
 - **ip** (str, optional):  IP address of requestor

#### Returns:
 - **storage** (dict):  When no IP is provided, returns a dict of all
  current IPs being tracked and the timestamps of their recent
  failures.
 - **timestamps** (deque):  When an IP is provided, returns a deque of
  timestamps of recent failures only for that IP.

### Throttle.update
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/throttle.py#L55)]

```python
update(self, ip, failmsg="Exceeded threshold.")
```


 *Store the time of the latest failure.*

#### Args:
 - **ip** (str):  IP address of requestor
 - **failmsg** (str, optional):  Message to display in logs upon activation
  of throttle.

#### Returns:
None





