
**Source:** [evennia/scripts/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/admin.py#L0) | **[^up](evennia.scripts)**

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

- ModelAdmin
  - _**[ScriptDBAdmin](evennia.scripts.admin#scriptdbadmin)**_
- TabularInline
  - [AttributeInline](evennia.typeclasses.admin#attributeinline)
    - _**[ScriptAttributeInline](evennia.scripts.admin#scriptattributeinline)**_
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[ScriptTagInline](evennia.scripts.admin#scripttaginline)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ScriptDB](evennia.scripts.models#scriptdb)

-------------------

*No functions found.*

-------------------

## ScriptAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/admin.py#L22)]


 > Inline attribute tags.


#### ScriptAttributeInline.media
 



### ScriptAttributeInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```










-------------------

## ScriptDBAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/admin.py#L31)]


 > Displaying the main Script page.


#### ScriptDBAdmin.media
 


#### ScriptDBAdmin.urls
 



### ScriptDBAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L522)]

```python
__init__(self, model, admin_site)
```








### ScriptDBAdmin.save_model
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/admin.py#L55)]

```python
save_model(self, request, obj, form, change)
```


 > Model-save hook.

#### Args:
 - **request** (Request):  Incoming request.
 - **obj** (Object):  Database object.
 - **form** (Form):  Form instance.
 - **change** (bool):  If this is a change or a new object.



-------------------

## ScriptTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/admin.py#L13)]


 > Inline script tags.


#### ScriptTagInline.media
 



### ScriptTagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```












