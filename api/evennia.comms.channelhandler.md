
----------------
|[evennia/comms/channelhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L0) | **[^up](evennia.comms)** |
----------------

(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - _**[ChannelHandler](evennia.comms.channelhandler#channelhandler)**_
   - [Command](evennia.commands.command#command)
     - _**[ChannelCommand](evennia.comms.channelhandler#channelcommand)**_
   - [TypedObject](evennia.typeclasses.models#typedobject)
     - [ChannelDB](evennia.comms.models#channeldb)

-------------------

> The channel handler handles the stored set of channels
> and how they are represented against the cmdhandler.
> 
> If there is a channel named 'newbie', we want to be able
> to just write
> 
> > newbie Hello!
> 
> For this to work, 'newbie', the name of the channel, must
> be identified by the cmdhandler as a command name. The
> channelhandler stores all channels as custom 'commands'
> that the cmdhandler can import and look through.
> 
> Warning - channel names take precedence over command names,
> so make sure to not pick clashing channel names.
> 
> Unless deleting a channel you normally don't need to bother about
> the channelhandler at all - the create_channel method handles the update.
> 
> To delete a channel cleanly, delete the channel object, then call
> update() on the channelhandler. Or use Channel.objects.delete() which
> does this for you.

-------------------

## ChannelCommand

--------
|[evennia/comms/channelhandler.py#L30](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L30)|
--------

> Channel
> 
> Usage:
>   <channel name or alias>  <message>
> 
> This is a channel. If you have subscribed to it, you can send to
> it by entering its name or alias, followed by the text you want to
> send.

### `__init__`

```python
__init__(self, **kwargs)
```
--------
|[evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)|
--------

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### ChannelCommand.func

```python
func(self)
```
--------
|[evennia/comms/channelhandler.py#L57](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L57)|
--------

> Create a new message and send it to channel, using
> the already formatted input.

### ChannelCommand.parse

```python
parse(self)
```
--------
|[evennia/comms/channelhandler.py#L49](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L49)|
--------

> Simple parser



-------------------

## ChannelHandler

--------
|[evennia/comms/channelhandler.py#L83](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L83)|
--------

> The ChannelHandler manages all active in-game channels and
> dynamically creates channel commands for users so that they can
> just give the channek's key or alias to write to it. Whenever a
> new channel is created in the database, the update() method on
> this handler must be called to sync it with the database (this is
> done automatically if creating the channel with
> evennia.create_channel())

### `__init__`

```python
__init__(self)
```
--------
|[evennia/comms/channelhandler.py#L94](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L94)|
--------

> Initializes the channel handler's internal state.





### ChannelHandler.add_channel

```python
add_channel(self, channel=None)
```
--------
|[evennia/comms/channelhandler.py#L129](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L129)|
--------

> Add an individual channel to the handler. This should be
> called whenever a new channel is created. To
> remove a channel, simply delete the channel object
> and run self.update on the handler.

### ChannelHandler.clear

```python
clear(self)
```
--------
|[evennia/comms/channelhandler.py#L106](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L106)|
--------

> Reset the cache storage.

### ChannelHandler.get_cmdset

```python
get_cmdset(self, source_object=None)
```
--------
|[evennia/comms/channelhandler.py#L156](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L156)|
--------

> Retrieve cmdset for channels this source_object has
> access to send to.

### ChannelHandler.update

```python
update(self)
```
--------
|[evennia/comms/channelhandler.py#L147](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L147)|
--------

> Updates the handler completely.





