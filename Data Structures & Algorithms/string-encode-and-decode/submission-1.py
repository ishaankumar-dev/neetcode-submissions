class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for i in strs:
            l = len(i)
            encoded+=str(l)
            encoded+="#"
            encoded += i
        return encoded
    def decode(self,encoded):
        output = []
        i=0
        while i<len(encoded):
            j=i
            while encoded[j]!="#":
                j+=1
            length = int(encoded[i:j])
            output.append(encoded[j+1:length+j+1])
            i=j+1+length
        return output

        
