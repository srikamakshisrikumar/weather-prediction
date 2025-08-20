weather=(1,0,1,0,0,0,1,1,0,1,1,1,0,1)
print(len(weather))
sunny=0
rainy=1
for i in range(1, 14):
    if weather[i]==0:
        rainy=rainy+1
    else:
        sunny=sunny+1
if sunny>rainy:
            print("the place has good and sunny weather")
else:
            print("the place has rainy weather")