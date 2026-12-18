class Pray:
    def flee():
        print("This animal is fleeing")


class Predator:
    def hunt():
        print("This animal is hunting")


class Rabbit(Pray):
    pass


class Hawk(Predator):
    pass


class Fish(Pray, Predator):
    pass


Fish.hunt()
fish = Fish.flee()
