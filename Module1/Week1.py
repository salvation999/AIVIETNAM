import math
import random

def exercise1(tp, fp, fn):
    '''
    Calculate the precision, recall, and F1 score based on the tp, fp, and fn values.
    tp is the number of true positives, fp is the number of false positives, and fn is the number of false negatives.
    '''
    if (type(tp) is not int):
        if (type(fp) is not int):
            if (type(fn) is not int):
                raise TypeError("tp, fp, and fn must be integers")
            else:
                raise TypeError("tp and fp must be integers")
        else:
            if (type(fn) is not int):
                raise TypeError("tp and fn must be integers")
            else:
                raise TypeError("tp must be an integer")
    else:
        if (type(fp) is not int):
            if (type(fn) is not int):
                raise TypeError("fp and fn must be integers")
            else:
                raise TypeError("fp must be an integer")
        else:
            if (type(fn) is not int):
                raise TypeError("fn must be an integer")
    if (tp < 0):
        if (fp < 0):
            if (fn < 0):
                raise ValueError("tp, fp, and fn must be non-negative")
            else:
                raise ValueError("tp and fp must be non-negative")
        else:
            if (fn < 0):
                raise ValueError("tp and fn must be non-negative")
            else:
                raise ValueError("tp must be non-negative")
    else:
        if (fp < 0):
            if (fn < 0):
                raise ValueError("fp and fn must be non-negative")
                return None
            else:
                raise ValueError("fp must be non-negative")
                return None
        else:
            if (fn < 0):
                raise ValueError("fn must be non-negative")
                return None
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    f1_score = 2 * (precision * recall) / (precision + recall)
    print("Precision: ", precision)
    print("Recall: ", recall)
    print("F1 Score: ", f1_score)
    return None

def is_number(n):
    try:
        float(n)
    except ValueError:
        return False
    return True

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def relu(x):
    if (x < 0):
        return 0
    else:
        return x
    
def elu(x, alpha = 0.01):
    if (x < 0):
        return alpha * (math.exp(x) - 1)
    else:
        return x

def exercise2():
    '''
    This function to calculate sigmoid function or ReLU function or ELU function based on the user input.
    The user can choose which function to calculate by entering the name of the function as a string.
    The function will then prompt the user to enter the input value for the chosen function and will return the output value.
    '''
    x = input("Input x: ")
    if (is_number(x) == False):
        raise ValueError("x must be a number")
    else:
        x = float(x)
    function = input("Input activation Function (sigmoid|relu|elu): ")
    if (function == "sigmoid"):
        print("Sigmoid: f(",x,") = ", sigmoid(x), sep="")
    elif (function == "relu"):
        print("ReLU: f(", x,") = ", relu(x), sep="")
    elif (function == "elu"):
        print("ELU: f(", x,") = ", elu(x), sep="")
    else:
        raise ValueError(function + " is not supported.")
    
def MAE(n):
    sum = 0
    for i in range(n):
        predicted = random.uniform(0, 10)
        target = random.uniform(0, 10)
        loss = abs(target - predicted)
        print("loss name: MAE, sample: ", i, ", pred: ", predicted, ", target: ",target, ", loss: ", loss, sep="")
        sum += loss
    print("final MAE: ", sum/n, sep="")

def MSE(n):
    sum = 0
    for i in range(n):
        predicted = random.uniform(0, 10)
        target = random.uniform(0, 10)
        loss = (target - predicted) ** 2
        print("loss name: MSE, sample: ", i, ", pred: ", predicted, ", target: ",target, ", loss: ", loss, sep="")
        sum += loss
    print("final MSE: ", sum/n, sep="")

def RMSE(n):
    sum = 0
    for i in range(n):
        predicted = random.uniform(0, 10)
        target = random.uniform(0, 10)
        loss = (target - predicted) ** 2
        print("loss name: RMSE, sample: ", i, ", pred: ", predicted, ", target: ",target, ", loss: ", loss, sep="")
        sum += loss
    print("final RMSE: ", math.sqrt(sum/n), sep="")

def exercise3():
    '''
    This function to calculate MAE or MSE or RMSE based on the user input.
    The user can choose which function to calculate by entering the name of the function as a string.
    The function will then prompt the user to enter the number of samples to generate and will return the output value.
    '''
    n = input("Input n: ")
    if (n.isnumeric() == False):
        raise ValueError("n must be a positive integer")
    n = int(n)
    function = input("Input loss name: ")
    if (function == "MAE"):
        MAE(n)
    elif (function == "MSE"):
        MSE(n)
    elif (function == "RMSE"):
        RMSE(n)
    else:
        raise ValueError(function + " is not supported.")
    
def sin(x, n):
    sum = 0
    for i in range(n):
        sum += ((-1) ** i) * (x ** (2 * i + 1)) / math.factorial(2 * i + 1)
    return sum

def cos(x, n):
    sum = 0
    for i in range(n):
        sum += ((-1) ** i) * (x ** (2 * i)) / math.factorial(2 * i)
    return sum

def sinh(x, n):
    sum = 0
    for i in range(n):
        sum += (x ** (2 * i + 1)) / math.factorial(2 * i + 1)
    return sum

def cosh(x, n):
    sum = 0
    for i in range(n):
        sum += (x ** (2 * i)) / math.factorial(2 * i)
    return sum

def md_nre_single(y, y_hat, n, p):
    if (y < 0 or y_hat < 0):
        raise ValueError("y and y_hat must be non-negative")
    return (y ** (1/n) - y_hat ** (1/n)) ** p