
**Source:** [evennia/utils/containers.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/containers.py#L0) | **[^up](evennia.utils)**

-------------------

Containers

Containers are storage classes usually initialized from a setting. They
represent Singletons and acts as a convenient place to find resources (
available as properties on the singleton)

evennia.GLOBAL_SCRIPTS
evennia.OPTION_CLASSES

-------------------

**Module global variables**

- **GLOBAL_SCRIPTS**
- **OPTION_CLASSES**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - _**[Container](evennia.utils.containers#container)**_
    - _**[GlobalScriptContainer](evennia.utils.containers#globalscriptcontainer)**_
    - _**[OptionContainer](evennia.utils.containers#optioncontainer)**_

-------------------

*No functions found.*

-------------------

## Container
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/containers.py#L19)]


 *Base container class. A container is simply a storage object whose*
 *properties can be acquired as a property on it. This is generally*
 *considered a read-only affair.*

 *The container is initialized by a list of modules containing callables.*



### Container.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/containers.py#L30)]

```python
__init__(self)
```


 *Read data from module.*







-------------------

## GlobalScriptContainer
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/containers.py#L87)]


 *Simple Handler object loaded by the Evennia API to contain and manage a*
 *game's Global Scripts. Scripts to start are defined by*
 *`settings.GLOBAL_SCRIPTS`.*

#### Example:
  import evennia
  evennia.GLOBAL_SCRIPTS.scriptname

#### Note:
  This does not use much of the BaseContainer since it's not loading
  callables from settings but a custom dict of tuples.



### GlobalScriptContainer.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/containers.py#L102)]

```python
__init__(self)
```


 *Initialize the container by preparing scripts. Lazy-load only when the*
 *script is requested.*

#### Note: We must delay loading of typeclasses since this module may get
 *initialized before Scripts are actually initialized.*







-------------------

## OptionContainer
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/containers.py#L78)]


 *Loads and stores the final list of OPTION CLASSES.*

 *Can access these as properties or dictionary-contents.*



### OptionContainer.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/containers.py#L30)]

```python
__init__(self)
```


 *Read data from module.*









