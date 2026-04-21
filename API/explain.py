# 1. O que é uma API? (A Metáfora do Garçom)
# Antes de falar de REST ou código, precisamos entender o que é uma API (Application Programming Interface).

# Imagine que você está em um restaurante. Você (o cliente) olha o cardápio e sabe o que quer comer. A cozinha (o servidor/banco de dados) tem todos os ingredientes e sabe como preparar o prato. Mas você não pode simplesmente invadir a cozinha e fazer sua própria comida. Você precisa de um intermediário: o garçom.

# Você faz o pedido ao garçom, ele leva o pedido até a cozinha e, quando está pronto, ele traz o prato até você. Uma API é exatamente esse garçom. Ela é um conjunto de regras que permite que dois sistemas diferentes conversem entre si de forma segura e padronizada.

# 2. REST e RESTful: Qual a diferença?
# Esses dois termos costumam confundir muita gente, mas a diferença é simples:

# REST (Representational State Transfer): É um conjunto de regras e princípios arquiteturais criado no ano 2000. Ele define como as APIs devem funcionar na web. Para uma API ser considerada REST, ela precisa seguir certas regras, como usar os métodos corretos do HTTP (GET, POST, PUT, DELETE) e ser stateless (cada requisição é independente e o servidor não guarda o estado do cliente entre as chamadas).

# RESTful: É apenas um adjetivo. Se você cria um sistema ou uma API que segue as regras do REST, nós dizemos que você criou uma "API RESTful".

# Exemplo prático: REST é como as leis de trânsito. RESTful é o motorista que dirige respeitando essas leis.

# 3. O Formato JSON (E por que não XML?)
# Quando o cliente faz um pedido e o servidor responde, eles precisam falar a mesma língua. Hoje em dia, o formato padrão da web é o JSON (JavaScript Object Notation).

# O que é o JSON?
# É um formato de texto super leve, organizado em pares de "chave" e "valor". Apesar de ter "JavaScript" no nome, ele é independente de linguagem de programação. No Python, um JSON se comporta de forma quase idêntica a um Dicionário (dict).
