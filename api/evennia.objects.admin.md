
----------------
|[evennia/objects/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L0) | **[^up](evennia.objects)** |
----------------

(_**bold**_ classes are found in this module)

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

> 

-------------------

## ObjectAttributeInline

--------
|[evennia/objects/admin.py#L14](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L14)|
--------

> 







-------------------

## ObjectCreateForm

--------
|[evennia/objects/admin.py#L22](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L22)|
--------

> This form details the look of the fields







-------------------

## ObjectDBAdmin

--------
|[evennia/objects/admin.py#L53](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L53)|
--------

> 





### ObjectDBAdmin.get_fieldsets

```python
get_fieldsets(self, request, obj=None)
```
--------
|[evennia/objects/admin.py#L85](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L85)|
--------

> 

### ObjectDBAdmin.get_form

```python
get_form(self, request, obj=None, **kwargs)
```
--------
|[evennia/objects/admin.py#L90](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L90)|
--------

> Use special form during creation

### ObjectDBAdmin.save_model

```python
save_model(self, request, obj, form, change=None)
```
--------
|[evennia/objects/admin.py#L103](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L103)|
--------

> 



-------------------

## ObjectEditForm

--------
|[evennia/objects/admin.py#L42](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L42)|
--------

> Form used for editing. Extends the create one with more fields







-------------------

## ObjectTagInline

--------
|[evennia/objects/admin.py#L18](https://github.com/evennia/evennia/blob/master/evennia/objects/admin.py#L18)|
--------

> 









