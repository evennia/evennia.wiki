
**Source:** [evennia/utils/spawner.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/spawner.py#L0) | **[^up](evennia.utils)**

-------------------

Spawner

The spawner takes input files containing object definitions in
dictionary forms. These use a prototype architecture to define
unique objects without having to make a Typeclass for each.

The main function is `spawn(*prototype)`, where the `prototype`
is a dictionary like this:

```python
GOBLIN = {
 "typeclass": "types.objects.Monster",
 "key": "goblin grunt",
 "health": lambda: randint(20,30),
 "resists": ["cold", "poison"],
 "attacks": ["fists"],
 "weaknesses": ["fire", "light"]
 "tags": ["mob", "evil", ('greenskin','mob')]
 "args": [("weapon", "sword")]
 }
```

Possible keywords are:
    prototype - string parent prototype
    key - string, the main object identifier
    typeclass - string, if not set, will use `settings.BASE_OBJECT_TYPECLASS`
    location - this should be a valid object or #dbref
    home - valid object or #dbref
    destination - only valid for exits (object or dbref)

    permissions - string or list of permission strings
    locks - a lock-string
    aliases - string or list of strings
    exec - this is a string of python code to execute or a list of such codes.
        This can be used e.g. to trigger custom handlers on the object. The
        execution namespace contains 'evennia' for the library and 'obj'
    tags - string or list of strings or tuples `(tagstr, category)`. Plain
        strings will be result in tags with no category (default tags).
    attrs - tuple or list of tuples of Attributes to add. This form allows
    more complex Attributes to be set. Tuples at least specify `(key, value)`
        but can also specify up to `(key, value, category, lockstring)`. If
        you want to specify a lockstring but not a category, set the category
        to `None`.
    ndb_<name> - value of a nattribute (ndb_ is stripped)
    other - any other name is interpreted as the key of an Attribute with
        its value. Such Attributes have no categories.

Each value can also be a callable that takes no arguments. It should
return the value to enter into the field and will be called every time
the prototype is used to spawn an object. Note, if you want to store
a callable in an Attribute, embed it in a tuple to the `args` keyword.

By specifying the "prototype" key, the prototype becomes a child of
that prototype, inheritng all prototype slots it does not explicitly
define itself, while overloading those that it does specify.

```python
GOBLIN_WIZARD = {
 "prototype": GOBLIN,
 "key": "goblin wizard",
 "spells": ["fire ball", "lighting bolt"]
 }

GOBLIN_ARCHER = {
 "prototype": GOBLIN,
 "key": "goblin archer",
 "attacks": ["short bow"]
}
```

One can also have multiple prototypes. These are inherited from the
left, with the ones further to the right taking precedence.

```python
ARCHWIZARD = {
 "attack": ["archwizard staff", "eye of doom"]

GOBLIN_ARCHWIZARD = {
 "key" : "goblin archwizard"
 "prototype": (GOBLIN_WIZARD, ARCHWIZARD),
}
```

The *goblin archwizard* will have some different attacks, but will
otherwise have the same spells as a *goblin wizard* who in turn shares
many traits with a normal *goblin*.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [spawn](evennia.utils.spawner#spawn)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)

-------------------

### spawn
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/spawner.py#L211)]

```python
spawn(*prototypes, **kwargs)
```


 > Spawn a number of prototyped objects.

#### Args:
 - **prototypes** (dict):  Each argument should be a prototype
  dictionary.
#### Kwargs:
 - **prototype_modules** (str or list):  A python-path to a prototype
  module, or a list of such paths. These will be used to build
  the global protparents dictionary accessible by the input
  prototypes. If not given, it will instead look for modules
  defined by settings.PROTOTYPE_MODULES.
 - **prototype_parents** (dict):  A dictionary holding a custom
  prototype-parent dictionary. Will overload same-named
  prototypes from prototype_modules.
 - **return_prototypes** (bool):  Only return a list of the
  prototype-parents (no object creation happens)



*No classes found*

