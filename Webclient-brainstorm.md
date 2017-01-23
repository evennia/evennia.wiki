# Ideas for a future webclient gui

*This is a brainstorming whitepage. Add your own comments in a named section below.*

Relates to the activity happening relating to the [Webclient extensions task #614](https://github.com/evennia/evennia/issues/614).

## Griatch Jan 23, 2017

These are my ideas for the functionality of Evennia's webclient in the (possibly distant) future. It assumes the webclient options have been implemented as per [#1172](https://github.com/evennia/evennia/pull/1172).

![Mockup 1][webclient_mockup_1]

The idea of the GUI is based around *panes* (a "window" feels like something that pops open). These are areas of the window of the type you would see from a javascript library like [Split.js](https://nathancahill.github.io/Split.js/). Each pane has a separator with a handle for resizing it.

Each pane has an icon for opening a dropdown menu (see next mockup image). 

Above image could show the default setup; mimicking the traditional telnet mud client setup. There should be at least one input pane (but you could add multiple). The Input pane has the icon for launching the main webclient options window. *Alternatively the options icon could hover transparently in the upper left, "above" all panes*.

The main webclient options window should have an option for hiding all GUI customization icons (the draggable handles of panes and the dropdown menu) for users who does not want to have to worry about changing things accidentally. Devs not wanting to offer players the ability to customize their client GUIs could maybe just set it up the way they want and then turn the gui controls off on the javascript level.

![Mockup 2][webclient_mockup_2]

The dropdown menu allows for splitting each pane horizontally and vertically.

![Mockup 3][webclient_mockup_3]

Each pane is "tagged" with what data will be sent to it. It could accept more than one type of tagged data. Just which tags are available is different for each game (and should be reported by the server). 

For example, the server could send the return of the "look" command as 

```python
    msg("you see ...", {"pane": "look"})
```

If one (or more) of the panes is set to receive "look" data, all such will go there. If *no* pane is assigned to "look", this text will end up in the pane(s) with the "Unassigned" designation. It might be necessary to enforce that at least one window has the "unassigned" designation in order to not lose output without a clear pane target. By contrast the pane tagged with "All" receives all output regardless of if it is also being sent to other panes.

Another thing that came to mind is logging. It might be an idea to tie a given log file to a specific pane (panes?) to limit spam in the log (it might might be one reason for having a pane with the "All" tag, for those wanting to log *everything*). This could also be set in the dropdown menu or in the webclient options window, maybe.

Comments?

[webclient_mockup_1]: https://lh3.googleusercontent.com/u_jV0UPjWmsyYeQ1_28OVFtM7rMwushLHXmb-RuV7Nxe-g-IiWKOoZzH57kduByCAwNe47oJBWmmrHFAwOxxQNs9YUYFB528cPIw10BC3g7fzgd1Gt2_FFxtwuUODAX6RLjTpxU0tMbJ5ZUNvLbMvSZFJUc6yhxKUB6DnsbwW6Udo5rbkMsasmukdnJA5LEhz-7vtHt4E9JWr7uiF9XlEYVGMYUzufgmyQ7OIVuJxFAFRp-4Dc2bHZK1Ed40IByWDAUekfHLoDzQkFPyHBdG6S3ghdwEotBdYrrJPUusDka5U7ietDTFRqSaJOuqePYMDmtoyowjgo3usB1Ta9mi1dH7-5tBhP1YYgHSTl6BsZ9KsNj5wzCQfG_QVZwMVrm9MgtG-bRarenZ01ZqFKsvtjRyF0Xcry77ZcwSm738VHyj_NUfjekAUbnOBvwY6jLfPYrKtjNk6J_haiT2Pohpm6DQ5DQUyluaoORQxwZMI5BWBREbEChfsznKC3o2x1thHLiYxltFAnjc9KzRWu31JHdFnpdn7i2q2wm6t2wq3nnWFv0CUsiE6xuRrKW6DlqIuFryKOfG-NVRK9pG42nYQ_e6_Kn6HIFp1AWxRa0pOSMn1S_a25Uy=w509-h318-no
[webclient_mockup_2]: https://lh3.googleusercontent.com/9s6I2o9aseKIi0GzG3MaSUmRKDgCjyvnt9rsWGX8GdNF-0mw77oPqjUBpx_uAYsljh6wuE8hs2XSk8qwUhvp7mnemdaDxQP5i6B9n8w7HLClqaTEZhce3bYxhKIvxBASAl50LIUJVhvCqWvITPOUuUKNRjemCRueFMqa_bjpydsTCLlc3BdxpEOuX4nkzGi6HLfCcxPNASeT-8WGunLNfFkoMrU1xPvQ13q9Vf6L9q1cw3oKfYxhL7JcwGN2l5SIrH8yPSeEbrSodZzjLzV3iJChGUCiZsi1FZljXGFe23K3Mzu_PTR51eYWoqmhrcA6k3j-crZAzFIwGTTXbwNoOW9FFLmVn0zqMSL7a-S8AoJQOgQqYLL138E-s0YfLft2m1fJIUqOeBg1olzxyIEGPOiLcyGaQgteM12AbQM-AyDuzQ49FpukdZ9wj2rl1yYfanyJ0jJmL74DxNo8qWPcrgzWsZZdbDCu37abSDUb-R4PsFdR41mIOktJqwuXcA_Q0tx5XR3OWsmQvdbAur6Z3FdvF4j_qwcJqdGy3rJTpz_4bbjQ3k4rWVYzY3SeIFJyW-EbVak-mdWOaGsu7XqtcQ5m6e-_byLkrNbLcLVR7AyAwv0y=w513-h321-no
[webclient_mockup_3]: https://lh3.googleusercontent.com/RCRVXo8tJX7CsunyqxwaPXYH5vxgyBcNSTURtE-sH2odG8RWOcA-RgGWczUMcOfQAEWehgib8dhD3rNRPYKDg8LSpy0EzJFj4immr1n7z7bTWKoHh72zmlonQ_ju9EkaYLLQ3-_ZrJYh7dSD7rkwwIIlleEFsfK09jbT9BFdN_foT3Wf8b_2z8mfyhF57DA0zRUvUN1feN4GHAydhX350DUqylHR6SPdjipS6x4LsDkaQ67urEuVH1SeGh55dwm-sTdnKdBffNfEtCj0A63sysxWcFW_95RR2amWgQn4YPnkIB2Y8Z-FC-3vca-BU3dmPBpwKx4Yw4KnQUEa9fkBQ9ErcNgSlDkL4mAv0G4e9IhwCKoIG-JC-gAU36ts8U2vSnq5EfY_x7MFkSCvogTtrivekJhbMqQSqerleB4KDaB-b9ea5CtH4MKyb6ASrcv6tMw-FGVhOYxpCjJHysR2Wf457usZL5PhtVJCcm36hw0Hdm5yG9aqvCSidkpKRRmcUS_Ooy3CKxjTJZegr6wDl5G4XyJCBKznXSnB78bPdIxv3iNmMVFA4JDGXifqx72hcRAAJ7XSzU1J4D73kEXiBXX4W-b9uPoIrgFj25SNl7Ao7QxsPHRw=w513-h321-no