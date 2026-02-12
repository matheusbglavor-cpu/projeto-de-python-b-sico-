produto = float(input('Valor do produto: R$ '))
desconto = float(input('Valor do desconto: ').replace('%', ''))

d = produto * ( desconto / 100)
f = produto - d

print ('Você vai economizar R${:.2f}'.format(d))
print ('E o valor final seria R${:.2f}'.format(f))