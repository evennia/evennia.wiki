
**Source:** [evennia/comms/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L0) | **[^up](evennia.comms)**

-------------------

This defines how Comm models are displayed in the web admin interface.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- ModelAdmin
  - _**[ChannelAdmin](evennia.comms.admin#channeladmin)**_
  - _**[MsgAdmin](evennia.comms.admin#msgadmin)**_
- TabularInline
  - [AttributeInline](evennia.typeclasses.admin#attributeinline)
    - _**[ChannelAttributeInline](evennia.comms.admin#channelattributeinline)**_
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[ChannelTagInline](evennia.comms.admin#channeltaginline)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)

-------------------

*No functions found.*

-------------------

## ChannelAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L47)]


 > Defines display for Channel objects


#### ChannelAdmin.media
 


#### ChannelAdmin.urls
 



### ChannelAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L522)]

```python
__init__(self, model, admin_site)
```








### ChannelAdmin.response_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L92)]

```python
response_add(self, request, obj, post_url_continue=None)
```




### ChannelAdmin.save_model
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L74)]

```python
save_model(self, request, obj, form, change)
```


 > Model-save hook.

#### Args:
 - **request** (Request):  Incoming request.
 - **obj** (Object):  Database object.
 - **form** (Form):  Form instance.
 - **change** (bool):  If this is a change or a new object.

### ChannelAdmin.subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L64)]

```python
subscriptions(self, obj)
```


 > Helper method to get subs from a channel.

#### Args:
 - **obj** (Channel):  The channel to get subs from.



-------------------

## ChannelAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L12)]


 > Inline display of Channel Attribute - experimental


#### ChannelAttributeInline.media
 



### ChannelAttributeInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```










-------------------

## ChannelTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L21)]


 > Inline display of Channel Tags - experimental


#### ChannelTagInline.media
 



### ChannelTagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```










-------------------

## MsgAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L30)]


 > Defines display for Msg objects


#### MsgAdmin.media
 


#### MsgAdmin.urls
 



### MsgAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L522)]

```python
__init__(self, model, admin_site)
```












