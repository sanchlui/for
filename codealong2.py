import time

# - - - : row 0
# - - - : row 1
# - - - : row 2

start_time = time.time()
for row in range(3):
    for col in range(3):
        print("-", end=" ")
    print()

end_time = time.time()

execution_time = end_time - start_time
print(f"execution time: {execution_time} seconds")






# row 0
#for col in range(3):
#    print("-", end=" " )

#print()

#row 1
#for col in range(3):
#    print("-", end=" " )

#print()

#row 2
#for col in range(3):
#    print("-", end=" " )

#print()