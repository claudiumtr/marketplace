"""
This module represents the Consumer.

Computer Systems Architecture Course
Assignment 1
March 2021
"""

from threading import Thread
import time

class Consumer(Thread):
    """
    Class that represents a consumer.
    """

    def __init__(self, carts, marketplace, retry_wait_time, **kwargs):
        """
        Constructor.

        :type carts: List
        :param carts: a list of add and remove operations

        :type marketplace: Marketplace
        :param marketplace: a reference to the marketplace

        :type retry_wait_time: Time
        :param retry_wait_time: the number of seconds that a producer must wait
        until the Marketplace becomes available

        :type kwargs:
        :param kwargs: other arguments that are passed to the Thread's __init__()
        """
        Thread.__init__(self, **kwargs)
        self.name = str(kwargs['name'])
        self.cart_uid = marketplace.new_cart()
        self.carts = carts
        self.marketplace = marketplace
        self.retry_wait_time = retry_wait_time

    def run(self):
        for cart in self.carts:
            for i in range(0, len(cart)):
                cmd = str(cart[i]['type'])
                product_arg = cart[i]['product']
                quantity = cart[i]['quantity']
                if cmd == "add":
                    for _ in range(0, quantity):
                        ret = self.marketplace.add_to_cart(self.cart_uid, product_arg)
                        while not ret:
                            time.sleep(self.retry_wait_time)
                            ret = self.marketplace.add_to_cart(self.cart_uid, product_arg)
                elif cmd == "remove":
                    for _ in range(0, quantity):
                        self.marketplace.remove_from_cart(self.cart_uid, product_arg)
        final_cart = list(self.marketplace.place_order(self.cart_uid))
        for i in range(0, len(final_cart)):
            print(str(self.name) + " bought " + str(final_cart[i]['product']))
