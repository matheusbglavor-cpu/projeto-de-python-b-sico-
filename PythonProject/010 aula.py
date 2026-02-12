r = float(input('Quanto de dinheiro você tem na carteira? R$ '))
d = r / 5.1836
c = r / 3.8098
s = r / 0.5815
print ('Com R${:.3f}, você pode comprar US${:.3f}'.format(r,d))
print ('E em Dólar canadense você pode comprar CAD${:.3f}'.format(c))
print ('E em Coroa sueca você pode comprar SEK${:.3f}'.format(s))
