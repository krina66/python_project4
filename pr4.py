print(" Welcome To The Data Analyzer And Transformer Program")
data = []
while True:
        print("\nMain Menu:")
        print("1.Input Data")
        print("2.Display Data Summary ")
        print("3.Calculate Factorial")
        print("4.Filter Data By Threshold")
        print("5.Short Data")
        print("6.Display Dataset Statistics")
        print("7.Exit Program")

        choice = input("Enter Your Choice:")
        
        if choice == "1":
         data = input("Enter Data For 1D array:")
         array = [int(i)for i in data.split()]
         print("Data has been stored successfully!")
         "return array"


        elif choice == "2":
          print("\nData Summary:")
          print(f"Total elements:{len(data)}")
          print(f"Minimum value:{min(data)}")
          print(f"Maximum value:{max(data)}")
          print(f"Sum of all values:{round(sum(data)/len(data),2)}")
          print(f"Average value:")
          
        elif choice == "3":
             from math import factorial
             n = int(input("Enter a number to calculate its factorial:"))
             if n == 0 or n == 1:
                 'return 1'
             else:
                 'return n*factorial(n-1)'
                 print(f" factorial of {n} is :{factorial(n)}")
        
        elif choice == "4":
             data = [int(i)for i in input("Enter Data for 1D array:").split()]
             threshold = int(input("Enter a threshold value to ilter out data below this value:"))
             filtered = list(filter(lambda x:x >= threshold,data))
             print(f"Filtered Data(values>={threshold}):{filtered}")
             
        elif choice == "5":
            print("Choose sorting option:\n1.Ascending\n2.Descending")
            choice = input("Enter Your Choice:")
           
            if choice == "1":
                 sorted_data = sorted(data)
                 print(f"Sorted Data in Ascending Order:\n{sorted_data}\n")
            elif choice == "2":
                sorted_data = sorted(data,reverse=True)
                print(f"Sorted Data in Descending Order:\n{sorted_data}\n")
            else:
                print("invailid choice,\n")
                
        elif choice == "6":
            min_val = min(data)
            max_val = max(data)
            total = sum(data)
            avg = round(total/len(data),2)
            print(f"Dataset Statistics")
            print(f"Minimum value:{min_val}")
            print(f"Maximum value:{max_val}")
            print(f"Sum of all values:{total}")
            print(f"Average value:{avg}")
         
        elif choice == "7":
              print('Thank you for using the Data Analyzer and Transformer program. Goodbye!') 
              break
'''
Welcome To The Data Analyzer And Transformer Program

Main Menu:
1.Input Data
2.Display Data Summary 
3.Calculate Factorial
4.Filter Data By Threshold
5.Short Data
6.Display Dataset Statistics
7.Exit Program
Enter Your Choice:1
Enter Data For 1D array:12  34 56 78 43 21 90
Data has been stored successfully!

Main Menu:
1.Input Data
2.Display Data Summary 
3.Calculate Factorial
4.Filter Data By Threshold
5.Short Data
6.Display Dataset Statistics
7.Exit Program
Enter Your Choice:3
Enter a number to calculate its factorial:7
 factorial of 7 is :5040

Main Menu:
1.Input Data
2.Display Data Summary 
3.Calculate Factorial
4.Filter Data By Threshold
5.Short Data
6.Display Dataset Statistics
7.Exit Program
Enter Your Choice:4
Enter Data for 1D array:34 12 56 78 43 21 90
Enter a threshold value to ilter out data below this value:50
Filtered Data(values>=50):[56, 78, 90]

Main Menu:
1.Input Data
2.Display Data Summary 
3.Calculate Factorial
4.Filter Data By Threshold
5.Short Data
6.Display Dataset Statistics
7.Exit Program
Enter Your Choice:5
Choose sorting option:
1.Ascending
2.Descending
Enter Your Choice:1
Sorted Data in Ascending Order:
[12, 21, 34, 43, 56, 78, 90]


Main Menu:
1.Input Data
2.Display Data Summary 
3.Calculate Factorial
4.Filter Data By Threshold
5.Short Data
6.Display Dataset Statistics
7.Exit Program
Enter Your Choice:6
Dataset Statistics
Minimum value:12
Maximum value:90
Sum of all values:334
Average value:47.71

Main Menu:
1.Input Data
2.Display Data Summary 
3.Calculate Factorial
4.Filter Data By Threshold
5.Short Data
6.Display Dataset Statistics
7.Exit Program
Enter Your Choice:7

Thank you for using the Data Analyzer and Transformer program. Goodbye!
'''


                 
