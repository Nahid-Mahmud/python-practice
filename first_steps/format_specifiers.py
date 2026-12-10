# format specifiers = {value:flags} format a value based on what flags are inserted

price1 = 3.14159
price2 = -987.65
price3 = 12.34
large_num = 1000000.5

# .(number)f = round to that many decimal places (fixed point)
print(f"Price 1 (2 decimals): {price1:.2f}")
print(f"Price 2 (1 decimal):  {price2:.1f}")

# :(number) = allocate that many spaces
print(f"Allocate 10 spaces:   '{price3:10}'")

# :0(number) = allocate and zero pad that many spaces (e.g. :03 or :010)
print(f"Zero-pad 3 spaces:    '{7:03}'")
print(f"Zero-pad 10 spaces:   '{price3:010}'")

# :< = left justify
print(f"Left justify:         '{price3:<10}'")

# :> = right justify
print(f"Right justify:        '{price3:>10}'")

# :^ = center align
print(f"Center align:         '{price3:^10}'")

# :+ = use a plus sign to indicate positive value
print(f"Plus sign (+):        {price1:+}")
print(f"Plus sign (neg):      {price2:+}")

# := = place sign to leftmost position
print(f"Sign leftmost:        '{price2:=10}'")

# :  = insert a space before positive numbers (aligns with negative numbers)
print(f"Space before pos:     '{price1: }'")
print(f"Space before neg:     '{price2: }'")

# :, = comma separator (thousands separator)
print(f"Comma separator:      {large_num:,}")

# Combining multiple flags: e.g. plus sign + comma separator + 2 decimal places
print(f"Combined (+,.2f):     {large_num:+,.2f}")
print(f"Combined (010.2f):    {price3:010.2f}")
