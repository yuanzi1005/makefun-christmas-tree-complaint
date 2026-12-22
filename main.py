# Entry for "One Line: The Christmas Tree's
# Complaint on Christmas Morning" on make.fun.
#
# The brief asks for one line, at most 200
# characters, spoken by the Christmas tree itself
# on Christmas morning: its complaint after weeks
# of holding up ornaments, lights and a star while
# everyone else slept.
#
# The line stacks three specific grievances in the
# tree's own tired voice: the crooked star it has
# held since December 1st, the cat that climbed it
# twice, and the water bowl nobody refilled. It
# stays calm and concrete, then turns at the very
# end: the kids wake it at 6 a.m. to watch gifts
# being opened for everyone except the tree.
#
# That last turn is the joke, so nothing after it
# explains or softens it. The whole line is one
# sentence a tired tree would actually say, with
# the star, the cat and the dry bowl doing the
# scene-setting instead of generic holiday words.
# Revised once: kept within 200 characters.
import os

ENTRY = (
    "I've held your crooked star since December 1st, "
    "the cat's climbed me twice, and nobody refilled "
    "my water — but sure, wake me at 6 a.m. to watch "
    "you open gifts for everyone except me."
)


def emit() -> None:
    """Write the entry where the harness looks, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
