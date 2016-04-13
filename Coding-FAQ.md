This FAQ page is for users to share their solutions to coding problems and present a solution. Keep it brief and link to the docs if you can rather than too lengthy explanations. Don't forget to check if an answer already exists before answering - maybe you can clarify that answer rather than to make a new Q&A section. 

## Q: Removing default commands
How does one *remove* (not replace) e.g. the default `get` [Command](Commands) from the Character [Command Set](CmdSets)?
## A: 
Go to `mygame/commands/default_cmdsets.py`. Find the `CharacterCmdSet` class. It has one method named `at_cmdset_creation`. At the end of that method, add the following line: `self.remove(default_cmds.CmdGet())`. See the [Adding Commands Tutorial](Adding Commands Tutorial) for more info. 