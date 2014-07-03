Workshop Default Game
=====================

**Status Update**:*There does not seem to be any active development on
this by the original initiator (rcaskey). As far as I know there is no
active game code written apart from a Smaug area converter (how
complete?). If anyone is willing to continue with this particular idea,
they are welcome to do so. I will help out but I don’t know anything
about Smaug myself. In the interim I will chalk this one down as being a
stalled project. /Griatch*

Introduction
============

This is(was?) an initiative to create a “base” game system to be shipped
with Evennia in a “contrib” folder. The game is an independent
re-implementation of the basic stuff of the `SMAUG`_ system. No code
from the original will be used, and no licensed content will be included
in the release. For easy testing of content, rcaskey’s SMAUG importer
will be used.

TODO, first prototype
=====================

The first stage serves to establish a prototype implementation -
something that shows the parts hanging together, but with only a subset
of the functionality.

#. Create custom `Objects`_ supporting the SMAUG system:

-  Object->!SmaugObject->!SmaugBeing->!SmaugCharacter,Character
-  Object->!SmaugObject->!SmaugBeing->!SmaugMob-> …
-  Object->!SmaugObject->!SmaugThing-> …

#. Create limited subclasses or attributes on objects

-  Limited classes/races (1-2?)
-  Skills (<lvl 5?) - not too many!

#. Behind-the-scenes SMAUG engine

-  Contest resolution
-  Mobs moving around, “AI”
-  Base combat system

#. Import of small data set, testing.

SMAUG specifics
===============

Code Availability By Lvl
~~~~~~~~~~~~~~~~~~~~~~~~

