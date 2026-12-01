# Exception Handling & Assertions

# try: Contains risky code that may raise an exception.
# except: Handles the exception (e.g., ValueError, ZeroDivisionError).
# else: Executes only if no exception occurs in try.
# finally: Always executes, whether an exception occurs or not (e.g., closing files or database connections).


try: 
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    res = a / b

except ZeroDivisionError:
    print("Error: Cant not devide by zero!")
except ValueError:
    print("Error: Enter a valid integer!")
except Exception as e:          # Baaki koi bhi unknown error
    print("Unexpected Error: ", e)
else:
    print("Result: ",res)
finally:
    print("Execution Complete!")