
from typing import List
def drawChatWindow(messages: List[List[str]], width: int, userWidth: int) -> List[str]:

    # # solution 1
    # def wrapText(message, userWidth):
    #     lines = []
    #     current = ""
    #     for word in message.split(" "):
    #         if current == "":
    #             current = word
    #         elif len(current) + 1 + len(word) <= userWidth:
    #             current += " " + word
    #         else:
    #             lines.append(current)
    #             current = word
    #     lines.append(current)
    #     return lines

    # border = "+" + "*" * width + "+"
    # res = [border] # array of string

    # for user, text in messages:

    #     for line in wrapText(text, userWidth):
    #         padding = " " * (width - len(line))
    #         if user == "1":
    #             #right alight
    #             res.append("|" + line + padding + "|")

    #         if user == "2":
    #             # left align
    #             res.append("|" + padding + line + "|")

    # res.append(border)
    # return res

    # solution 2
    res = []
    border = "+" + "*" * width + "+"
    res.append(border)

    def wrapText(text, userWidth):
        lines = []
        curr = ""
        for word in text.split(" "):
            if curr == "":
                curr = word
            elif len(curr) + 1 + len(word) <= userWidth:
                curr += " " + word
            else:
                lines.append(curr)
                curr = word
        lines.append(curr)
        return lines

    for user, text in messages: # each chat that can be multiple lines
        for row in wrapText(text, userWidth): # array of lines bucket for width
            if user == "1":
                res.append("|" + row.ljust(width) + "|")
            if user == "2":
                res.append("|" + row.rjust(width) + "|")
    
    res.append(border)
    return res


def test_drawChatWindow():

    assert drawChatWindow(
        [["1", "hello how r u"], ["2", "good ty"], ["2", "u"], ["1", "me too bro"]], 15, 5
    ) == ["+***************+", "|hello          |", "|how r          |", "|u              |",
        "|           good|", "|             ty|", "|              u|",
        "|me             |", "|too            |", "|bro            |", "+***************+"]

    assert drawChatWindow([["2", "see you at ten"], ["2", "ok"]], 8, 6) == \
        ["+********+", "|     see|", "|  you at|", "|     ten|", "|      ok|", "+********+"]

    assert drawChatWindow([["1", "go now ok"], ["2", "sure thing"], ["1", "bye"]], 6, 6) == \
        ["+******+", "|go now|", "|ok    |", "|  sure|", "| thing|", "|bye   |", "+******+"]

    # ---------- Smallest cases ----------
    assert drawChatWindow([["2", "a"]], 1, 1) == ["+*+", "|a|", "+*+"]          # width 1
    assert drawChatWindow([["1", "hi"]], 2, 2) == ["+**+", "|hi|", "+**+"]       # word fills row exactly, no padding

    # ---------- userWidth = 1: every word on its own row ----------
    assert drawChatWindow([["1", "a b c"]], 3, 1) == ["+***+", "|a  |", "|b  |", "|c  |", "+***+"]

    # ---------- Exact fits: the space between words counts ----------
    assert drawChatWindow([["1", "a b c"]], 5, 5) == ["+*****+", "|a b c|", "+*****+"]       # 5 chars fits in 5
    assert drawChatWindow([["1", "ab cd"]], 5, 4) == ["+*****+", "|ab   |", "|cd   |", "+*****+"]  # "ab cd" is 5, not 4
    assert drawChatWindow([["1", "ab cd"]], 5, 5) == ["+*****+", "|ab cd|", "+*****+"]
    assert drawChatWindow([["2", "abc de f gh"]], 9, 6) == ["+*********+", "|   abc de|", "|     f gh|", "+*********+"]

    # ---------- Several words per row, right-aligned ----------
    assert drawChatWindow([["2", "a b c d"]], 5, 3) == ["+*****+", "|  a b|", "|  c d|", "+*****+"]

    # ---------- A long word forces the next ones down ----------
    assert drawChatWindow([["1", "abcd ef gh"]], 7, 4) == \
        ["+*******+", "|abcd   |", "|ef     |", "|gh     |", "+*******+"]

    # ---------- userWidth smaller than width: padding still goes to full width ----------
    assert drawChatWindow([["1", "aa bb cc dd"]], 10, 5) == \
        ["+**********+", "|aa bb     |", "|cc dd     |", "+**********+"]

    # ---------- Same sender twice: second message still starts a new row ----------
    assert drawChatWindow([["1", "one"], ["1", "two"]], 5, 5) == ["+*****+", "|one  |", "|two  |", "+*****+"]

    # ---------- Alternating senders ----------
    assert drawChatWindow([["2", "x"], ["1", "y"], ["2", "z"]], 3, 1) == \
        ["+***+", "|  x|", "|y  |", "|  z|", "+***+"]