# Fast Delivery Express

O Fast Delivery Express é um sistema de gerenciamento de entregas desenvolvido em Python com o objetivo de aplicar os conceitos de Programação Orientada a Objetos.
O sistema funciona através do terminal e permite cadastrar clientes, buscar clientes, cadastrar entregadores, criar pedidos, listar pedidos e atualizar o status das entregas. 
Para o desenvolvimento foram utilizados Python 3, VS Code, Git e GitHub. O projeto foi organizado em pastas para separar as responsabilidades do sistema, sendo elas: modelos,
que contém as classes principais; interfaces, que contém a interface de cálculo de frete; services, que contém as regras de negócio; e utils, que contém funcionalidades auxiliares. 
Durante o desenvolvimento foram aplicados os conceitos de Programação Orientada a Objetos, como herança, utilizando a classe Pessoa como superclasse de Cliente e Entregador; encapsulamento, através de atributos privados e propriedades; interface, por meio da definição do método de cálculo de frete; e polimorfismo, permitindo que cada tipo de entrega calcule o frete de forma diferente.
As regras de frete são: Entrega Comum (distância × 1,5), Entrega Expressa (distância × 3) e Entrega Premium (distância × 5 + 20). Para executar o sistema basta abrir o terminal na pasta do projeto e utilizar o comando `python main.py`. Este projeto permitiu praticar a organização de código, a reutilização de classes e os principais conceitos de Programação Orientada a Objetos em Python.
