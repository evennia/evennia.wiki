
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

- object (_builtin_)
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L15)]


 > A light singleton wrapper allowing to access permanent tasks.

 > When `utils.delay` is called, the task handler is used to create
 > the task.  If `utils.delay`  is called with `persistent=True`, the
 > task handler stores the new task and saves.

 > It's easier to access these tasks (should it be necessary) using
 > `evennia.scripts.taskhandler.TASK_HANDLER`, which contains one
 > instance of this class, and use its `add` and `remove` methods.



### TaskHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L30)]

```python
__init__(self)
```








### TaskHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L92)]

```python
add(self, timedelay, callback, *args, **kwargs)
```


 > Add a new persistent task in the configuration.

#### Args:
 - **timedelay** (int or float):  time in sedconds before calling the callback.
 - **callback** (function or instance method):  the callback itself
 - **any** (any):  any additional positional arguments to send to the callback

#### Kwargs:
 - **persistent** (bool, optional):  persist the task (store it).
 - **any** (any):  additional keyword arguments to send to the callback

### TaskHandler.create_delays
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L182)]

```python
create_delays(self)
```


 > Create the delayed tasks for the persistent tasks.

#### Note:
  This method should be automatically called when Evennia starts.

### TaskHandler.do_task
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L165)]

```python
do_task(self, task_id)
```


 > Execute the task (call its callback).

#### Args:
 - **task_id** (int):  a valid task ID.

#### Note:
This will also remove it from the list of current tasks.

### TaskHandler.load
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L34)]

```python
load(self)
```


 > Load from the ServerConfig.

#### Note:
  This should be automatically called when Evennia starts.
  It populates `self.tasks` according to the ServerConfig.

### TaskHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L148)]

```python
remove(self, task_id)
```


 > Remove a persistent task without executing it.

#### Args:
 - **task_id** (int):  an existing task ID.

#### Note:
A non-persistent task doesn't have a task_id, it is not stored
in the TaskHandler.

### TaskHandler.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/taskhandler.py#L65)]

```python
save(self)
```


 > Save the tasks in ServerConfig.





