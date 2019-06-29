
**Source:** [evennia/typeclasses/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L0) | **[^up](evennia.typeclasses)**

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

- MutableSet
  - [_SaverSet](evennia.utils.dbserialize#_saverset)
- date
  - datetime
- ModelAdmin
  - _**[TagAdmin](evennia.typeclasses.admin#tagadmin)**_
- TabularInline
  - _**[AttributeInline](evennia.typeclasses.admin#attributeinline)**_
  - _**[TagInline](evennia.typeclasses.admin#taginline)**_
- Model
  - [Tag](evennia.typeclasses.tags#tag)
- CharField
  - [PickledFormField](evennia.utils.picklefield#pickledformfield)
- BaseInlineFormSet
  - _**[AttributeFormSet](evennia.typeclasses.admin#attributeformset)**_
  - _**[TagFormSet](evennia.typeclasses.admin#tagformset)**_
- ModelForm
  - _**[AttributeForm](evennia.typeclasses.admin#attributeform)**_
  - _**[TagForm](evennia.typeclasses.admin#tagform)**_
- [_SaverMutable](evennia.utils.dbserialize#_savermutable)
  - [_SaverSet](evennia.utils.dbserialize#_saverset)

-------------------

*No functions found.*

-------------------

## AttributeForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L155)]


 *This form overrides the base behavior of the ModelForm that would be used for a Attribute-through-model.*
 *Since the through-models only have access to the foreignkeys of the Attribute and the Object that they're*
 *attached to, we need to spoof the behavior of it being a form that would correspond to its Attribute,*
 *or the creation of an Attribute. Instead of being saved, we'll call to the Object's handler, which will handle*
 *the creation, change, or deletion of an Attribute for us, as well as updating the handler's cache so that all*
 *changes are instantly updated in-game.*


#### AttributeForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### AttributeForm.media
 



### AttributeForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L182)]

```python
__init__(self, *args, **kwargs)
```


 *If we have an Attribute, then we'll prepopulate our instance with the fields we'd expect it*
 *to have based on the Attribute. attr_key, attr_category, attr_value, attr_type,*
 *and attr_lockstring all refer to the corresponding Attribute fields. The initial data of the form fields will*
 *similarly be populated.*







-------------------

## AttributeFormSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L250)]


 *Attribute version of TagFormSet, as above.*


#### AttributeFormSet.cleaned_data
 
 *Return a list of form.cleaned_data dicts for every form in self.forms.*

#### AttributeFormSet.deleted_forms
 
 *Return a list of forms that have been marked for deletion.*

#### AttributeFormSet.empty_form
 


#### AttributeFormSet.errors
 
 *Return a list of form.errors for every form in self.forms.*

#### AttributeFormSet.extra_forms
 
 *Return a list of all the extra forms in this formset.*

#### AttributeFormSet.initial_forms
 
 *Return a list of all the initial forms in this formset.*

#### AttributeFormSet.media
 


#### AttributeFormSet.ordered_forms
 
 *Return a list of form in the order specified by the incoming data.*
 *Raise an AttributeError if ordering is not allowed.*


### AttributeFormSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/forms/models.py#L883)]

```python
__init__(self, data=None, files=None, instance=None, save_as_new=False, \
    prefix=None, queryset=None, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L288)]


 *A handler for inline Attributes. This class should be subclassed in the admin of your models,*
 *and the 'model' and 'related_field' class attributes must be set. model should be the*
 *through model (ObjectDB_db_tag', for example), while related field should be the name*
 *of the field on that through model which points to the model being used: 'objectdb',*
 *'msg', 'accountdb', etc.*


#### AttributeInline.media
 



### AttributeInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## TagAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L10)]


 *A django Admin wrapper for Tags.*


#### TagAdmin.media
 


#### TagAdmin.urls
 



### TagAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L574)]

```python
__init__(self, model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## TagForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L20)]


 *This form overrides the base behavior of the ModelForm that would be used for a*
 *Tag-through-model.  Since the through-models only have access to the foreignkeys of the Tag and*
 *the Object that they're attached to, we need to spoof the behavior of it being a form that would*
 *correspond to its tag, or the creation of a tag. Instead of being saved, we'll call to the*
 *Object's handler, which will handle the creation, change, or deletion of a tag for us, as well*
 *as updating the handler's cache so that all changes are instantly updated in-game.*


#### TagForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### TagForm.media
 



### TagForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L45)]

```python
__init__(self, *args, **kwargs)
```


 *If we have a tag, then we'll prepopulate our instance with the fields we'd expect it*
 *to have based on the tag. tag_key, tag_category, tag_type, and tag_data all refer to*
 *the corresponding tag fields. The initial data of the form fields will similarly be*
 *populated.*







-------------------

## TagFormSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L88)]


 *The Formset handles all the inline forms that are grouped together on the change page of the*
 *corresponding object. All the tags will appear here, and we'll save them by overriding the*
 *formset's save method. The forms will similarly spoof their save methods to return an instance*
 *which hasn't been saved to the database, but have the relevant fields filled out based on the*
 *contents of the cleaned form. We'll then use that to call to the handler of the corresponding*
 *Object, where the handler is an AliasHandler, PermissionsHandler, or TagHandler, based on the*
 *type of tag.*


#### TagFormSet.cleaned_data
 
 *Return a list of form.cleaned_data dicts for every form in self.forms.*

#### TagFormSet.deleted_forms
 
 *Return a list of forms that have been marked for deletion.*

#### TagFormSet.empty_form
 


#### TagFormSet.errors
 
 *Return a list of form.errors for every form in self.forms.*

#### TagFormSet.extra_forms
 
 *Return a list of all the extra forms in this formset.*

#### TagFormSet.initial_forms
 
 *Return a list of all the initial forms in this formset.*

#### TagFormSet.media
 


#### TagFormSet.ordered_forms
 
 *Return a list of form in the order specified by the incoming data.*
 *Raise an AttributeError if ordering is not allowed.*


### TagFormSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/forms/models.py#L883)]

```python
__init__(self, data=None, files=None, instance=None, save_as_new=False, \
    prefix=None, queryset=None, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## TagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L123)]


 *A handler for inline Tags. This class should be subclassed in the admin of your models,*
 *and the 'model' and 'related_field' class attributes must be set. model should be the*
 *through model (ObjectDB_db_tag', for example), while related field should be the name*
 *of the field on that through model which points to the model being used: 'objectdb',*
 *'msg', 'accountdb', etc.*


#### TagInline.media
 



### TagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









