class permutation:
    def permutation(self,string,combination="",result=[]):
        if result is None:
            result = []
        if len(string) ==0 :
            result.append(combination)
        for i in range(len(string)):
            new_combination = combination + string[i]
            new_string = string[0:i] + string[i+1:]
            self.permutation(new_string,new_combination,result)
        return result

if __name__ == "__main__":
    string = "abc"
    p = permutation()
    print(p.permutation(string)) #['abc', 'acb', 'bac', 'bca', 'cab', 'cba']