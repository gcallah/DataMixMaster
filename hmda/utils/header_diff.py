lar_header = open("lars_headers.csv")
standard_header = open("standard_headers.csv")
    
std_hdrs = standard_header.readline().rstrip('\n').split(',')
lar_hdrs = lar_header.readline().rstrip('\n').split(',')
    

def lar_header_diff():
    headers = []
    for header in std_hdrs:
        if header not in lar_hdrs:
            headers.append(header)
    return headers


def full_headers():
    l_c = 0
    for header in lar_hdrs:
        l_c += 1
    print('The number of lar_hdrs is: ' + str(l_c))
    
    s_c = 0
    for header in std_hdrs:
        s_c += 1
    print('The number of std_hdrs is: ' + str(s_c))
    print('The difference should be: ' + str(s_c - l_c))
    
    print('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-')
    
    l_diff = lar_header_diff()
    print('The headers not in lar_hdrs that are in std_hdrs found are:')
    print(l_diff)
    print('The number of headers not included in the lar data is: ' + str(len(l_diff)))

    print('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-')
    
    print('The headers not in std_hdrs that are in lar_hdrs found are:')
    count = 0
    for header in lar_hdrs:
        if header not in std_hdrs:
            count += 1
            print(header)
    
    
    print('The number of headers not included in the std data is: ' + str(count))

def main():
    full_headers()


if __name__ == '__main__':
    main()
