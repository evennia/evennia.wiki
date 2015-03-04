
**Source:** [evennia/utils/spawner.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/spawner.py#L0) | **[^up](evennia.utils)**

-------------------

> Spawner
> 
> The spawner takes input files containing object definitions in
> dictionary forms. These use a prototype architechture to define
> unique objects without having to make a Typeclass for each.
> 
> The main function is spawn(*prototype), where the prototype
> is a dictionary like this:
> 
> GOBLIN = {
> "typeclass": "types.objects.Monster",
> "key": "goblin grunt",
> "health": lambda: randint(20,30),
> "resists": ["cold", "poison"],
> "attacks": ["fists"],
> "weaknesses": ["fire", "light"]
> }
> 
> Possible keywords are:
>   prototype - string parent prototype
>   key - string, the main object identifier
>   typeclass - string, if not set, will use settings.BASE_OBJECT_TYPECLASS
>   location - this should be a valid object or #dbref
>   home - valid object or #dbref
>   destination - only valid for exits (object or dbref)
> 
>   permissions - string or list of permission strings
>   locks - a lock-string
>   aliases - string or list of strings
> 
>   ndb_<name> - value of a nattribute (ndb_ is stripped)
>   any other keywords are interpreted as Attributes and their values.
> 
> Each value can also be a callable that takes no arguments. It should
> return the value to enter into the field and will be called every time
> the prototype is used to spawn an object.
> 
> By specifying a prototype, the child will inherit all prototype slots
> it does not explicitly define itself, while overloading those that it
> does specify.
> 
> GOBLIN_WIZARD = {
> "prototype": GOBLIN,
> "key": "goblin wizard",
> "spells": ["fire ball", "lighting bolt"]
> }
> 
> GOBLIN_ARCHER = {
> "prototype": GOBLIN,
> "key": "goblin archer",
> "attacks": ["short bow"]
> }
> 
> One can also have multiple prototypes. These are inherited from the
> left, with the ones further to the right taking precedence.
> 
> ARCHWIZARD = {
> "attack": ["archwizard staff", "eye of doom"]
> 
> GOBLIN_ARCHWIZARD = {
> "key" : "goblin archwizard"
> "prototype": (GOBLIN_WIZARD, ARCHWIZARD),
> }
> 
> The goblin archwizard will have some different attacks, but will
> otherwise have the same spells as a goblin wizard who in turn shares
> many traits with a normal goblin.

-------------------

**Module functions**

- [spawn](evennia.utils.spawner#spawn)

-------------------

 **Module classes**

- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)

_(classes found in this module are **bold**)_

-------------------

### spawn

```python
spawn(*prototypes, **kwargs)
```
**Source:** [evennia/utils/spawner.py#L158](https://github.com/evennia/evennia/blob/master/evennia/utils/spawner.py#L158)

> Spawn a number of prototyped objects. Each argument should be a
> prototype dictionary.
> 
> keyword args:
>   prototype_modules - a python-path to a
>   prototype module, or a list of such paths. These will be used
>   to build the global protparents dictionary accessible by the
>   input prototypes. If not given, it will instead look for modules
>   defined by settings.PROTOTYPE_MODULES.
>   prototype_parents - a dictionary holding a custom prototype-parent dictionary. Will
>   overload same-named prototypes from prototype_modules.
>   return_prototypes - only return a list of the prototype-parents
>   (no object creation happens)





