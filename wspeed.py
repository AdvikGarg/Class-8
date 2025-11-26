speed1=float(input('Enter 1st speed: '))
speed2=float(input('Enter 2nd speed: '))
speed3=float(input('Enter 3rd speed: '))

sum=speed1+speed2+speed3
avg=sum/3

if speed1<avg:
    print("speed1 is slower by avg by: ",avg-speed1)
if speed2<avg:
    print("speed2 is slower by avg by: ",avg-speed2)    
if speed3<avg:
    print("speed3 is slower by avg by: ",avg-speed3)    
    