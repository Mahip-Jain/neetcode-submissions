class Solution:

    def encode(self, strs: List[str]) -> str:
        #some kind of a key maybe, the first 5 numbers represent the split indices or something
        # we know that 0 <= strs.length<100, so there can be up to 100 splits, so that would be 300 characters that would guarantee split indices
        # but then i still need a solution that would work for unlimited input size this is a workaround kind of solution


        # or if the problem is that if i use a "," for the splitter, there can be a comma in the string right, so to avoid conflict just store full string as ascii numbers seperated by, and each array element can be seperated by |
        # so ["ab", "cd"] would be stored as "84,85|86,86", and to convert it back we can do x.split("|") to get the elements and then for each element do e.split(",") and then concatinate and append for the answer.

        encoded = ""
        for s in strs:
            if s == "":
                encoded += "-1,"
            else: 
                for c in s:
                    encoded += str(ord(c)) + ","
            encoded = encoded[:-1] + "|"
        return encoded[:-1]
    def decode(self, s: str) -> List[str]:
        decoded = []
        if s == "":
            return decoded
        elements = s.split("|")
        for e in s.split("|"):
            print("e: ", e)
            small = ""
            for i in e.split(","):
                if i == "-1":
                    decoded.append("")
                    break
                else:
                    small += chr(int(i))
            else:
                decoded.append(small)
        return decoded
