"""
This module represents the Producer.

Computer Systems Architecture Course
Assignment 1
March 2021
"""

from threading import Thread
import time

class Producer(Thread):
    """
    Class that represents a producer.
    """

    def __init__(self, products, marketplace, republish_wait_time, **kwargs):
        """
        Constructor.

        @type products: List()
        @param products: a list of products that the producer will produce

        @type marketplace: Marketplace
        @param marketplace: a reference to the marketplace

        @type republish_wait_time: Time
        @param republish_wait_time: the number of seconds that a producer must
        wait until the marketplace becomes available

        @type kwargs:
        @param kwargs: other arguments that are passed to the Thread's __init__()
        """
        Thread.__init__(self, **kwargs)
        self.product_list = []
        self.producer_id = marketplace.register_producer()
        self.products = products
        self.marketplace = marketplace
        self.republish_wait_time = republish_wait_time

    def run(self):
        while 1:
            product = None
            quantity = 0
            wait_time = 0
            for prod_arg in self.products:
                product = prod_arg[0]
                quantity = prod_arg[1]
                wait_time = prod_arg[2]
                for _ in range(0, quantity):
                    self.product_list.append(product)
                    time.sleep(wait_time)
            for i in range(0, len(self.product_list)):
                ret = self.marketplace.publish(self.producer_id, self.product_list[i])
                while not ret:
                    time.sleep(self.republish_wait_time)
                    ret = self.marketplace.publish(self.producer_id, self.product_list[i])
