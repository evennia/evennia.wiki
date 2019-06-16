"""
Check index to see if any new wiki pages are missing

"""

import glob

indfilepath = "../sphinx/index.rst"
wikiglob = "../*.md"

count = 0
with open(indfilepath, "r") as indfile:

    index = indfile.read()

    for filname in glob.glob(wikiglob):
        filname = filname[:-3]
        filname = filname[3:]
        if filname not in index:
            count += 1
            print("Wiki page not referenced in index: '{}'".format(filname))

    print("... found {} missing entries (not all may be relevant).".format(count))
