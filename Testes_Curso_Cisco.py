# ----- testando os codigod do curso -------

def message(what, number):
    print("Entrar", what, "número", number)


message("telefone", 11)
message("preço", 5)
message("número", "número")

message("tel", 11)


def introduction(first_name, last_name):
    print("Olá meu nome é", first_name, last_name)


introduction("Luke", "Skywalker")
introduction("Jesse", "Quick")
introduction("Clark", "Kent")


def introduction(first_name, last_name):
    print("Olá meu nome é", first_name, last_name)


introduction("Skywalker", "Luke")
introduction("Quick", "Jesse")
introduction("Kent", "Clark")


def intro(a="James Bond", b="Bond"):
    print("Meu nome é", b + ".", a + ".")

intro()


def message(what, number):
    print("Entrar", what, "número", number)


message("telefone", 11)
message("preço", 5)
message("número", "número")

def mesa (first_name, last_name ="copos"):
    print("Existem ",first_name,last_name)

mesa("dez")
mesa(5)
mesa(4)
