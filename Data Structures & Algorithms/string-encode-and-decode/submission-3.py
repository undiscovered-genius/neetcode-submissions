class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return '0'
        if strs == ['']:
            return ''
        for i in range(len(strs)):
            if strs[i] == '':
                strs[i] = ' '
            else:
                strs[i] = "_".join(str(ord(x)) for x in strs[i])
        return '|'.join(strs)

    def decode(self, s: str) -> List[str]:
        if s == '0':
            return []
        if s == '':
            return ['']
        
        strs = s.split('|')
        # print(s,strs,len(strs))
        for i in range(len(strs)):
            # print('t',strs[i],'t')
            if strs[i] == ' ':
                strs[i] = strs[i].strip()
                # print('tt',strs[i],'t')
            else:
            # 
                strs[i] = "".join(chr(int(x)) for x in strs[i].split('_'))
        return strs