from django.core.management.base import BaseCommand
from menu.models import Restaurant, FoodItem

class Command(BaseCommand):
    help = "Create sample restaurants and menu items for FoodHub"

    def handle(self, *args, **options):
        samples = [
            ("Dhaka Bites", "Popular local favourites and comfort food.", "Dhanmondi, Dhaka", [
                ("Chicken Biryani", "Aromatic rice with chicken and spices.", "220.00"),
                ("Beef Tehari", "Traditional tehari with tender beef.", "250.00"),
            ]),
            ("Burger Corner", "Burgers, fries and quick meals.", "Mirpur, Dhaka", [
                ("Classic Beef Burger", "Juicy beef patty with fresh vegetables.", "280.00"),
                ("Crispy Chicken Burger", "Crispy chicken with house sauce.", "240.00"),
            ]),
            ("Green Bowl", "Fresh meals and lighter options.", "Uttara, Dhaka", [
                ("Grilled Chicken Salad", "Fresh greens with grilled chicken.", "310.00"),
                ("Vegetable Pasta", "Pasta with seasonal vegetables.", "260.00"),
            ]),
        ]
        for name, description, address, foods in samples:
            restaurant, _ = Restaurant.objects.get_or_create(
                name=name, defaults={"description": description, "address": address}
            )
            for food_name, food_description, price in foods:
                FoodItem.objects.get_or_create(
                    restaurant=restaurant, name=food_name,
                    defaults={"description": food_description, "price": price}
                )
        self.stdout.write(self.style.SUCCESS("Sample FoodHub data created."))
