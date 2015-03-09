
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L14)]





#### ObjectAttributeInline.declared_fieldsets
 


#### ObjectAttributeInline.media
 









-------------------

## ObjectCreateForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L22)]


 > This form details the look of the fields


#### ObjectCreateForm.changed_data
 


#### ObjectCreateForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### ObjectCreateForm.media
 









-------------------

## ObjectDBAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L53)]





#### ObjectDBAdmin.declared_fieldsets
 


#### ObjectDBAdmin.media
 


#### ObjectDBAdmin.urls
 







### ObjectDBAdmin.get_fieldsets
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L85)]

```python
get_fieldsets(self, request, obj=None)
```




### ObjectDBAdmin.get_form
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L90)]

```python
get_form(self, request, obj=None, **kwargs)
```


 > Use special form during creation

### ObjectDBAdmin.save_model
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L103)]

```python
save_model(self, request, obj, form, change)
```






-------------------

## ObjectEditForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L42)]


 > Form used for editing. Extends the create one with more fields


#### ObjectEditForm.changed_data
 


#### ObjectEditForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### ObjectEditForm.media
 









-------------------

## ObjectTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L18)]





#### ObjectTagInline.declared_fieldsets
 


#### ObjectTagInline.media
 











