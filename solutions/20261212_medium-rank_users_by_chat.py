
from typing import List
def rankMentions(messages: List[str]) -> List[List[str]]:
    ID_CHARS = "abcdefghijklmnopqrstuvwxyz0123456789_"
    count = {}
    for msg in messages:
        userset = set()
        for piece in msg.split("@")[1:]:
            end = 0
            while end < len(piece) and (piece[end] in ID_CHARS or piece[end] == ","):
                end += 1
            for name in piece[:end].split(","):
                if name == "":
                    break
                userset.add(name)
        for name in userset:
            count[name] = count.get(name, 0) + 1
            
    ordered = sorted(count.items(), key=lambda x: (-x[1], x[0]))
    return [[k, str(v)] for k, v in ordered]



def test_rankMentions():
    assert rankMentions(["@ann,bob", "@ hi", "@ann, bob", "@u2,", "ok@sam."]) == \
    [["ann", "2"], ["bob", "1"], ["sam", "1"], ["u2", "1"]]
    assert rankMentions(["@u2 @u10 hey @u2", "@u10,u2,u10!", "@Max @max_1 and @@lee"]) == \
        [["u10", "2"], ["u2", "2"], ["lee", "1"], ["max_1", "1"]]
    assert rankMentions(["@a,b,,c @c", "x@b,_d. @A,b"]) == \
        [["b", "2"], ["_d", "1"], ["a", "1"], ["c", "1"]]

    # ---------- Nobody mentioned -> empty list ----------
    assert rankMentions(["hello there"]) == []
    assert rankMentions(["@", "@@", "@,a", "a@ b"]) == []          # @ at the end, @ followed by @ / comma / space
    assert rankMentions(["@Bob,amy"]) == []                          # @B is not a mention, so ,amy is plain text

    # ---------- Where an id stops ----------
    assert rankMentions(["@abC"]) == [["ab", "1"]]                   # uppercase letter ends the id
    assert rankMentions(["email me at x@y.com"]) == [["y", "1"]]     # @ inside a word; period ends the id
    assert rankMentions(["@z!", "@y?", "@x.", "@w,"]) == \
        [["w", "1"], ["x", "1"], ["y", "1"], ["z", "1"]]             # every punctuation mark ends an id

    # ---------- Ids made of digits / underscores only ----------
    assert rankMentions(["@123 @_ @__"]) == [["123", "1"], ["_", "1"], ["__", "1"]]
    assert rankMentions(["@9,_,a"]) == [["9", "1"], ["_", "1"], ["a", "1"]]

    # ---------- Comma lists ----------
    assert rankMentions(["@a1,b2,c3,d4,e5"]) == \
        [["a1", "1"], ["b2", "1"], ["c3", "1"], ["d4", "1"], ["e5", "1"]]
    assert rankMentions(["@amy,Bob,cat"]) == [["amy", "1"]]          # uppercase after a comma ends the list
    assert rankMentions(["@a,@b"]) == [["a", "1"], ["b", "1"]]       # list ends at ",@" but the @ starts a new mention
    assert rankMentions(["@a,b@c"]) == [["a", "1"], ["b", "1"], ["c", "1"]]

    # ---------- One message counts a user at most once ----------
    assert rankMentions(["@a,a,a @a"]) == [["a", "1"]]

    # ---------- Ordering: by count (high first), then id in character-code order ----------
    assert rankMentions(["@a", "@b", "@c", "@b", "@c", "@c"]) == [["c", "3"], ["b", "2"], ["a", "1"]]
    assert rankMentions(["@ab", "@abc", "@abc"]) == [["abc", "2"], ["ab", "1"]]   # count beats id order
    assert rankMentions(["@ab @abc"]) == [["ab", "1"], ["abc", "1"]]              # shorter prefix comes first
    assert rankMentions(["@zz", "@z_", "@z9", "@z"]) == \
        [["z", "1"], ["z9", "1"], ["z_", "1"], ["zz", "1"]]     