[](A-tutorial-on-making-NPC's-do-things-(like-reply)-when-a-character-says-something.)

This tutorial shows the implementation of an NPC object that responds to characters speaking in their location. In this example the NPC parrots what is said, but any actions could be triggered this way.

It is assumed that you already know how to create custom room and character typeclasses, please see the [Basic Game tutorial](https://github.com/evennia/evennia/wiki/Tutorial%20for%20basic%20MUSH%20like%20game) if you haven't already done this.

What we will need is the following: 

- An NPC typeclass that can react when someone speaks

To begin with, we need to create an NPC typeclass.

```python
# mygame/typeclasses/npc.py

from characters import Character
class Npc(Character):
    """
    A NPC typeclass which extends the character class.
    """
    def at_heard_say(self, message, from_obj):
        """
         A simple listener and response. 
        """ 
        self.execute_cmd("Say %s said: %s" % (from_obj, message) )
```

We also need to modify the default msg action for this object, I've pasted the entirety below the next section, the following was added at the beginning of the function.

```python
        if type(text[1]) is dict:
            if text[0].find("You say") == -1:
                for key, value in text[1].items():
                    if key == "type":
                        if value == "say":
                            self.at_heard_say(text[0][text[0].find("\"")+1:len(text[0])-1], from_obj)
```
Essentially, if the message is a say, that isn't something that the specific NPC has said, perform the at_heard_say function.

You also need to include the following import:
```python
from evennia.utils.utils import (variable_from_module, lazy_property,
                                 make_iter, to_unicode, is_iter)
```
The entire file in full for ease:

```python
# mygame/typeclasses/npc.py

from characters import Character
from evennia.utils.utils import (variable_from_module, lazy_property,
                                 make_iter, to_unicode, is_iter)

class Npc(Character):
    """
    A NPC typeclass which extends the character class.
    """
            
    def at_heard_say(self, message, from_obj):
        """
        Called when the object hears something said
        """
        
        #self.execute_cmd("Say %s said: %s" % (from_obj, message) )

    def msg(self, text=None, from_obj=None, session=None, options=None, **kwargs):
        """
        Emits something to a session attached to the object.

        Args:
            text (str or tuple, optional): The message to send. This
                is treated internally like any send-command, so its
                value can be a tuple if sending multiple arguments to
                the `text` oob command.
            from_obj (obj or list, optional): object that is sending. If
                given, at_msg_send will be called. This value will be
                passed on to the protocol. If iterable, will execute hook
                on all entities in it.
            session (Session or list, optional): Session or list of
                Sessions to relay data to, if any. If set, will force send
                to these sessions. If unset, who receives the message
                depends on the MULTISESSION_MODE.
            options (dict, optional): Message-specific option-value
                pairs. These will be applied at the protocol level.
        Kwargs:
            any (string or tuples): All kwarg keys not listed above
                will be treated as send-command names and their arguments
                (which can be a string or a tuple).

        Notes:
            `at_msg_receive` will be called on this Object.
            All extra kwargs will be passed on to the protocol.

        """
    
        if type(text[1]) is dict:
            if text[0].find("You say") == -1:
                for key, value in text[1].items():
                    if key == "type":
                        if value == "say":
                            self.at_heard_say(text[0][text[0].find("\"")+1:len(text[0])-1], from_obj)
        # try send hooks
        if from_obj:
            for obj in make_iter(from_obj):
                try:
                    obj.at_msg_send(text=text, to_obj=self, **kwargs)
                except Exception:
                    logger.log_trace()
        try:
            if not self.at_msg_receive(text=text, **kwargs):
                # if at_msg_receive returns false, we abort message to this object
                return
        except Exception:
            logger.log_trace()

        kwargs["options"] = options

        # relay to session(s)
        sessions = make_iter(session) if session else self.sessions.all()
        for session in sessions:
            session.data_out(text=text, **kwargs)
```
Now that's done, let's create an NPC and see what it has to say for itself.

```
@reload
@create/drop Guild Master:npc.Npc
```

(you could also give the path as `typeclasses.npc.Npc`, but Evennia will look into the `typeclasses` folder automatically so this is a little shorter). 

say hi

You say, "hi"

Guild Master says, "Anna said: hi"
