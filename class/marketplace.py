"""
This module represents the Marketplace.

Computer Systems Architecture Course
Assignment 1
March 2021
"""
from threading import Lock

class Marketplace:
    """
    Class that represents the Marketplace. It's the central part of the implementation.
    The producers and consumers use its methods concurrently.
    """
    def __init__(self, queue_size_per_producer):
        """
        Constructor

        :type queue_size_per_producer: Int
        :param queue_size_per_producer: the maximum size of a queue associated with each producer
        """

        self.queue_size_per_producer = queue_size_per_producer
        # Number of producers registered
        self.id = -1
        # Lock used when incrementing producers
        self.id_Lock = Lock()

        # Number of carts registered
        self.cart_uid = -1
        # Lock used when incrementing number of carts
        self.cart_Lock = Lock()

        # List containing products of each producer
        self.products = []
        # List containing products of a consumer's cart
        self.cart_products = []

        # Lock used when a product is removed from a cart and added back to a producer
        self.producer_Lock_list = []

        # Lock used when searching for a product
        self.search_Lock = Lock()

    def register_producer(self):
        """
        Returns an id for the producer that calls this.
        """

        self.id_Lock.acquire()
        self.id += 1
        self.products.append([])
        self.producer_Lock_list.append(Lock())
        self.id_Lock.release()

        return self.id

    def publish(self, producer_id, product):
        """
        Adds the product provided by the producer to the marketplace

        :type producer_id: String
        :param producer_id: producer id

        :type product: Product
        :param product: the Product that will be published in the Marketplace

        :returns True or False. If the caller receives False, it should wait and then try again.
        """

        if len(self.products[producer_id]) == self.queue_size_per_producer:
            return False

        self.products[producer_id].append(product)
        return True

    def new_cart(self):
        """
        Creates a new cart for the consumer

        :returns an int representing the cart_id
        """
        self.cart_Lock.acquire()
        self.cart_uid += 1
        self.cart_products.append([])
        self.cart_Lock.release()

        return self.cart_uid

    def add_to_cart(self, cart_id, product):
        """
        Adds a product to the given cart. The method returns

        :type cart_id: Int
        :param cart_id: id cart

        :type product: Product
        :param product: the product to add to cart

        :returns True or False. If the caller receives False, it should wait and then try again
        """
        self.search_Lock.acquire()
        for i in range(0, len(self.products)):
            for j in range(0, len(self.products[i])):
                curr_product = self.products[i][j]
                if product == curr_product:
                    self.cart_products[cart_id].append({"product": curr_product, "producerId": i})
                    self.products[i].remove(curr_product)
                    self.search_Lock.release()
                    return True
        # If the product wasn't found
        self.search_Lock.release()
        return False

    def remove_from_cart(self, cart_id, product):
        """
        Removes a product from cart.

        :type cart_id: Int
        :param cart_id: id cart

        :type product: Product
        :param product: the product to remove from cart
        """
        for prods in self.cart_products[cart_id]:
            if prods['product'] == product:
                producer_id = prods['producerId']
                self.producer_Lock_list[producer_id].acquire()
                self.products[producer_id].append(prods['product'])
                self.producer_Lock_list[producer_id].release()
                self.cart_products[cart_id].remove(prods)
                break

    def place_order(self, cart_id):
        """
        Return a list with all the products in the cart.

        :type cart_id: Int
        :param cart_id: id cart
        """
        cart_products = self.cart_products[cart_id]
        products = cart_products.copy()
        cart_products = []
        return products
