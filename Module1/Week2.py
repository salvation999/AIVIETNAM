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

def exercise_2(s):
    result = {}
    for i in s:
        if i not in result:
            result[i] = 1;
        else:
            result[i] += 1;
    result = dict(sorted(result.items(), key = lambda item: (item[1], item[0])))
    print(result)

def exercise_3(file_path):
    result = {}
    with open(file_path, 'r') as f:
        for line in f:
            words = line.split()
            for word in words:
                if word not in result:
                    result[word] = 1
                else:
                    result[word] += 1
    result = dict(sorted(result.items(), key = lambda item: (item[1], item[0])))
    print(result)

def exercise_4(str1, str2):
    array = []
    for i in range(len(str2)+1):
        array.append([None] * (len(str1) + 1))
    for i in range(len(str1)+1):
        array[0][i] = i
    for i in range(len(str2)+1):
        array[i][0] = i
    for i in range(1, len(str2)+1):
        for j in range(1, len(str1)+1):
            if array[i][j] is None:
                if str1[j-1] == str2[i-1]:
                    array[i][j] = min(array[i-1][j] + 1, array[i][j-1] + 1, array[i-1][j-1])
                else:
                    array[i][j] = min(array[i-1][j] + 1, array[i][j-1] + 1, array[i-1][j-1] + 1)
    print("The Levenshtein distance is: ", array[len(str2)][len(str1)])