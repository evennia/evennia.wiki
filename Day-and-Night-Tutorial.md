[](A tutorial on using tickers to make days go by.)

This tutorial will have us create a simple day/night system for our MUD. The way we want to use this is to have all outdoor rooms echo time-related messages to the room. Things like "The sun sets", "The church bells strike midnight" and so on. 

One could imagine every outdoor room in the game having a script running on themselves that fires regularly. 

For this particular example it is however more efficient to do it another way, namely by using a "ticker-subscription" model. The principle is simple: Instead of having each Object individually track the time, they instead subscribe to be called by a global ticker who handles time keeping. Not only does this centralize and organize much of the code in one place, it also has less computing overhead. 

Evennia offers the [TickerHandler](TickerHandler) specifically for using the subscription model. We will use it for our day/night system. 

We will assume you know how to make your own Typeclasses. If not see one of the beginning tutorials. We will create a new DayNightRoom typeclass that is aware of the day-night cycle.

```python

    from ev import Room
    
    ECHOES = ["The sun rises in the east.", 
              "It's early morning",
              "It's mid-morning", 
              "It's mid-day", ...]  

    class DayNightRoom(Room):
        "This room is ticked with time info"        
        def at_object_creation(self):
            "called when room is first created"
            self.db.daynightindex = 0

        def at_daynight_update(self, *args, **kwargs):
            "ticked at regular intervals"
            ind = self.db.daynightindex
            echo = ECHOES[ind]
            
            # let everyone in the room know time changed
            self.msg_contents(echo)
           
            # step the time index
            if ind >= len(ECHOES)-1:
                ind = 0
            else:
                ind += 1
            self.db.daynightindex = ind
```

So we created a custom hook `at_daynight_update()`. Now we just need to call this hook at a regular interval. We will use the tickerhandler for this. 

```python

    from src.scripts.tickerhandler import TICKER_HANDLER

    # [below weatherroom is a previously created 
    # instance of our new WeatherRoom typeclass]

    TICKER_HANDLER.add(weatherroom, 2 * 60 * 60, hook_key="at_daynight_update") 
```

So we add our weatherroom to the global tickerhandler and tell it to tick `at_daynight_update` every two hours. Henceforth the room will inform everyone inside it when time changes. This particular example is not checking the time against Evennia's global time script (so the two will gradually go out of sync), that is something to consider for a more elaborate implementation.
