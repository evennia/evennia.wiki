[](A policy discussion about how why the default commands look the way they do.)

Evennia allows for any command syntax. If you like the way DikuMUDs,
LPMuds or MOOs handle things, you could emulate that with Evennia. If
you are ambitious you could even design a whole new style, perfectly
fitting your own dreams of the ideal game. 

We do offer a default however. The default Evennia setup tends to
*resemble* [MUX2](http://www.tinymux.org/), and its cousins
[PennMUSH](http://www.pennmush.org),
[TinyMUSH](http://tinymush.sourceforge.net/), and
[RhostMUSH](http://www.rhostmush.org/). While the reason for this
similarity is partly historical, these codebases offer very mature
feature sets for administration and building.

We do *not* aim to deliver a fully compatible MUX syntax however.
Evennia works very differently from a MUX, notably in the lack of an
online softcode language (a policy explained [here](Soft Code)). The
MUX syntax has also grown organically over a very long time and is,
frankly, rather arcane in places. So Evennia does not shy from
changing the syntax when necessary. The default command syntax should
at most be referred to as "MUX-like". 

## Documentation policy

All the commands in the default command sets should have their
doc-strings formatted on a similar form: 

```python
      """
      Short header
    
      Usage:
        key[/switches, if any] <mandatory args> [<optional args or types>]
    
      Switches:
        switch1    - description
        switch2    - description
    
      Examples:
        usage example and output
    
      Longer documentation detailing the command.
    
      """
```

Two spaces are used for indentation in all default commands. The
`Switches` and `Examples` headers are optional. Here is the `nick`
command as an example: 

```python
      """
      Define a personal alias/nick
    
        Usage:
          nick[/switches] <nickname> = [<string>]
          alias             ''
    
        Switches:
          object   - alias an object
          player   - alias a player
          clearall - clear all your aliases
          list     - show all defined aliases (also "nicks" works)
    
        Examples:
          nick hi = say Hello, I'm Sarah!
          nick/object tom = the tall man
    
        A 'nick' is a personal shortcut you create for your own use [...]
    
        """
```

For commands that *require arguments*, the policy is for it to return
a `Usage:` string if the command is entered without any arguments. So
for such commands, the Command body should contain something to the
effect of

```python
      if not self.args:
          self.caller.msg("Usage: nick[/switches] <nickname> = [<string>]")
          return
```
