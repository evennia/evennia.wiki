
**Source:** [evennia/objects/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L0) | **[^up](evennia.objects)**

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
- ModelAdmin
  - _**[ObjectDBAdmin](evennia.objects.admin#objectdbadmin)**_
- TabularInline
  - [AttributeInline](evennia.typeclasses.admin#attributeinline)
    - _**[ObjectAttributeInline](evennia.objects.admin#objectattributeinline)**_
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[ObjectTagInline](evennia.objects.admin#objecttaginline)**_
- ModelForm
  - _**[ObjectCreateForm](evennia.objects.admin#objectcreateform)**_
    - _**[ObjectEditForm](evennia.objects.admin#objecteditform)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)

-------------------

*No functions found.*

-------------------

## ObjectAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L15)]


 *Defines inline descriptions of Attributes (experimental)*


#### ObjectAttributeInline.media
 



### ObjectAttributeInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ObjectCreateForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L33)]


 *This form details the look of the fields.*


#### ObjectCreateForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### ObjectCreateForm.media
 



### ObjectCreateForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/forms/models.py#L279)]

```python
__init__(self, data=None, files=None, auto_id="id_%s", prefix=None, \
    initial=None, \
    error_class=<class 'django.forms.utils.ErrorList'>, \
    label_suffix=None, empty_permitted=False, instance=None, \
    use_required_attribute=None, renderer=None)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ObjectDBAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L77)]


 *Describes the admin page for Objects.*


#### ObjectDBAdmin.media
 


#### ObjectDBAdmin.urls
 



### ObjectDBAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L574)]

```python
__init__(self, model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ObjectEditForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L61)]


 *Form used for editing. Extends the create one with more fields*


#### ObjectEditForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### ObjectEditForm.media
 



### ObjectEditForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/forms/models.py#L279)]

```python
__init__(self, data=None, files=None, auto_id="id_%s", prefix=None, \
    initial=None, \
    error_class=<class 'django.forms.utils.ErrorList'>, \
    label_suffix=None, empty_permitted=False, instance=None, \
    use_required_attribute=None, renderer=None)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ObjectTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L24)]


 *Defines inline descriptions of Tags (experimental)*


#### ObjectTagInline.media
 



### ObjectTagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









