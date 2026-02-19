def check_products(products):
    result = []
    for key in products:
        if products[key] > 5:
            result.append((key, "საკმარისია"))
        else:
            result.append((key, "არაა საკმარისი"))
    return result

products = {'ბადრიჯანი': 3, 'ხახვი': 6, 'კომბოსტო': 2}
print(check_products(products))