class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded_string = "".join(f"{len(s)}#{s}"for s in strs)
        return encoded_string


    def decode(self, s: str) -> List[str]:

        decoded_strs=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            lenght_word = int(s[i:j])
            word = s[j+1:j+1+lenght_word]
            decoded_strs.append(word)
            i=j+1+lenght_word

        return decoded_strs
