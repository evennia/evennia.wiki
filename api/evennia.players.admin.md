
([evennia/players/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L0))

## module inheritance tree
(_**bold**_ classes are found in this module)

   - [ModelAdmin](django.contrib.admin.options#ModelAdmin)
     - [UserAdmin](django.contrib.auth.admin#UserAdmin)
       - _**[PlayerDBAdmin](evennia.players.admin#PlayerDBAdmin)**_
   - [StackedInline](django.contrib.admin.options#StackedInline)
     - _**[PlayerInline](evennia.players.admin#PlayerInline)**_
   - [TabularInline](django.contrib.admin.options#TabularInline)
     - [AttributeInline](evennia.typeclasses.admin#AttributeInline)
       - _**[PlayerAttributeInline](evennia.players.admin#PlayerAttributeInline)**_
     - [TagInline](evennia.typeclasses.admin#TagInline)
       - _**[PlayerTagInline](evennia.players.admin#PlayerTagInline)**_
   - [AbstractUser](django.contrib.auth.models#AbstractUser)
     - [PlayerDB](evennia.players.models#PlayerDB)
   - [ModelForm](django.forms.models#ModelForm)
     - [UserChangeForm](django.contrib.auth.forms#UserChangeForm)
       - _**[PlayerDBChangeForm](evennia.players.admin#PlayerDBChangeForm)**_
     - [UserCreationForm](django.contrib.auth.forms#UserCreationForm)
       - _**[PlayerDBCreationForm](evennia.players.admin#PlayerDBCreationForm)**_
     - _**[PlayerForm](evennia.players.admin#PlayerForm)**_
   - [TypedObject](evennia.typeclasses.models#TypedObject)
     - [PlayerDB](evennia.players.models#PlayerDB)




## PlayerAttributeInline

([evennia/players/admin.py#L158](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L158))










## PlayerDBAdmin

([evennia/players/admin.py#L162](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L162))

This is the main creation screen for Users/players






### PlayerDBAdmin.save_model

```python
save_model(self, request, obj, form, change=None)
```

([evennia/players/admin.py#L203](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L203))





## PlayerDBChangeForm

([evennia/players/admin.py#L17](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L17))








### PlayerDBChangeForm.clean_username

```python
clean_username(self)
```

([evennia/players/admin.py#L35](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L35))





## PlayerDBCreationForm

([evennia/players/admin.py#L45](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L45))








### PlayerDBCreationForm.clean_username

```python
clean_username(self)
```

([evennia/players/admin.py#L63](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L63))





## PlayerForm

([evennia/players/admin.py#L71](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L71))

Defines how to display Players








## PlayerInline

([evennia/players/admin.py#L132](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L132))

Inline creation of Player








## PlayerTagInline

([evennia/players/admin.py#L154](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L154))











