largura = float(input('Largura da parede: '))
altura = float(input('Altura da parede: '))
r = largura * altura
t = r / 2
print ('A parede tem uma dimensão de {} X {} e sua área de {}m²'.format(largura,altura,r))
print ('Sera necessário {} litros de tintas'.format(t))