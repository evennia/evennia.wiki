
**Source:** [evennia/locks/lockhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L0) | **[^up](evennia.locks)**

-------------------

A *lock* defines access to a particular subsystem or property of
Evennia. For example, the "owner" property can be impmemented as a
lock. Or the disability to lift an object or to ban users.


A lock consists of three parts:

 - access_type - this defines what kind of access this lock regulates. This
   just a string.
 - function call - this is one or many calls to functions that will determine
   if the lock is passed or not.
 - lock function(s). These are regular python functions with a special
   set of allowed arguments. They should always return a boolean depending
   on if they allow access or not.

A lock function is defined by existing in one of the modules
listed by settings.LOCK_FUNC_MODULES. It should also always
take four arguments looking like this:

   funcname(accessing_obj, accessed_obj, *args, **kwargs):
        [...]

The accessing object is the object wanting to gain access.
The accessed object is the object this lock resides on
args and kwargs will hold optional arguments and/or keyword arguments
to the function as a list and a dictionary respectively.

Example:

   perm(accessing_obj, accessed_obj, *args, **kwargs):
       "Checking if the object has a particular, desired permission"
       if args:
           desired_perm = args[0]
           return desired_perm in accessing_obj.permissions.all()
       return False

Lock functions should most often be pretty general and ideally possible to
re-use and combine in various ways to build clever locks.



Lock definition ("Lock string")

A lock definition is a string with a special syntax. It is added to
each object's lockhandler, making that lock available from then on.

The lock definition looks like this:

 'access_type:[NOT] func1(args)[ AND|OR][NOT] func2() ...'

That is, the access_type, a colon followed by calls to lock functions
combined with AND or OR. NOT negates the result of the following call.

Example:

 We want to limit who may edit a particular object (let's call this access_type
for 'edit', it depends on what the command is looking for). We want this to
only work for those with the Permission 'Builder'. So we use our lock
function above and define it like this:

  'edit:perm(Builder)'

Here, the lock-function perm() will be called with the string
'Builder' (accessing_obj and accessed_obj are added automatically,
you only need to add the args/kwargs, if any).

If we wanted to make sure the accessing object was BOTH a Builder and a
GoodGuy, we could use AND:

  'edit:perm(Builder) AND perm(GoodGuy)'

To allow EITHER Builder and GoodGuys, we replace AND with OR. perm() is just
one example, the lock function can do anything and compare any properties of
the calling object to decide if the lock is passed or not.

  'lift:attrib(very_strong) AND NOT attrib(bad_back)'

To make these work, add the string to the lockhandler of the object you want
to apply the lock to:

  obj.lockhandler.add('edit:perm(Builder)')

From then on, a command that wants to check for 'edit' access on this
object would do something like this:

  if not target_obj.lockhandler.has_perm(caller, 'edit'):
      caller.msg("Sorry, you cannot edit that.")

All objects also has a shortcut called 'access' that is recommended to
use instead:

  if not target_obj.access(caller, 'edit'):
      caller.msg("Sorry, you cannot edit that.")


Permissions

Permissions are just text strings stored in a comma-separated list on
typeclassed objects. The default perm() lock function uses them,
taking into account settings.PERMISSION_HIERARCHY. Also, the
restricted @perm command sets them, but otherwise they are identical
to any other identifier you can use.

-------------------

**Module global variables**

- **WARNING_LOG**

-------------------

**Module functions**

- [check_lockstring](evennia.locks.lockhandler#check_lockstring)
- [get_all_lockfuncs](evennia.locks.lockhandler#get_all_lockfuncs)
- [validate_lockstring](evennia.locks.lockhandler#validate_lockstring)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - _**[LockException](evennia.locks.lockhandler#lockexception)**_
- object
  - _**[LockHandler](evennia.locks.lockhandler#lockhandler)**_
  - _**[_ObjDummy](evennia.locks.lockhandler#_objdummy)**_

-------------------

### check_lockstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L649)]

```python
check_lockstring(accessing_obj, lockstring, no_superuser_bypass=False, \
    default=False, access_type=None)
```


 *Do a direct check against a lockstring ('atype:func()..'),*
 *without any intermediary storage on the accessed object.*

#### Args:
 - **accessing_obj** (object or None):  The object seeking access.
  Importantly, this can be left unset if the lock functions
  don't access it, no updating or storage of locks are made
  against this object in this method.
 - **lockstring** (str):  Lock string to check, on the form
  `"access_type:lock_definition"` where the `access_type`
  part can potentially be set to a dummy value to just check
  a lock condition.
 - **no_superuser_bypass** (bool, optional):  Force superusers to heed lock.
 - **default** (bool, optional):  Fallback result to use if `access_type` is set
  but no such `access_type` is found in the given `lockstring`.
 - **access_type** (str, bool):  If set, only this access_type will be looked up
  among the locks defined by `lockstring`.

 *Return:*
 - **access** (bool):  If check is passed or not.


### get_all_lockfuncs
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L706)]

```python
get_all_lockfuncs()
```


 *Get a dict of available lock funcs.*

#### Returns:
 - **lockfuncs** (dict):  Mapping {lockfuncname:func}.


### validate_lockstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L687)]

```python
validate_lockstring(lockstring)
```


 *Validate so lockstring is on a valid form.*

#### Args:
 - **lockstring** (str):  Lockstring to validate.

#### Returns:
 - **is_valid** (bool):  If the lockstring is valid or not.
 - **error** (str or None):  A string describing the error, or None
  if no error was found.



-------------------

## LockException
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L124)]


 *Raised during an error in a lock.*









-------------------

## LockHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L166)]


 *This handler should be attached to all objects implementing*
 *permission checks, under the property 'lockhandler'.*



### LockHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L173)]

```python
__init__(self, obj)
```


 *Loads and pre-caches all relevant locks and their functions.*

#### Args:
 - **obj** (object):  The object on which the lockhandler is
defined.









