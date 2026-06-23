print('='*30 + 'Kalyan Jwellers'  +  '='*30)

name = input('Enter your name : ')
gender =input('Enter your gender(M/F) : ').upper()
age = int(input('Enter your age : '))

grand_total = 0

while True:
    product = input('Enter product name :')
    grams = int(input('Enter product grams:'))
    current_price = int(input('Enter current gold price :'))

    discount = 0 

    total_gold_purchase = grams * current_price 

    making_charges_per_gram  = 845
    total_making_charges = grams * making_charges_per_gram

    total_amount =  total_gold_purchase + total_making_charges

    if gender == 'M':
        if age > 65:
            if 200000 <= total_gold_purchase <= 300000:
                discount = 20
            elif 300000 < total_gold_purchase <=500000:
                discount = 30
            elif total_gold_purchase>500000:
                discount=35
        else:
            if 200000 <= total_gold_purchase <= 300000:
                discount = 10
            elif 300000 < total_gold_purchase <=500000:
                discount = 20
            elif total_gold_purchase>500000:
                discount=25

    elif gender=='F':
        if age > 65:
            if 200000 <= total_gold_purchase <= 300000:
                discount = 25
            elif 300000 < total_gold_purchase <=500000:
                discount = 35
            elif total_gold_purchase>500000:
                discount=40
        else:
            if 200000 <= total_gold_purchase <= 300000:
                discount = 15
            elif 300000 < total_gold_purchase <=500000:
                discount = 25
            elif total_gold_purchase>500000:
                discount=30
        
    discount_amount = (total_gold_purchase * discount )/100
    net_amount = total_amount - discount_amount

    grand_total += net_amount

    print('='*30 + 'Your Bill' + '='*30)
    print(f'Customer name : {name}')
    print(f'Product Purchased : {product}') 
    print(f'Gold price : Rs {total_gold_purchase} ') 
    print(f'Making charges : Rs {total_making_charges}')
    print(f'Total amount : Rs {total_amount}')
    print(f'Discount applied : {discount}%')
    print(f'Discounted amount : Rs {discount_amount}')
    print(f'Net payable amount : Rs {net_amount}')
    print('='*70)

    choice = input('Do you want to continue purchase ? (y/n):').lower()

    if choice !='y':
        break

print('='*30 + 'Final Bill' + '='*30)
print(f'Customer name : {name}')
print(f'Total payable amount : Rs {grand_total}')
print('Thankyou for shopping at Kalyan Jwellers. <3')
print('='*80)