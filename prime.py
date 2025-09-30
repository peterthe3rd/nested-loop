start=int(input("Enter the starting number: "))
end=int(input("Enter the ending number: "))     
for number in range(start,end+1):
    if number>1:
        for n in range(2,number) :
            if(number%n)==0:
                break
            else:
                print(number) 
                

