Evennia uses [Travis CI](http://travis-ci.org/) to check that it's building successfully after every commit to its Github repository (you can see the 'build: passing' badge [in the Readme file](https://github.com/evennia/evennia)). If your game is open source on Github you also can use Travis for free. See [the Travis docs](http://docs.travis-ci.com/user/getting-started/) for how to get started. You basically need to add and commit a config file named `.travis.yml` (note the initial period `.`) to the root of your game directory. Here is an example `.travis.yml` file that you would include with your game repository:

``` yaml
language: python
python:
  - "2.7"
install:
  - git clone https://github.com/evennia/evennia.git
  - cd evennia
  - pip install -e .
  - cd $TRAVIS_BUILD_DIR
script:
  - evennia migrate
  - evennia test evennia
  - evennia test
```