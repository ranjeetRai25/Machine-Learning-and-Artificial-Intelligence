# Q.Ask the user for: Principal(P), Rate(R), Time(T). convert all to floatand compute simple interset

P = int(input("enter the Principal: "))
R = int(input("ente the rate: "))
T = int(input("enter the Time in year: "))

#Simple Interest

SI = float(P*R*T)*100

print("Simple interest: ", SI)