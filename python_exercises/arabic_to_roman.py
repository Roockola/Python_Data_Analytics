def to_roman(num):
    # Raise Error if num is not between 1 and 3999

    if not 1 <= num <= 3999:
        raise ValueError("Input must be an integer between 1 and 3999")

    # Create array of tuples of corresponding roman-arabic numbers
    # Important to order them from largest to smalest
    # Every single-letter number(except for I) has a younger brother,obtained by subtraction. Like 1000-100, 10-1 etc...

    num_correspondence = [
        (1000, 'M'),
        (900, 'CM'),
        (500, 'D'),
        (400, 'CD'),
        (100, 'C'),
        (90, 'XC'),
        (50, 'L'),
        (40, 'XL'),
        (10, 'X'),
        (9, 'IX'),
        (5, 'V'),   
        (4, 'IV'),
        (1, 'I')
    ]

    #Everything we need is for every item in num_correspondence to divmod and update num
    
    romans = list()
    for arabic, roman in num_correspondence:
        count_roman, num = divmod(num, arabic)
        romans.append(roman * count_roman)

    return ''.join(romans)

print(to_roman(555))
# DLV

print(to_roman(2026))
# MMXXVI

print(to_roman(3999))
# MMMCMXCIX