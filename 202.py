class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        dict1={}
        k=str(n)
        t=0
        # j=int(new)
        
        # for i in range(len(k)):
        #         j=int(k[i])
        #         t+=j*j

        #         print(type(t),t)
        # tem=str(t)
        # k=tem
        # print(type(k),k)

        while len(k)>1:
            sum1=0
            
            for i in range(len(k)):
                j=int(k[i])
                

                sum1+=j*j
            temp=str(sum1)
            k=temp
        if int(k)==1 or int(k)==7:
            return True
        else:
            return False  

            