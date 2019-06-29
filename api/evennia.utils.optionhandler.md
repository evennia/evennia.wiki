
**Source:** [evennia/utils/optionhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/optionhandler.py#L0) | **[^up](evennia.utils)**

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

- object
  - _**[InMemorySaveHandler](evennia.utils.optionhandler#inmemorysavehandler)**_
  - _**[OptionHandler](evennia.utils.optionhandler#optionhandler)**_

-------------------

*No functions found.*

-------------------

## InMemorySaveHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/optionhandler.py#L8)]


 *Fallback SaveHandler, implementing a minimum of the required save mechanism*
 *and storing data in memory.*



### InMemorySaveHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/optionhandler.py#L14)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## OptionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/optionhandler.py#L24)]


 *This is a generic Option handler. It is commonly used*
 *implements AttributeHandler. Retrieve options eithers as properties on*
 *this handler or by using the .get method.*

 *This is used for Account.options but it could be used by Scripts or Objects*
 *just as easily. All it needs to be provided is an options_dict.*



### OptionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/optionhandler.py#L35)]

```python
__init__(self, obj, options_dict=None, savefunc=None, loadfunc=None, \
    save_kwargs=None, load_kwargs=None)
```


 *Initialize an OptionHandler.*

#### Args:
 - **obj** (object):  The object this handler sits on. This is usually a TypedObject.
 - **options_dict** (dict):  A dictionary of option keys, where the values
  are options. The format of those tuples is: ('key', "Description to
  show", 'option_type', <default value>)
 - **savefunc** (callable):  A callable for all options to call when saving itself.
  It will be called as `savefunc(key, value, **save_kwargs)`. A common one
  to pass would be AttributeHandler.add.
 - **loadfunc** (callable):  A callable for all options to call when loading data into
  itself. It will be called as `loadfunc(key, default=default, **load_kwargs)`. 
  A common one to pass would be AttributeHandler.get.
 - **save_kwargs** (any):  Optional extra kwargs to pass into `savefunc` above.
 - **load_kwargs** (any):  Optional extra kwargs to pass into `loadfunc` above.
#### Notes:
Both loadfunc and savefunc must be specified. If only one is given, the other
will be ignored and in-memory storage will be used.









