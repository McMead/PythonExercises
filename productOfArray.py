# write a function called productOfArray which takes in an array of numbers and returns the product of them all.
def product_of_array(arr):
    if not arr:
        return 1
    return arr[0] * product_of_array(arr[1:])


def product_of_array_test():
    try:
        values = [1, 2, 3, 4]
        assert(product_of_array(values) == 24)
        assert(values == [1, 2, 3, 4])
        assert(product_of_array([1, 2, 3, 4, 5]) == 120)
        assert(product_of_array([1, 2, 3]) == 6)
        assert(product_of_array([1, 2, 3, 10]) == 60)
        assert(product_of_array([]) == 1)
        assert(product_of_array([1]) == 1)
        print("Test Passed")
    except AssertionError:
        print("Test Failed")


product_of_array_test()
