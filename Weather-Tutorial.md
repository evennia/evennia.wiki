[](A tutorial on using tickers to make days go by.)

This tutorial will have us create a simple weather system for our MUD. The way we want to use this is to have all outdoor rooms echo weather-related messages to the room at regular and semi-random intervals. Things like "Clouds gather above", "It starts to rain" and so on. 

One could imagine every outdoor room in the game having a script running on themselves that fires regularly. For this particular example it is however more efficient to do it another way, namely by using a "ticker-subscription" model. The principle is simple: Instead of having each Object individually track the time, they instead subscribe to be called by a global ticker who handles time keeping. Not only does this centralize and organize much of the code in one place, it also has less computing overhead. 

Evennia offers the [TickerHandler](TickerHandler) specifically for using the subscription model. We will use it for our weather system. 

We will assume you know how to make your own Typeclasses. If not see one of the beginning tutorials. We will create a new WeatherRoom typeclass that is aware of the day-night cycle.

```python

    import random
    from ev import Room
    
    ECHOES = ["The sky is clear.", 
              "Clouds gather overhead.",
              "It's starting to drizzle."
              "A breeze of wind is felt."
              "The wind is picking up"] # etc  

    class WeatherRoom(Room):
        "This room is ticked at regular intervals"        
 
        def at_weather_update(self, *args, **kwargs):
            "ticked at regular intervals"
            echo = random.choice(ECHO)
            self.msg_contents(echo)
```

We created a custom hook `at_weather_update(*args, **kwargs)`, letting it have any argument or keyword as required by hooks called by the TickerHandler. Note that if we didn't want to come up with our own hook-name we could just have called it `at_tick`, which is what `tickerhandler` calls by default. Now we just need the TickerHandler to call this hook at a regular interval. 

```python

    from ev import tickerhandler, create_object
    
    # we assume our WeatherRoom typeclass is stored in weather.py
    weatherroom = create_object("weather.WeatherRoom", key="Myweatherroom")

    tickerhandler.add(weathertroom, 60 * 60, hook_key="at_weather_update") 
```

So we add our weatherroom to the global tickerhandler and tell it to tick `at_weather_update` every hour.  Henceforth the room will inform everyone inside it when the weather changes. This particular example is of course very simplistic - the weather echoes are just randomly chosen and don't care what weather came before it. Expanding it to be more realistic is a useful exercise. 
