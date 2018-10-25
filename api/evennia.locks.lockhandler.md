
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

- object (_builtin_)
  - newobject
    - _**[LockHandler](evennia.locks.lockhandler#lockhandler)**_
- _**[_ObjDummy](evennia.locks.lockhandler#_objdummy)**_
- Exception
  - _**[LockException](evennia.locks.lockhandler#lockexception)**_

-------------------

### check_lockstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L621)]

```python
check_lockstring(self, accessing_obj, lockstring, \
    no_superuser_bypass=False, default=False, access_type=None)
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L673)]

```python
get_all_lockfuncs()
```


 *Get a dict of available lock funcs.*

#### Returns:
 - **lockfuncs** (dict):  Mapping {lockfuncname:func}.


### validate_lockstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L654)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L127)]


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





### LockHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L293)]

```python
add(self, lockstring, validate_only=False)
```


 *Add a new lockstring to handler.*

#### Args:
 - **lockstring** (str or list):  A string on the form
  `"<access_type>:<functions>"`.  Multiple access types
  should be separated by semicolon (`;`). Alternatively,
  a list with lockstrings.
 - **validate_only** (bool, optional):  If True, validate the lockstring but
  don't actually store it.
#### Returns:
 - **success** (bool):  The outcome of the addition, `False` on
  error. If `validate_only` is True, this will be a tuple
  (bool, error), for pass/fail and a string error.

### LockHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L414)]

```python
all(self)
```


 *Return all lockstrings*

#### Returns:
 - **lockstrings** (list):  All separate lockstrings

### LockHandler.append
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L461)]

```python
append(self, access_type, lockstring, op="or")
```


 *Append a lock definition to access_type if it doesn't already exist.*

#### Args:
 - **access_type** (str):  Access type.
 - **lockstring** (str):  A valid lockstring, without the operator to
  link it to an eventual existing lockstring.
 - **op** (str):  An operator 'and', 'or', 'and not', 'or not' used
  for appending the lockstring to an existing access-type.
#### Note:
The most common use of this method is for use in commands where
the user can specify their own lockstrings. This method allows
the system to auto-add things like Admin-override access.

### LockHandler.cache_lock_bypass
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L277)]

```python
cache_lock_bypass(self, obj)
```


 *We cache superuser bypass checks here for efficiency. This*
 *needs to be re-run when an account is assigned to a character.*
 *We need to grant access to superusers. We need to check both*
 *directly on the object (accounts), through obj.account and using*
 *the get_account() method (this sits on serversessions, in some*
 *rare cases where a check is done before the login process has*
 *yet been fully finalized)*

#### Args:
 - **obj** (object):  This is checked for the `is_superuser` property.

### LockHandler.check
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L483)]

```python
check(self, accessing_obj, access_type, default=False, \
    no_superuser_bypass=False)
```


 *Checks a lock of the correct type by passing execution off to*
 *the lock function(s).*

#### Args:
 - **accessing_obj** (object):  The object seeking access.
 - **access_type** (str):  The type of access wanted.
 - **default** (bool, optional):  If no suitable lock type is
  found, default to this result.
 - **no_superuser_bypass** (bool):  Don't use this unless you
  really, really need to, it makes supersusers susceptible
  to the lock check.

#### Notes:
A lock is executed in the follwoing way:

Parsing the lockstring, we (during cache) extract the valid
lock functions and store their function objects in the right
order along with their args/kwargs. These are now executed in
sequence, creating a list of True/False values. This is put
into the evalstring, which is a string of AND/OR/NOT entries
separated by placeholders where each function result should
go. We just put those results in and evaluate the string to
get a final, combined True/False value for the lockstring.

The important bit with this solution is that the full
lockstring is never blindly evaluated, and thus there (should
be) no way to sneak in malign code in it. Only "safe" lock
functions (as defined by your settings) are executed.

### LockHandler.check_lockstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L558)]

```python
check_lockstring(self, accessing_obj, lockstring, \
    no_superuser_bypass=False, default=False, access_type=None)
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

### LockHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L443)]

```python
clear(self)
```


 *Remove all locks in the handler.*

### LockHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L424)]

```python
remove(self, access_type)
```


 *Remove a particular lock from the handler*

#### Args:
 - **access_type** (str):  The type of lock to remove.

#### Returns:
 - **success** (bool):  If the access_type was not found
  in the lock, this returns `False`.

### LockHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L397)]

```python
get(self, access_type=None)
```


 *Get the full lockstring or the lockstring of a particular*
 *access type.*

#### Args:
 - **access_type** (str, optional): 

#### Returns:
 - **lockstring** (str):  The matched lockstring, or the full
  lockstring if no access_type was given.

### LockHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L424)]

```python
remove(self, access_type)
```


 *Remove a particular lock from the handler*

#### Args:
 - **access_type** (str):  The type of lock to remove.

#### Returns:
 - **success** (bool):  If the access_type was not found
  in the lock, this returns `False`.

### LockHandler.replace
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L374)]

```python
replace(self, lockstring)
```


 *Replaces the lockstring entirely.*

#### Args:
 - **lockstring** (str):  The new lock definition.

 *Return:*
 - **success** (bool):  False if an error occurred.

#### Raises:
 - **LockException**:  If a critical error occurred.
  If so, the old string is recovered.

### LockHandler.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L452)]

```python
reset(self)
```


 *Set the reset flag, so the the lock will be re-cached at next*
 *checking.  This is usually called by @reload.*

### LockHandler.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/locks/lockhandler.py#L362)]

```python
validate(self, lockstring)
```


 *Validate lockstring syntactically, without saving it.*

#### Args:
 - **lockstring** (str):  Lockstring to validate.
#### Returns:
 - **valid** (bool):  If validation passed or not.





