mean1=float(input('Enter wrong mean: '))
wrongno=float(input('Enter wrong no.: '))
correctno=float(input('Enter correct no.: '))
total=float(input('Enter total terms.: '))

sum1=mean1*total
print("Incorrect sum is: ", sum1)

sum2=sum1-(wrongno)+correctno
print('Correct sum is: ', sum2)

mean2=sum2/total
print('The correct mean is: ', mean2)