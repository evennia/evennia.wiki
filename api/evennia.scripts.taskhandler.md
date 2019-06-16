
**Source:** [evennia/scripts/taskhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L0) | **[^up](evennia.scripts)**

-------------------

Module containing the task handler for Evennia deferred tasks, persistent or not.

-------------------

**Module global variables**

- **TASK_HANDLER**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - timedelta
  - _**[TaskHandler](evennia.scripts.taskhandler#taskhandler)**_
- date
  - datetime
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

*No functions found.*

-------------------

## TaskHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L16)]


 *A light singleton wrapper allowing to access permanent tasks.*

 *When `utils.delay` is called, the task handler is used to create*
 *the task.  If `utils.delay`  is called with `persistent=True`, the*
 *task handler stores the new task and saves.*

 *It's easier to access these tasks (should it be necessary) using*
 *`evennia.scripts.taskhandler.TASK_HANDLER`, which contains one*
 *instance of this class, and use its `add` and `remove` methods.*



### TaskHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L31)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









