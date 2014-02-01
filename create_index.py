"""
Builds a wiki index by manually parsing all wiki files
"""
import glob


def create_index(outfile):
    index = []
    for filename in glob.glob("*.md"):
        with open(filename) as f:
            # read wiki comment
            if not filename.startswith("_"):
                fname = filename.rstrip(".md")
                name = fname.capitalize().replace("-", " ")
                first_line = f.readline()
                if first_line.startswith("[]"):
                    description = first_line.lstrip("[]")
                else:
                    if filename == outfile:
                        description = "This very index."
                    else:
                        description = "A page about %s." % name
                index.append((name, fname, description))
            f.close()

    # output

    string = """

*This wiki index is automatically generated. Do not modify, your change will be lost.*

= Index A-Z =

"""
    for name, filename, description in sorted(index, key=lambda p:p[0]):
        template = "[%s](%s) - %s"
        print template % (name, filename, description)
        string += "\n" + template % (name, filename, description)

    with open(outfile, "w") as f:
        f.write(string)
    print "... wrote to %s." % outfile

if __name__ == "__main__":
    create_index("Wiki-Index.md")
