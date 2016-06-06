An easy addition to add dynamic variety to your world objects is to give them some mass.  Why mass and not weight? Weight varies in setting; for example things on the Moon weigh 1/6 as much.  On Earth's surface and in most environments, the mass to weight factor is just 1.

So to get weight from mass in non-typical environments, multiply the mass by the G factor (assuming non-relativity).
That factor could be an attribute on the room or a zone if you're in space or on other planets, or gravity varies in your world.

In a gravity environment, mass can be used to calculate weight to spring a pressure plate trap or a floor giving way, determine a character's burden weight for travel speed...   Not considering gravity, mass will give a weapon swing, or a speeding meteor an inertia factor proportional to its potential striking force.

#### Objects

Now that we have reasons for keeping track of object mass, let's look at the default object class inside your mygame/typeclasses/objects.py and see how easy it is to total up mass from an object and its contents.

```python
# inside your mygame/typeclasses/objects.py

class Object(DefaultObject):
# [...]
    def get_mass(self):
        mass = self.attributes.get('mass') or 1  # Default objects have 1 unit mass.
        return reduce(lambda x, y: x+y.get_mass(),[mass] + self.contents)
```

If you only wanted specific object types to have mass or have the new object type in a different module, see [[Adding-Object-Typeclass-Tutorial]] with its Heavy class object. You could set the default for Heavy types to something much larger than 1 gram or whatever unit you want to use.  Any non-default mass would be stored on the `mass` [[Attributes]] of the objects.


#### Characters and rooms

You can add a `get_mass` definition to characters and rooms, also.

If you were in a one metric-ton elevator with four other friends also wearing armor and carrying gold bricks, you might wonder if this elevator's going to move, and how fast.

Assuming the unit is grams and the elevator itself weights 1,000 kilograms, it would already be `@set elevator/mass=1000000`, we're `@set me/mass=85000` and our armor is `@set armor/mass=50000`. We're each carrying 20 gold bars each `@set gold bar/mass=12400` then step into the elevator and see the following message in the elevator's appearance:
`Elevator weight and contents should not exceed 3 metric tons.`
Are we safe?  Maybe not if you consider dynamic loading. But at rest:

```python
# Elevator object knows when it checks itself:
if self.get_mass() < 3000000:
    pass  # Elevator functions as normal.
```

#### Inventory
Example of listing mass of items in your inventory:
(Assumes use of desc_brief instead of desc attribute - alter as you see fit, perhaps even displaying a clipped version of desc if desc_brief does not exist.)

```python
class CmdInventory(MuxCommand):
    """
    view inventory
    Usage:
      inventory
      inv
    Switches:
      /weight to display all available channels.
    Shows your inventory: carrying, wielding, wearing, obscuring.
    """

    key = "inventory"
    aliases = ["inv", "i"]
    locks = "cmd:all()"

    def func(self):
        "check inventory"
        items = self.caller.contents
        if not items:
            string = "You are not carrying anything."
        else:
            table = prettytable.PrettyTable(["name", "desc_brief"])
            table.header = False
            table.border = False
            for item in items:
                second = item.get_mass() \
                        if 'weight' in self.switches else item.db.desc_brief
                table.add_row(["%s" % item.get_display_name(self.caller.sessions), 
                               second and second or ""])
            string = "|wYou are carrying:\n%s" % table
        self.caller.msg(string)
```






