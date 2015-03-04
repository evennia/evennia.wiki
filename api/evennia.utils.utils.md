
----------------
|[evennia/utils/utils.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L0) | **[^up](evennia.utils)** |
----------------

(_**bold**_ classes are found in this module)

   - dict (_builtin_)
     - defaultdict
   - object (_builtin_)
     - _**[lazy_property](evennia.utils.utils#lazy_property)**_

-------------------

> General helper functions that don't fit neatly under any given category.
> 
> They provide some useful string and conversion methods that might
> be of use when designing your own game.

-------------------

## lazy_property

--------
|[evennia/utils/utils.py#L1171](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1171)|
--------

> Delays loading of property until first access. Credit goes to
> the Implementation in the werkzeug suite:
> http://werkzeug.pocoo.org/docs/utils/#werkzeug.utils.cached_property
> 
> This should be used as a decorator in a class and is in Evennia
> mainly used to lazy-load handlers:
> 
>   @lazy_property
>   def attributes(self):
>   return AttributeHandler(self)
> 
> Once initialized, the AttributeHandler will be available
> as a property "attributes" on the object.

### `__init__`

```python
__init__(self, func, name=None, doc=None)
```
--------
|[evennia/utils/utils.py#L1188](https://github.com/evennia/evennia/blob/master/evennia/utils/utils.py#L1188)|
--------

> Store all properties for now









