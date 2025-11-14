# marketplace
 Within this project, I've implemented a Marketplace through which several producers will offer their products for sale, and several buyers will purchase the products made available.

=== Marketplace ===

The Marketplace is a fairly simple one, with two types of products (tea and coffee) that will be sold by the producers. This will be the intermediary between the producers and the consumers, through which the purchase of products will be carried out: the producer will produce a certain quantity of products of a certain type / several types the buyer will buy a certain quantity of products of a type / several types. Also, the Marketplace will provide each buyer with a product basket (cart) (this will be used to reserve the products that they want to buy).

=== Producer ===

There will be several producers that will produce the coffee / tea type objects. Each product will be supplied in a certain quantity. A producer can produce both coffee and tea items.

=== Consumer ===

When a customer wants to buy certain products from a store, they will need a shopping cart to use for the purpose of reserving them. Thus, each time a customer starts shopping, they will receive a shopping cart from the Marketplace, to which an id will be associated. The customer can:

add products to the cart ⇒ the respective products become unavailable for other customers
delete products from the cart ⇒ the respective products become available for other customers
place an order
===== Implementation Description =====

The marketplace that will need to be implemented will simulate the Multi Producer Multi Consumer (MPMC) problem. To solve this topic, you will need to complete the Marketplace, Producer, and Consumer classes (classes that will be documented in the skeleton) with a correct implementation of the methods already defined.

The solution to the problem will be mainly focused on the methods of the Marketplace class, methods that will be called by both the manufacturer and the buyer in their respective classes.

The operation performed by the manufacturer is to publish its products. The implementation of the publish method will be done in the Marketplace class.

There will be two types of operations that the customer can perform on the shopping cart:

add_to_cart ⇒ adds products in a certain quantity to the cart
remove_from_cart ⇒ deletes a certain quantity of products from the cart
Both methods (add_to_cart and remove_from_cart) will have to be implemented in the Marketplace class.

When a consumer adds a product to the shopping cart, that product will become unavailable for other Marketplace customers. The customer will be able to place their order by calling the place_order method (from the Marketplace class).

The functionality of the Producer class is to:

provide the products that the producer makes available
The functionality of the Consumer class is to:

receive the shopping cart id
add / remove certain quantities of products from the shopping cart
place orders
The Product module contains the representations of the Coffee and Tea classes.

The Marketplace limits the number of products that can be published by a producer. When the limit is reached, the producer cannot publish any more until they are purchased. He will try to publish again after a time defined in the test file.

If a buyer does not find a product in the marketplace, he will try later, after a time defined in the test file.

===== Test Format =====

The testing will be done using two types of files, the input and output files ({id}.in and {id}.out), the first being in JSON format. The {id}.in file will represent the input file and will contain the necessary configurations for each class, and the {id}.out file will represent the output file through which the correctness of the theme implementation will be verified.

The input files will be JSON files that will contain the following keys:

marketplace
products
producers
consumers
