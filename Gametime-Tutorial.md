[](A tutorial on using tools to handle game time.)

A lot of games use a separate time system, running parallel to what we usually think as "the real time".  This game time might use specific units, might run at a different speed that the real time, or might even use a completely custom calendar.  Evennia offers basic tools to handle these various situations, and this tutorial will walk you through these features.

### A game time with a standard calendar

Some games might have different time settings, might run faster or slower than the real time, but would still use a standard calendar.  Most games based in modern times do so, for using a standard calendar has some advantages:

- Handling repetitive actions is much easier, since the converting remains very limited.
- Leap years and months of different length are automatically handled by the system.

Evennia assumes that, should you use any game time system (which isn't an obligation), you use a standard calendar by default.

#### Setting up the game time

All is done through the settings.  Here are the settings you should use if you want a game time with a standard calendar:

```python
# The time factor dictates if the game world runs faster (timefactor>1)
# or slower (timefactor<1) than the real world.
TIME_FACTOR = 2.0

# The starting point of your game time (the epoch), in seconds.
# In Python a value of 0 means Jan 1 1970 (use negatives for earlier
# start date). This will affect the returns from the utils.gametime
# module.
TIME_GAME_EPOCH = None
```

By default, the game time runs twice as fast as the real time.  You can set the time factor to be 1 (the game time would run exactly at the same speed than the real time) or lower (the game time will be slower than the real time).  Most games choose to have the game time spinning faster (you will find some games that have a time factor of 60, meaning the game time runs sixty times as fast as the real time, a minute in real time would be an hour in game time).

The epoch is a slightly more complex setting.  It should contain a number of seconds that would indicate the time your game started.  As indicated, an epoch of 0 would mean January 1st, 1970.  If you want to set your time in the future, you just need to find the starting point in seconds.  There are several ways to do this in Python, this method will show you how to do it in local time:

```python
# We're looking for the number of seconds in January 1st, 2020
from datetime import datetime
import time
start = datetime(2020, 1, 1)
time.mktime(start.timetuple())
```

This should return a rather HUGE number of seconds.  You can put it directly in your settings (editing `server/conf/settings.py`):

```python
TIME_GAME_EPOCH = 1577865600
```

Reload the game with `@reload`, and then use the `@time` command.  You should see something like this:

```
+----------------------------+-------------------------------------+
| Server time                |                                     |
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
| Current uptime             | 20 seconds                          |
| Total runtime              | 1 day, 1 hour, 55 minutes           |
| First start                | 2017-02-12 15:47:50.565000          |
| Current time               | 2017-02-13 17:43:10.760000          |
+----------------------------+-------------------------------------+
| In-Game time               | Real time x 2                       |
+~~~~~~~~~~~~~~~~~~~~~~~~~~~~+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
| Epoch (from settings)      | 2020-01-01 00:00:00                 |
| Total time passed:         | 1 day, 17 hours, 34 minutes         |
| Current time               | 2020-01-02 17:34:55.430000          |
+----------------------------+-------------------------------------+
```

The line that is most relevant here is the game time epoch.  You see it shown at 2020-01-01.  From this point forward, the game time keeps increasing.  If you keep typing `@time`, you'll see the game time updated correctly... and going twice as fast as the real time (this can be set, as described above).

#### Time-related events

The `gametime` utility also has a way to schedule game-related events, taking into account your game time, and assuming a standard calendar (see below for the same feature with a custom calendar).  It can be used to have a specific message every day at 6:00 AM, to show the sun rises, for instance.

The function `schedule()` should be used here.  It will create a [script](Scripts) with some additional features to make sure the script is always executed when the game time matches the given parameters.

The `schedule` function takes as arguments:

- The callback, the function to be called when time is up.
- The keyword `repeat` (`False` by default) to indicate whether this function should be called repeatedly.
- Additional keyword arguments `sec`, `min`, `hour`, `day`, `month` and `year` to describe the time to schedule.  If the parameter isn't given, assume the current value of this specific unit.

Here is a short example.  I write the `gametime.py` file in the `world` folder:

```python
"""
Time-related events.
"""

from evennia.utils.gametime import *
from typeclasses.rooms import Room

def at_sunrise():
    """When the sun rises, display a message in every room."""
    # Browse all rooms
    for room in Room.objects.all():
        room.msg_contents("The sun rises from the eastern horizon.")

def subscribe():
    """Subscribe the events."""
    script = schedule(at_sunrise, hour=6, min=0, sec=0)
    script.key = "at sunrise"
```

If you want to test this function, you can easily do something like:

```
@py/edit
from world.gametime import subscribe
subscribe()
:wq
```

The script will be created most silently.  You can use the `@scripts` command to see it.  You can stop it from here, if you want.

You can also configure your game to run the `at_sunrise` function every day at 6:00 AM.  You only need to update the call to `schedule` to set `repeat` to `True`:

```python
def subscribe():
    """Subscribe the events."""
    script = schedule(at_sunrise, repeat=True, hour=6, min=0, sec=0)
    script.key = "at sunrise"
```

In this example, when you call the `subscribe` function, the script will be scheduled to run every day.  It will survive a reload or even a server restart.  It will not be stopped, unless you stop it manually with `@scripts/stop`.

We have used the `@py` command here: nothing prevents you from adding the system into your game code.  Remember to be careful not to add each event at startup, however, otherwise there will be a lot of events scheduled when the sun rises.

The `schedule` function when using `repeat` set to `True` works with the higher, non-specified unit.  In our example, we have specified hour, minute and second.  The higher unit we haven't specified is day: `schedule` assumes we mean "run the callback every day at the specified time".  Therefore, you can have an event that runs every hour at HH:30, or every month on the 3rd day.

A word of caution for repeated scripts on a daily, monthly or yearly basis: the standard calendar, as used by the `gametime` module, doesn't have the same number of days per month and the same number of days per year.  `schedule` will try to match your initial configuration as best as it can, but there might be some delays with scripts to run on the end of the month.  One good example would be if you set a script to run every month on the 31st.  Such a script would run on January the 31st.  In February, it won't find the 31st, so it may execute on March 2nd or 3rd.  It will then run on March 31st.  No 31st in April, it will run on May 1st.  Then on May 31st.  And so on.

### A game time with a custom calendar

Using a custom calendar to handle game time is sometimes most useful if you want to create, or use, a fictional universe.  For instance, if you want to create the Shire calendar, as imagined by Tolkien, with its 12 months of 30 days.  That would give only 360 days per year, and we must assume hobbits weren't really fond of following the astronomical calendar.  Alternatively, you could create a planet in a different solar system with days of 29 hours and months of only 18 days, why not?

Evennia handles custom calendars in a specific contrib, called `convert_gametime`.  We are going to use it while setting up our calendar.

#### Setting up the custom calendar

The custom calendar can mostly be set in the settings.  The options below aren't "default settings", but the `custom_gametime` contrib will use them.  So you can add these settings to your file `server/conf/settings.py`:

```python
# Number of seconds per minute
TIME_SECS_PER_MIN = 60
# Number of minutes per hour
TIME_MINS_PER_HOUR = 60
# Number of hours per day
TIME_HOURS_PER_DAY = 24
# Number of days per week
TIME_DAYS_PER_WEEK = 7
# Number of weeks per month
TIME_WEEKS_PER_MONTH = 4
# Number of months per year
TIME_MONTHS_PER_YEAR = 12
```

These settings define the length of each units.  A unit below will always use the unit just above in its definition.  It means that a month contains 4 weeks... of 7 days... which gives months of 28 days.  This setting gives you basic configuration to change the length of each unit.  Remember, however, that if you change a higher unit, all units defined below will use it.

For instance, if you set a minute to contain 100 seconds instead of 60, your hour will contain 6000 seconds (100 seconds per minute times 60 minutes per hour).

There is a last setting that can be used to bypass unit numbers and meaning.  In our first example of the Shire calendar, used by hobbits in Tolkien, we don't really need the notion of weeks... but we need the notion of months having 30 days, not 28.

You may notice there is no setting "number of days per month".  But there is an additional setting that would contain all units of your game.  Its name is `TIME_UNITS`, and it's a dictionary containing as keys the name of the unit, and as value the number of seconds (the smallest unit for us) in this unit.  Here is the configuration for the Shire calendar:

```python
TIME_UNITS = {
        "sec": 1,
        "min": 60,
        "hour": 60 * 60,
        "day": 60 * 60 * 24,
        "month": 60 * 60 * 24 * 30,
        "year": 60 * 60 * 24 * 30 * 12,
}
```

We give each unit we want as keys.  Values represent the number of seconds in that unit.  Hour is set to 60 * 60 (that is, 3600 seconds per hour).  Notice that we don't specify the week unit in this configuration:  instead, we skip from days to months directly.

In order for this setting to work properly, remember all units have to be multiples of the previous units.  If you create day, it needs to be multiple of hours, for instance.

In our example, in `server/conf/settings.py`, we might have something like:

```python
# Time factor
TIME_FACTOR = 4

# Game time epoch
TIME_GAME_EPOCH = 0

# Units
TIME_UNITS = {
        "sec": 1,
        "min": 60,
        "hour": 60 * 60,
        "day": 60 * 60 * 24,
        "month": 60 * 60 * 24 * 30,
        "year": 60 * 60 * 24 * 30 * 12,
}
```

Notice we have set a time epoch of 0.  Using a custom calendar, we will come up with a nice display of time.  We're sure that, when the game time starts, it will be in year 0, month 0, day 0, and at midnight.

#### A command to display the current game time

As pointed out earlier, the `@time` command is meant to be used with a standard calendar, not a custom one.  We can easily set a new command.  We'll call it `time`, as is often the case on other MU*.  Here's an example of how we could write it (for the example, you can create a file `gametime.py` in your `commands` directory and paste this code in it):

```python
"""
Time-related commands.
"""

from evennia.contrib.custom_gametime import *

from commands.command import Command

class CmdTime(Command):

    """
    Display the time.

    Syntax:
        time

    """

    key = "time"
    locks = "cmd:all()"

    def func(self):
        """Execute the time command."""
        # Get the absolute game time
        year, month, day, hour, min, sec = custom_gametime(absolute=True)
        string = "We are in year {year}, day {day}, month {month}."
        string += "\nIt's {hour:02}:{min:02}:{sec:02}."
        self.msg(string.format(year=year, month=month, day=day,
                hour=hour, min=min, sec=sec))
```

Don't forget to add it in your CharacterCmdSet to see this command:

```python
from commands.gametime import CmdTime

class CharacterCmdSet(default_cmds.CharacterCmdSet):
    """
    The `CharacterCmdSet` contains general in-game commands like `look`,
    `get`, etc available on in-game Character objects. It is merged with
    the `PlayerCmdSet` when a Player puppets a Character.
    """
    key = "DefaultCharacter"

    def at_cmdset_creation(self):
        """
        Populates the cmdset
        """
        super(CharacterCmdSet, self).at_cmdset_creation()
        self.add(CmdTime())
```

Reload your game with the `@reload` command.  You should now see the `time` command.  If you enter it, you might see something like:

    We are in year 0, day 0, month 0.
    It's 00:52:17.

You could display it a bit more prettily with names for months and perhaps even days, if you want.

#### Time-related events

The `custom_gametime` module also has a way to schedule game-related events, taking into account your game time (and your custom calendar).  It can be used to have a specific message every day at 6:00 AM, to show the sun rises, for instance.

The function `schedule()` should be used here.  It will create a [script](Scripts) with some additional features to make sure the script is always executed when the game time matches the given parameters.

The `schedule` function takes as arguments:

- The callback, the function to be called when time is up.
- The keyword `repeat` (`False` by default) to indicate whether this function should be called repeatedly.
- The units given as extra arguments.  These keywords should match the names of units defined in your settings.

Here is a short example.  I write the `gametime.py` file in the `world` folder:

```python
"""
Time-related events.
"""

from evennia.contrib.custom_gametime import *
from typeclasses.rooms import Room

def at_sunrise():
    """When the sun rises, display a message in every room."""
    # Browse all rooms
    for room in Room.objects.all():
        room.msg_contents("The sun rises from the eastern horizon.")

def subscribe():
    """Subscribe the events."""
    script = schedule(at_sunrise, hour=6, min=0, sec=0)
    script.key = "at sunrise"
```

If you want to test this function, you can easily do something like:

```
@py/edit
from world.gametime import subscribe
subscribe()
:wq
```

The script will be created most silently.  You can use the `@scripts` command to see it.  You can stop it from here, if you want.

You can also configure your game to run the `at_sunrise` function every day at 6:00 AM.  You only need to update the call to `schedule` to set `repeat` to `True`:

```python
def subscribe():
    """Subscribe the events."""
    script = schedule(at_sunrise, repeat=True, hour=6, min=0, sec=0)
    script.key = "at sunrise"
```

In this example, when you call the `subscribe` function, the script will be scheduled to run every day.  It will survive a reload or even a server restart.  It will not be stopped, unless you stop it manually with `@scripts/stop`.

We have used the `@py` command here: nothing prevents you from adding the system into your game code.  Remember to be careful not to add each event at startup, however, otherwise there will be a lot of events scheduled when the sun rises.

The `schedule` function when using `repeat` set to `True` works with the higher, non-specified unit.  In our example, we have specified hour, minute and second.  The higher unit we haven't specified is day: `schedule` assumes we mean "run the callback every day at the specified time".  Therefore, you can have an event that runs every hour at HH:30, or every month on the 3rd day.

For more information, refer to the documentation of the `gametime` module (in `utils/gametime.py`), and the `custom_gametime` contrib (in `contrib/custom_gametime.py`) if you use a custom calendar.