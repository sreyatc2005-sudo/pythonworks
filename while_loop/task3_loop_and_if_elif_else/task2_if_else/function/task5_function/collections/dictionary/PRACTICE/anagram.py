class Anagram:
    def solution(self,w1,w2):
        print(sorted(w1)==sorted(w2))
ang=Anagram()
ang.solution("listen","silent")
ang.solution("hen","chicken")