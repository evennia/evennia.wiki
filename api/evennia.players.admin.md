
([evennia/players/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L0))

## module inheritance tree
(_**bold**_ classes are found in this module)

   - [ModelAdmin](django.contrib.admin.options#modeladmin)
     - [UserAdmin](django.contrib.auth.admin#useradmin)
       - _**[PlayerDBAdmin](evennia.players.admin#playerdbadmin)**_
   - [StackedInline](django.contrib.admin.options#stackedinline)
     - _**[PlayerInline](evennia.players.admin#playerinline)**_
   - [TabularInline](django.contrib.admin.options#tabularinline)
     - [AttributeInline](evennia.typeclasses.admin#attributeinline)
       - _**[PlayerAttributeInline](evennia.players.admin#playerattributeinline)**_
     - [TagInline](evennia.typeclasses.admin#taginline)
       - _**[PlayerTagInline](evennia.players.admin#playertaginline)**_
   - [AbstractUser](django.contrib.auth.models#abstractuser)
     - [PlayerDB](evennia.players.models#playerdb)
   - [ModelForm](django.forms.models#modelform)
     - [UserChangeForm](django.contrib.auth.forms#userchangeform)
       - _**[PlayerDBChangeForm](evennia.players.admin#playerdbchangeform)**_
     - [UserCreationForm](django.contrib.auth.forms#usercreationform)
       - _**[PlayerDBCreationForm](evennia.players.admin#playerdbcreationform)**_
     - _**[PlayerForm](evennia.players.admin#playerform)**_
   - [TypedObject](evennia.typeclasses.models#typedobject)
     - [PlayerDB](evennia.players.models#playerdb)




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











