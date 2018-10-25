
**Source:** [evennia/comms/channelhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L0) | **[^up](evennia.comms)**

-------------------

The channel handler, accessed from this module as CHANNEL_HANDLER is a
singleton that handles the stored set of channels and how they are
represented against the cmdhandler.

If there is a channel named 'newbie', we want to be able to just write

    newbie Hello!

For this to work, 'newbie', the name of the channel, must be
identified by the cmdhandler as a command name. The channelhandler
stores all channels as custom 'commands' that the cmdhandler can
import and look through.

> Warning - channel names take precedence over command names, so make
sure to not pick clashing channel names.

Unless deleting a channel you normally don't need to bother about the
channelhandler at all - the create_channel method handles the update.

To delete a channel cleanly, delete the channel object, then call
update() on the channelhandler. Or use Channel.objects.delete() which
does this for you.

-------------------

**Module global variables**

- **CHANNELHANDLER**
- **CHANNEL_HANDLER**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - newobject
    - _**[ChannelHandler](evennia.comms.channelhandler#channelhandler)**_
- [Command](evennia.commands.command#command)
  - _**[ChannelCommand](evennia.comms.channelhandler#channelcommand)**_

-------------------

*No functions found.*

-------------------

## ChannelCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L38)]


 *{channelkey} channel*

 *{channeldesc}*

 *Usage:*
  {lower_channelkey}  <message>
  {lower_channelkey}/history [start]
  {lower_channelkey} off - mutes the channel
  {lower_channelkey} on  - unmutes the channel

 *Switch:*
 - **history**:  View 20 previous messages, either from the end or
  from <start> number of messages from the end.

#### Example:
{lower_channelkey} Hello World!
{lower_channelkey}/history
{lower_channelkey}/history 30



### ChannelCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### ChannelCommand.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L88)]

```python
func(self)
```


 *Create a new message and send it to channel, using*
 *the already formatted input.*

### ChannelCommand.get_extra_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L145)]

```python
get_extra_info(self, caller, **kwargs)
```


 *Let users know that this command is for communicating on a channel.*

#### Args:
 - **caller** (TypedObject):  A Character or Account who has entered an ambiguous command.

#### Returns:
A string with identifying information to disambiguate the object, conventionally with a preceding space.

### ChannelCommand.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L72)]

```python
parse(self)
```


 *Simple parser*



-------------------

## ChannelHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L158)]


 *The ChannelHandler manages all active in-game channels and*
 *dynamically creates channel commands for users so that they can*
 *just give the channel's key or alias to write to it. Whenever a*
 *new channel is created in the database, the update() method on*
 *this handler must be called to sync it with the database (this is*
 *done automatically if creating the channel with*
 *evennia.create_channel())*



### ChannelHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L170)]

```python
__init__(self)
```


 *Initializes the channel handler's internal state.*





### ChannelHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L195)]

```python
add(self, channel)
```


 *Add an individual channel to the handler. This is called*
 *whenever a new channel is created.*

#### Args:
 - **channel** (Channel):  The channel to add.

#### Notes:
To remove a channel, simply delete the channel object and
run self.update on the handler. This should usually be
handled automatically by one of the deletion methos of
the Channel itself.

### ChannelHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L195)]

```python
add(self, channel)
```


 *Add an individual channel to the handler. This is called*
 *whenever a new channel is created.*

#### Args:
 - **channel** (Channel):  The channel to add.

#### Notes:
To remove a channel, simply delete the channel object and
run self.update on the handler. This should usually be
handled automatically by one of the deletion methos of
the Channel itself.

### ChannelHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L186)]

```python
clear(self)
```


 *Reset the cache storage.*

### ChannelHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L260)]

```python
get(self, channelname=None)
```


 *Get a channel from the handler, or all channels*

#### Args:
 - **channelame** (str, optional):  Channel key, case insensitive.
 *Returns*
 - **channels** (list):  The matching channels in a list, or all
  channels in the handler.

### ChannelHandler.get_cmdset
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L276)]

```python
get_cmdset(self, source_object)
```


 *Retrieve cmdset for channels this source_object has*
 *access to send to.*

#### Args:
 - **source_object** (Object):  An object subscribing to one
  or more channels.

#### Returns:
 - **cmdsets** (list):  The Channel-Cmdsets `source_object` has
  access to.

### ChannelHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L233)]

```python
remove(self, channel)
```


 *Remove channel from channelhandler. This will also delete it.*

#### Args:
 - **channel** (Channel):  Channel to remove/delete.

### ChannelHandler.update
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L245)]

```python
update(self)
```


 *Updates the handler completely, including removing old removed*
 *Channel objects. This must be called after deleting a Channel.*





