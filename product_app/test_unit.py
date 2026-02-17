from django.test import TestCase
from product_app.models import Products

#unit testing of model "Products"
class ProductTestCase(TestCase):
    def test_create_product(self):
        product = Products(name="Test Product", price=500)
        product.save()
        self.assertEqual(product.name, "Test Product")
        self.assertEqual(product.price, 500)

    def test_update_product(self):
        product = Products(name="Initial Product", price=100)
        product.save()
        product.name = "Updated Product"
        product.price = 200
        product.save()
        updated_product = Products.objects.get(id=product.id)
        self.assertEqual(updated_product.name, "Updated Product")
        self.assertEqual(updated_product.price, 200)

    def test_delete_product(self):
        product = Products.objects.create(name="Delete me", price=600)
        product.delete()
        with self.assertRaises(Products.DoesNotExist): # unit test helper
            Products.objects.get(name="Delete me")

    def test_read_product(self):
        product1 = Products(name="Product A", price = 100)
        product2 = Products(name="Product B", price = 200)
        product1.save()
        product2.save()

        all_products = Products.objects.all()
        self.assertEqual(all_products.count(), 2)
        #it should have two products

        expensive_products = Products.objects.filter(price__gt=150)
        self.assertEqual(expensive_products.count(), 1)
        #only one product is above the 150 price range

    def test_validation(self):
        cheap_product = Products(name="Cheap trash", price=50)
        cheap_product.save()
        with self.assertRaises(Products.DoesNotExist):
            Products.objects.get(name="Cheap trash")

