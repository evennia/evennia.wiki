
**Source:** [evennia/contrib/egi_client/client.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L0) | **[^up](evennia.contrib.egi_client)**

-------------------

*No documentation found for this module.*

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - _**[EvenniaGameIndexClient](evennia.contrib.egi_client.client#evenniagameindexclient)**_
  - _**[StringProducer](evennia.contrib.egi_client.client#stringproducer)**_
  - HTTPConnectionPool
  - Headers
- AbstractUser
  - [AccountDB](evennia.accounts.models#accountdb)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [AccountDB](evennia.accounts.models#accountdb)
- Factory
  - _HTTP11ClientFactory
    - _**[QuietHTTP11ClientFactory](evennia.contrib.egi_client.client#quiethttp11clientfactory)**_
- Protocol
  - _**[SimpleResponseReceiver](evennia.contrib.egi_client.client#simpleresponsereceiver)**_
- _AgentBase
  - Agent

-------------------

*No functions found.*

-------------------

## EvenniaGameIndexClient
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L21)]


 *This client class is used for gathering and sending game details to the*
 *Evennia Game Index. Since EGI is in the early goings, this isn't*
 *incredibly configurable as far as what is being sent.*



### EvenniaGameIndexClient.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L28)]

```python
__init__(self, on_bad_request=None)
```


 *:param on_bad_request: Optional callable to trigger when a bad request*
  was sent. This is almost always going to be due to bad config.





### EvenniaGameIndexClient.handle_egd_response
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L120)]

```python
handle_egd_response(self, response)
```




### EvenniaGameIndexClient.send_game_details
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/twisted/internet/defer.py#L1601)]

```python
send_game_details(*args, **kwargs)
```


 *This is where the magic happens. Send details about the game to the*
 *Evennia Game Index.*



-------------------

## QuietHTTP11ClientFactory
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L169)]


 *Silences the obnoxious factory start/stop messages in the default client.*



### QuietHTTP11ClientFactory.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/twisted/web/client.py#L1153)]

```python
__init__(self, quiescentCallback, metadata)
```










-------------------

## SimpleResponseReceiver
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L131)]


 *Used for pulling the response body out of an HTTP response.*



### SimpleResponseReceiver.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L136)]

```python
__init__(self, status_code, d)
```








### SimpleResponseReceiver.connectionLost
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L144)]

```python
connectionLost(self, reason=[Failure instance: Traceback (failure with no frames): <class 'twisted.internet.error.ConnectionDone'>: Connection was closed cleanly.
])
```




### SimpleResponseReceiver.dataReceived
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L141)]

```python
dataReceived(self, data)
```






-------------------

## StringProducer
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L148)]


 *Used for feeding a request body to the tx HTTP client.*



### StringProducer.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L154)]

```python
__init__(self, body)
```








### StringProducer.pauseProducing
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L162)]

```python
pauseProducing(self)
```




### StringProducer.startProducing
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L158)]

```python
startProducing(self, consumer)
```




### StringProducer.stopProducing
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/egi_client/client.py#L165)]

```python
stopProducing(self)
```








