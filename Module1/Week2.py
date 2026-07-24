def exercise_1():
    num_list = list(int(x) for x in input("Enter a list of integers separated by spaces: ").split())
    k = int(input("Enter an integer k: "))
    result = []
    temp = []
    if (k > len(num_list)):
        print("k cannot be greater than the length of the list")
        return None
    for i in range(len(num_list)):
        temp.append(num_list[i])
        if (len(temp) == k):
            result.append(max(temp))
            temp.pop(0)
    print("The result is: ", result)
        