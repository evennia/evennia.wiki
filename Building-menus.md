[](Describe-building-menus-in-a-tutorial.)

# The building_menu contrib

This contrib allows you to write custom and easy to use building menu.  As the name implies, these menus are most useful for building things, that is, your builders might appreciate them, although you can use them for your players as well.

Building menus are somewhat similar to EvMenu although they don't use the  same system at all, and make building easier, more specifically.  They attempt to replicate what other engines refer to "building editors", which allowws to build in a menu instead of having to enter a lot of complex commands.  Builders might appreciate this simplicity, and if the code that was used to create them is simple as well, coders could find this contrib useful.

## A simple menu

Before diving in, there are some things to point out:

- Building menus require to work on an object.  This object will be edited by manipulations in the menu.  So that you could create a menu to add/edit a room, an exit, a character and so on.
- Building menus are arranged in layers of choices.  A choice gives access to an option or to a sub-menu.  Choices are linked to commands (usually very short).  For instance, in the example shown below, to edit the room key, after opening the building menu, you can type `k`.  That will lead you to the key choice where you can enter a new key for the room.  Then you can enter `@` to leave this choice and go back to the entire menu.  (All of this can be changed).
- To open the menu, you will need something like a command.  This contrib offers a basic command for demonstration, but we will override it in this example, using the same code with more flexibility.

So let's add a very basic example to begin with.

### A generic editing command

Let's begin by add a new command.  You could add or edit the following file (there's no trick here, feel free to orgzanize the code differently):

```python
# file: commands/building.py

from commands.command import Command

MENUS = {
        "Room": BuildingMenuRoom,
}


class EditCmd(Command):

    """
    Editing command.

    Usage:
      @edit [object]

    Open a building menu to edit the specified object.  This menu allows to
    specific information about this object.

    Examples:
      @edit here
      @edit self
      @edit #142

    """

    key = "@edit"
    locks = "cmd:id(1) or perm(Builders)"
    help_category = "Building"

    def func(self):
        if not self.args.strip():
            self.msg("|rYou should provide an argument to this function: the object to edit.|n")
            return

        obj = self.caller.search(self.args.strip(), global_search=True)
        if not obj:
            return

        # Find the menu depending on the object type
        Menu = MENUS.get(obj.typename)
        if not Menu:
            self.msg("|rThe object {} cannot be edited.|n".format(obj.get_display_name(self.caller)))
            return

        menu = Menu(self.caller, obj)
        menu.open()
```
