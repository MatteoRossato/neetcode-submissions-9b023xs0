class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #dict senza iniziallizazione
        
        for s in strs: #passo ogni parola 
            count = [0] * 26 #vettore alfabetico
            for c in s: #passo lettera di ogni parola
                count[ord(c) - ord('a')] += 1 #aggiungo il valore del c
            res[tuple(count)].append(s) #uso tupla come chiave con determinato valore
        return list(res.values()) #ritorno la lista dei valori 

        