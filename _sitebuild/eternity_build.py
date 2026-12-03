# The Story of Eternity: illustrated, interactive Bible timeline at /story-of-eternity/ (art in SITE/story-of-eternity/art, data regenerated each build)
import subprocess as _sp_e
_sp_e.run(["python3", f"{SB}/eternity_proto.py", f"{SITE}/story-of-eternity"], check=True)
urls.append("/story-of-eternity/")
EXPLORE_MORE += [("/story-of-eternity/", "scroll", "The Story of Eternity", "The whole Bible story as an illustrated journey")]
