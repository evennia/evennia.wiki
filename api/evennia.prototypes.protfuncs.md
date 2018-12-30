
**Source:** [evennia/prototypes/protfuncs.py#L0](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L0) | **[^up](evennia.prototypes)**

-------------------

Protfuncs are function-strings embedded in a prototype and allows for a builder to create a
prototype with custom logics without having access to Python. The Protfunc is parsed using the
inlinefunc parser but is fired at the moment the spawning happens, using the creating object's
session as input.

In the prototype dict, the protfunc is specified as a string inside the prototype, e.g.:

    { ...

    "key": "$funcname(arg1, arg2, ...)"

    ...  }

and multiple functions can be nested (no keyword args are supported). The result will be used as the
value for that prototype key for that individual spawn.

Available protfuncs are callables in one of the modules of `settings.PROT_FUNC_MODULES`. They
are specified as functions

    def funcname (*args, **kwargs)

where *args are the arguments given in the prototype, and **kwargs are inserted by Evennia:

    - session (Session): The Session of the entity spawning using this prototype.
    - prototype (dict): The dict this protfunc is a part of.
    - current_key (str): The active key this value belongs to in the prototype.
    - testing (bool): This is set if this function is called as part of the prototype validation; if
        set, the protfunc should take care not to perform any persistent actions, such as operate on
        objects or add things to the database.

Any traceback raised by this function will be handled at the time of spawning and abort the spawn
before any object is created/updated. It must otherwise return the value to store for the specified
prototype key (this value must be possible to serialize in an Attribute).

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [add](evennia.prototypes.protfuncs#add)
- [center_justify](evennia.prototypes.protfuncs#center_justify)
- [choice](evennia.prototypes.protfuncs#choice)
- [dbref](evennia.prototypes.protfuncs#dbref)
- [div](evennia.prototypes.protfuncs#div)
- [eval](evennia.prototypes.protfuncs#eval)
- [full_justify](evennia.prototypes.protfuncs#full_justify)
- [left_justify](evennia.prototypes.protfuncs#left_justify)
- [mult](evennia.prototypes.protfuncs#mult)
- [obj](evennia.prototypes.protfuncs#obj)
- [objlist](evennia.prototypes.protfuncs#objlist)
- [protkey](evennia.prototypes.protfuncs#protkey)
- [randint](evennia.prototypes.protfuncs#randint)
- [random](evennia.prototypes.protfuncs#random)
- [right_justify](evennia.prototypes.protfuncs#right_justify)
- [sub](evennia.prototypes.protfuncs#sub)
- [toint](evennia.prototypes.protfuncs#toint)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

*No classes in this module.*

-------------------

### add
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L141)]

```python
add(*args, **kwargs)
```


 *Usage: $add(val1, val2)*
 *Returns the result of val1 + val2. Values must be*
  valid simple Python structures possible to add,
  such as numbers, lists etc.


### center_justify
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L95)]

```python
center_justify(*args, **kwargs)
```


 *Usage: $center_justify(<text>)*
 *Returns <text> centered in screen width.*


### choice
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L107)]

```python
choice(*args, **kwargs)
```


 *Usage: $choice(val, val, val, ...)*
 *Returns one of the values randomly*


### dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L333)]

```python
dbref(*args, **kwargs)
```


 *Usage $dbref(<#dbref>)*
 *Returns one Object searched globally by #dbref. Error if #dbref is invalid.*


### div
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L210)]

```python
div(*args, **kwargs)
```


 *Usage: $div(val1, val2)*
 *Returns the value of val1 / val2. Values must be numbers and*
  the result is always a float.


### eval
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L246)]

```python
eval(*args, **kwargs)
```


 *Usage $eval(<expression>)*
 *Returns evaluation of a simple Python expression. The string may *only* consist of the following*
  Python literal structures: strings, numbers, tuples, lists, dicts, booleans,
  and None. The strings can also contain #dbrefs. Escape embedded protfuncs as $$protfunc(..)
  - those will then be evaluated *after* $eval.


### full_justify
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L117)]

```python
full_justify(*args, **kwargs)
```


 *Usage: $full_justify(<text>)*
 *Returns <text> filling up screen width by adding extra space.*


### left_justify
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L73)]

```python
left_justify(*args, **kwargs)
```


 *Usage: $left_justify(<text>)*
 *Returns <text> left-justified.*


### mult
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L187)]

```python
mult(*args, **kwargs)
```


 *Usage: $mul(val1, val2)*
 *Returns the value of val1 * val2. The values must be*
  valid simple Python structures possible to
  multiply, like strings and/or numbers.


### obj
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L312)]

```python
obj(*args, **kwargs)
```


 *Usage $obj(<query>)*
 *Returns one Object searched globally by key, alias or #dbref. Error if more than one.*


### objlist
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L324)]

```python
objlist(*args, **kwargs)
```


 *Usage $objlist(<query>)*
 *Returns list with one or more Objects searched globally by key, alias or #dbref.*


### protkey
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L129)]

```python
protkey(*args, **kwargs)
```


 *Usage: $protkey(<key>)*
 *Returns the value of another key in this prototoype. Will raise an error if*
  the key is not found in this prototype.


### randint
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L61)]

```python
randint(*args, **kwargs)
```


 *Usage: $randint(start, end)*
 *Returns random integer in interval [start, end]*


### random
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L52)]

```python
random(*args, **kwargs)
```


 *Usage: $random()*
 *Returns a random value in the interval [0, 1)*


### right_justify
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L84)]

```python
right_justify(*args, **kwargs)
```


 *Usage: $right_justify(<text>)*
 *Returns <text> right-justified across screen width.*


### sub
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L164)]

```python
sub(*args, **kwargs)
```


 *Usage: $del(val1, val2)*
 *Returns the value of val1 - val2. Values must be*
  valid simple Python structures possible to
  subtract.


### toint
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/protfuncs.py#L232)]

```python
toint(*args, **kwargs)
```


 *Usage: $toint(<number>)*
 *Returns <number> as an integer.*



*No classes found*

