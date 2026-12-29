restaurants = [
    {"name": "Raj palac", "rating": 4, "price": 250},
    {"name": "lucky chicken point", "rating": 4.5, "price": 360},
    {"name": "Virus", "rating": 5, "price": 400},
    {"name": "Kfc", "rating": 5, "price": 400},
    {"name": "Semma Y", "rating": 5, "price": 369},
]


def show_all_restaurants():
    print("ALL RESTAURANTS")
    for restaurant in restaurants:
        print(restaurant["name"])
        print("Rating:", restaurant["rating"])
        print("Price: ₹", restaurant["price"], sep="")
        print("------------------")


def show_rating_above(minimum_rating):
    print(f"\nRESTAURANTS WITH RATING ABOVE {minimum_rating}")
    for restaurant in restaurants:
        if restaurant["rating"] > minimum_rating:
            print(restaurant["name"], restaurant["rating"])


def show_price_below(maximum_price):
    print(f"\nRESTAURANTS BELOW ₹{maximum_price}")
    for restaurant in restaurants:
        if restaurant["price"] < maximum_price:
            print(restaurant["name"], "₹" + str(restaurant["price"]))


def show_highest_rated():
    highest_rating = 0
    best_restaurant = ""

    for restaurant in restaurants:
        if restaurant["rating"] > highest_rating:
            highest_rating = restaurant["rating"]
            best_restaurant = restaurant["name"]

    print("\nHIGHEST RATED RESTAURANT")
    print("Name:", best_restaurant)
    print("Rating:", highest_rating)


if __name__ == "__main__":
    show_all_restaurants()
    show_rating_above(4)
    show_price_below(400)
    show_highest_rated()
