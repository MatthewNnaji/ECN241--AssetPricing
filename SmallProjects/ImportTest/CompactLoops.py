#Teacher's code - how to massively compact for loops!!!!


def present_value(cashflows, r):
    PV = 0
    for t in range(len(cashflows)):
        PV += cashflows[t] / (1 + r) ** (t + 1)
    return PV

#this function works -> takes in a set of cashflows, and discounts each one (assuming payments start in the following year) -> then sums all the CFs


def price_coupon_bond(face, coupon_rate, y, T):
    c = face * coupon_rate
    cashflows = [c] * (T - 1) + [c + face] #this is the shorthand here - VERY IMPORTANT!!
    #the line [c]*A is saying create a list with c repeated A times; then the plus is saying have the last term then be whatever's specified
    #so for example T=3, so [c,c,c] then with the plus term, in the end we effectively do cashflows.append(c+face)
    return present_value(cashflows, y)

#this can be seen as a specific kind of PV formula; generates a unique cashflow string but we still use the same PV formula (this will never change for finance)


print(price_coupon_bond(1000, 0.06, 0.05, 5))