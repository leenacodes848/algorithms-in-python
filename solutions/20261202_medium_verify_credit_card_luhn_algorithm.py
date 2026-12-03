def verifyCreditCard(ccnum: str):
    # designed to catch common input errors
    # double every other digit and then sum up all the digits

    carray = []

    for n in ccnum:
        if n == ' ':
            continue
        carray.append(int(n))

    finalsum = 0

    for i in range(0, len(carray)):
        if i % 2 == 0:
            doubledval = carray[i]*2
            if doubledval > 9:
                finalsum += 1
                finalsum += doubledval - 10
            else:
                finalsum += doubledval
        else:
            finalsum += carray[i]

    checksumval = finalsum % 10
    return checksumval == 0


def test_verfiyCreditCard():
    assert verifyCreditCard("4539 1488 0343 6467") == True
    assert verifyCreditCard("6011 1111 1111 1117") == True
    assert verifyCreditCard("1234 5678 9012 3456") == False
    print("All tests passed.")