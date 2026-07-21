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