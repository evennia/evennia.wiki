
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

- dict
  - defaultdict
- object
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









