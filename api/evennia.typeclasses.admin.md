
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L154)]


 > This form overrides the base behavior of the ModelForm that would be used for a Attribute-through-model.
 > Since the through-models only have access to the foreignkeys of the Attribute and the Object that they're
 > attached to, we need to spoof the behavior of it being a form that would correspond to its Attribute,
 > or the creation of an Attribute. Instead of being saved, we'll call to the Object's handler, which will handle
 > the creation, change, or deletion of an Attribute for us, as well as updating the handler's cache so that all
 > changes are instantly updated in-game.


#### AttributeForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### AttributeForm.media
 



### AttributeForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L185)]

```python
__init__(self, *args, **kwargs)
```


 > If we have an Attribute, then we'll prepopulate our instance with the fields we'd expect it
 > to have based on the Attribute. attr_key, attr_category, attr_value, attr_strvalue, attr_type,
 > and attr_lockstring all refer to the corresponding Attribute fields. The initial data of the form fields will
 > similarly be populated.





### AttributeForm.clean_attr_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L243)]

```python
clean_attr_value(self)
```


 > Prevent Sets from being cleaned due to literal_eval failing on them. Otherwise they will be turned into
 > unicode.

### AttributeForm.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L224)]

```python
save(self, commit=True)
```


 > One thing we want to do here is the or None checks, because forms are saved with an empty
 > string rather than null from forms, usually, and the Handlers may handle empty strings
 > differently than None objects. So for consistency with how things are handled in game,
 > we'll try to make sure that empty form fields will be None, rather than ''.



-------------------

## AttributeFormSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L255)]


 > Attribute version of TagFormSet, as above.


#### AttributeFormSet.cleaned_data
 
 > Returns a list of form.cleaned_data dicts for every form in self.forms.

#### AttributeFormSet.deleted_forms
 
 > Returns a list of forms that have been marked for deletion.

#### AttributeFormSet.empty_form
 


#### AttributeFormSet.errors
 
 > Returns a list of form.errors for every form in self.forms.

#### AttributeFormSet.extra_forms
 
 > Return a list of all the extra forms in this formset.

#### AttributeFormSet.initial_forms
 
 > Return a list of all the initial forms in this formset.

#### AttributeFormSet.media
 


#### AttributeFormSet.ordered_forms
 
 > Returns a list of form in the order specified by the incoming data.
 > Raises an AttributeError if ordering is not allowed.


### AttributeFormSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/forms/models.py#L882)]

```python
__init__(self, data=None, files=None, instance=None, save_as_new=False, \
    prefix=None, queryset=None, **kwargs)
```








### AttributeFormSet.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L260)]

```python
save(self, commit=True)
```






-------------------

## AttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L290)]


 > A handler for inline Attributes. This class should be subclassed in the admin of your models,
 > and the 'model' and 'related_field' class attributes must be set. model should be the
 > through model (ObjectDB_db_tag', for example), while related field should be the name
 > of the field on that through model which points to the model being used: 'objectdb',
 > 'msg', 'accountdb', etc.


#### AttributeInline.media
 



### AttributeInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```








### AttributeInline.get_formset
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L307)]

```python
get_formset(self, request, obj=None, **kwargs)
```


 > get_formset has to return a class, but we need to make the class that we return
 > know about the related_field that we'll use. Returning the class itself rather than
 > a proxy isn't threadsafe, since it'd be the base class and would change if multiple
 > people used the admin at the same time



-------------------

## TagAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L9)]


 > A django Admin wrapper for Tags.


#### TagAdmin.media
 


#### TagAdmin.urls
 



### TagAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L522)]

```python
__init__(self, model, admin_site)
```










-------------------

## TagForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L19)]


 > This form overrides the base behavior of the ModelForm that would be used for a
 > Tag-through-model.  Since the through-models only have access to the foreignkeys of the Tag and
 > the Object that they're attached to, we need to spoof the behavior of it being a form that would
 > correspond to its tag, or the creation of a tag. Instead of being saved, we'll call to the
 > Object's handler, which will handle the creation, change, or deletion of a tag for us, as well
 > as updating the handler's cache so that all changes are instantly updated in-game.


#### TagForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### TagForm.media
 



### TagForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L44)]

```python
__init__(self, *args, **kwargs)
```


 > If we have a tag, then we'll prepopulate our instance with the fields we'd expect it
 > to have based on the tag. tag_key, tag_category, tag_type, and tag_data all refer to
 > the corresponding tag fields. The initial data of the form fields will similarly be
 > populated.





### TagForm.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L70)]

```python
save(self, commit=True)
```


 > One thing we want to do here is the or None checks, because forms are saved with an empty
 > string rather than null from forms, usually, and the Handlers may handle empty strings
 > differently than None objects. So for consistency with how things are handled in game,
 > we'll try to make sure that empty form fields will be None, rather than ''.



-------------------

## TagFormSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L87)]


 > The Formset handles all the inline forms that are grouped together on the change page of the
 > corresponding object. All the tags will appear here, and we'll save them by overriding the
 > formset's save method. The forms will similarly spoof their save methods to return an instance
 > which hasn't been saved to the database, but have the relevant fields filled out based on the
 > contents of the cleaned form. We'll then use that to call to the handler of the corresponding
 > Object, where the handler is an AliasHandler, PermissionsHandler, or TagHandler, based on the
 > type of tag.


#### TagFormSet.cleaned_data
 
 > Returns a list of form.cleaned_data dicts for every form in self.forms.

#### TagFormSet.deleted_forms
 
 > Returns a list of forms that have been marked for deletion.

#### TagFormSet.empty_form
 


#### TagFormSet.errors
 
 > Returns a list of form.errors for every form in self.forms.

#### TagFormSet.extra_forms
 
 > Return a list of all the extra forms in this formset.

#### TagFormSet.initial_forms
 
 > Return a list of all the initial forms in this formset.

#### TagFormSet.media
 


#### TagFormSet.ordered_forms
 
 > Returns a list of form in the order specified by the incoming data.
 > Raises an AttributeError if ordering is not allowed.


### TagFormSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/forms/models.py#L882)]

```python
__init__(self, data=None, files=None, instance=None, save_as_new=False, \
    prefix=None, queryset=None, **kwargs)
```








### TagFormSet.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L98)]

```python
save(self, commit=True)
```






-------------------

## TagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L122)]


 > A handler for inline Tags. This class should be subclassed in the admin of your models,
 > and the 'model' and 'related_field' class attributes must be set. model should be the
 > through model (ObjectDB_db_tag', for example), while related field should be the name
 > of the field on that through model which points to the model being used: 'objectdb',
 > 'msg', 'accountdb', etc.


#### TagInline.media
 



### TagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```








### TagInline.get_formset
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/admin.py#L139)]

```python
get_formset(self, request, obj=None, **kwargs)
```


 > get_formset has to return a class, but we need to make the class that we return
 > know about the related_field that we'll use. Returning the class itself rather than
 > a proxy isn't threadsafe, since it'd be the base class and would change if multiple
 > people used the admin at the same time





