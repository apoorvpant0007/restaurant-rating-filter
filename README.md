# Restaurant Rating and Filtering System

I’ve just started learning Python. Today I learned about lists and tuples, and I wanted to try building something I use in everyday life. I took inspiration from the way Zomato lets me filter restaurants by rating and price.

## How it works

The program prints five sample restaurants, then answers three questions.

| Question | Result |
| --- | --- |
| Which restaurants have a rating above 4? | lucky chicken point, Virus, Kfc, Semma Y |
| Which cost less than ₹400? | Raj palac, lucky chicken point, Semma Y |
| Which restaurant has the highest rating? | Virus (5) |

Three restaurants scored 5. My loop updates the best restaurant only when it finds a higher rating, so the first one with a 5 keeps the top spot.

## Run it

```bash
python restaurants.py
```

## What I practiced

I learned that I can add or remove items in a list, while the items in a tuple are fixed. I chose a list here so I can add more restaurants later. Each restaurant is a dictionary with a name, rating, and price.

I used `for` loops to visit each restaurant and `if` statements to decide which ones to print. I also used functions so I can change the filters by passing in different numbers. For example, `show_price_below(350)` would only print Raj palac.