.. raw:: html

   <table>
     <tr><td>Lvl</td><td>Code Bit</td></tr>
     <tr><td>0</td><td>spell_disenchant_weapon</td></tr>
     <tr><td>1</td><td>spell_cause_light</td></tr>
     <tr><td>1</td><td>do_hide</td></tr>
     <tr><td>1</td><td>spell_ventriloquate</td></tr>
     <tr><td>1</td><td>do_cook</td></tr>
     <tr><td>1</td><td>do_climb</td></tr>
     <tr><td>1</td><td>spell_null</td></tr>
     <tr><td>1</td><td>do_pick</td></tr>
     <tr><td>1</td><td>do_steal</td></tr>
     <tr><td>1</td><td>do_backstab</td></tr>
     <tr><td>1</td><td>spell_smaug</td></tr>
     <tr><td>1</td><td>do_kick</td></tr>
     <tr><td>2</td><td>do_dig</td></tr>
     <tr><td>2</td><td>do_mount</td></tr>
     <tr><td>2</td><td>spell_faerie_fire</td></tr>
     <tr><td>2</td><td>spell_create_food</td></tr>
     <tr><td>2</td><td>spell_create_water</td></tr>
     <tr><td>2</td><td>spell_weaken</td></tr>
     <tr><td>2</td><td>spell_black_hand</td></tr>
     <tr><td>3</td><td>do_scan</td></tr>
     <tr><td>3</td><td>do_search</td></tr>
     <tr><td>3</td><td>do_feed</td></tr>
     <tr><td>3</td><td>spell_chill_touch</td></tr>
     <tr><td>4</td><td>do_rescue</td></tr>
     <tr><td>4</td><td>spell_cure_blindness</td></tr>
     <tr><td>4</td><td>spell_invis</td></tr>
     <tr><td>4</td><td>do_aid</td></tr>
     <tr><td>4</td><td>spell_galvanic_whip</td></tr>
     <tr><td>5</td><td>spell_blindness</td></tr>
     <tr><td>5</td><td>spell_cause_serious</td></tr>
     <tr><td>5</td><td>spell_detect_poison</td></tr>
     <tr><td>5</td><td>spell_burning_hands</td></tr>
     <tr><td>5</td><td>spell_know_alignment</td></tr>
     <tr><td>6</td><td>spell_locate_object</td></tr>
     <tr><td>6</td><td>do_track</td></tr>
     <tr><td>6</td><td>spell_remove_invis</td></tr>
     <tr><td>6</td><td>spell_poison</td></tr>
     <tr><td>7</td><td>spell_earthquake</td></tr>
     <tr><td>7</td><td>spell_shocking_grasp</td></tr>
     <tr><td>8</td><td>spell_teleport</td></tr>
     <tr><td>8</td><td>do_bashdoor</td></tr>
     <tr><td>8</td><td>spell_summon</td></tr>
     <tr><td>8</td><td>spell_cure_poison</td></tr>
     <tr><td>8</td><td>spell_disruption</td></tr>
     <tr><td>9</td><td>spell_bethsaidean_touch</td></tr>
     <tr><td>9</td><td>spell_cause_critical</td></tr>
     <tr><td>9</td><td>spell_lightning_bolt</td></tr>
     <tr><td>10</td><td>spell_identify</td></tr>
     <tr><td>10</td><td>spell_faerie_fog</td></tr>
     <tr><td>10</td><td>spell_control_weather</td></tr>
     <tr><td>10</td><td>spell_dispel_evil</td></tr>
     <tr><td>10</td><td>do_disarm</td></tr>
     <tr><td>11</td><td>spell_colour_spray</td></tr>
     <tr><td>11</td><td>do_bite</td></tr>
     <tr><td>11</td><td>spell_dispel_magic</td></tr>
     <tr><td>11</td><td>do_bloodlet</td></tr>
     <tr><td>12</td><td>spell_sleep</td></tr>
     <tr><td>12</td><td>spell_curse</td></tr>
     <tr><td>12</td><td>spell_call_lightning</td></tr>
     <tr><td>12</td><td>spell_remove_curse</td></tr>
     <tr><td>12</td><td>spell_enchant_weapon</td></tr>
     <tr><td>12</td><td>spell_word_of_recall</td></tr>
     <tr><td>13</td><td>spell_harm</td></tr>
     <tr><td>13</td><td>spell_fireball</td></tr>
     <tr><td>13</td><td>spell_expurgation</td></tr>
     <tr><td>13</td><td>spell_flamestrike</td></tr>
     <tr><td>13</td><td>spell_midas_touch</td></tr>
     <tr><td>13</td><td>spell_energy_drain</td></tr>
     <tr><td>14</td><td>spell_spectral_furor</td></tr>
     <tr><td>14</td><td>spell_charm_person</td></tr>
     <tr><td>15</td><td>spell_remove_trap</td></tr>
     <tr><td>16</td><td>spell_farsight</td></tr>
     <tr><td>16</td><td>do_detrap</td></tr>
     <tr><td>17</td><td>spell_transport</td></tr>
     <tr><td>17</td><td>spell_dream</td></tr>
     <tr><td>18</td><td>spell_sulfurous_spray</td></tr>
     <tr><td>18</td><td>spell_pass_door</td></tr>
     <tr><td>19</td><td>spell_sonic_resonance</td></tr>
     <tr><td>20</td><td>do_gouge</td></tr>
     <tr><td>20</td><td>spell_acid_blast</td></tr>
     <tr><td>21</td><td>spell_portal</td></tr>
     <tr><td>23</td><td>spell_black_fist</td></tr>
     <tr><td>25</td><td>do_punch</td></tr>
     <tr><td>25</td><td>do_circle</td></tr>
     <tr><td>25</td><td>do_brew</td></tr>
     <tr><td>27</td><td>spell_magnetic_thrust</td></tr>
     <tr><td>27</td><td>do_poison_weapon</td></tr>
     <tr><td>28</td><td>spell_scorching_surge</td></tr>
     <tr><td>30</td><td>do_scribe</td></tr>
     <tr><td>30</td><td>do_bash</td></tr>
     <tr><td>30</td><td>spell_astral_walk</td></tr>
     <tr><td>31</td><td>do_mistwalk</td></tr>
     <tr><td>32</td><td>spell_ethereal_fist</td></tr>
     <tr><td>32</td><td>spell_knock</td></tr>
     <tr><td>33</td><td>spell_recharge</td></tr>
     <tr><td>34</td><td>spell_caustic_fount</td></tr>
     <tr><td>35</td><td>spell_sacral_divinity</td></tr>
     <tr><td>35</td><td>spell_plant_pass</td></tr>
     <tr><td>37</td><td>spell_hand_of_chaos</td></tr>
     <tr><td>37</td><td>spell_acetum_primus</td></tr>
     <tr><td>39</td><td>spell_solar_flight</td></tr>
     <tr><td>41</td><td>do_broach</td></tr>
     <tr><td>41</td><td>spell_frost_breath</td></tr>
     <tr><td>42</td><td>spell_helical_flow</td></tr>
     <tr><td>42</td><td>spell_animate_dead</td></tr>
     <tr><td>42</td><td>spell_lightning_breath</td></tr>
     <tr><td>43</td><td>spell_acid_breath</td></tr>
     <tr><td>44</td><td>spell_fire_breath</td></tr>
     <tr><td>45</td><td>spell_gas_breath</td></tr>
     <tr><td>46</td><td>spell_spiral_blast</td></tr>
     <tr><td>46</td><td>spell_black_lightning</td></tr>
     <tr><td>48</td><td>do_stun</td></tr>
     <tr><td>48</td><td>spell_quantum_spike</td></tr>
     <tr><td>50</td><td>do_hitall</td></tr>
     <tr><td>51</td><td>spell_possess</td></tr>
     <tr><td>51</td><td>spell_change_sex</td></tr>
     <tr><td>51</td><td>spell_gate</td></tr>
     <tr><td>51</td><td>do_slice</td></tr>
     <tr><td>51</td><td>spell_polymorph</td></tr>
     <tr><td>51</td><td>do_berserk</td></tr>
   </table>

( + the affects they apply float, sneak, hide, detect invisibility,
detect magic, detect evil, invisibility)

.. _SMAUG: http://www.smaug.org
.. _Objects: TypeClasses
