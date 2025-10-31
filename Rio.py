# Simulation of algo behavior in illiquid option market

fair_value = 40
algo_bid = 20      # Algo's initial buy price
algo_ask = 80      # Algo's initial sell price
human_order_price = 21
max_human_price = 48  # 20% above fair value
market_log = []

def log(event):
    market_log.append(event)
    print(event)

log(f"Initial market: Algo BUY @ {algo_bid}, SELL @ {algo_ask}, Fair value = {fair_value}")

# Human trader places a buy order at 21
log(f"\nHuman: places BUY order @ {human_order_price}")

# Algo responds by moving its bid up until fair value
current_price = algo_bid

while current_price < fair_value:
    current_price += 1
    algo_bid = current_price
    log(f"Algo adjusts BUY price to {algo_bid}")

    if human_order_price < current_price:
        human_order_price = current_price + 1  # Human chases price up

    if human_order_price > max_human_price:
        # Algo sells to human at inflated price
        sell_price = max_human_price
        log(f"\n>>> Algo SELLS option to human @ {sell_price} (20% above fair value)")
        break

# After selling, Algo resets to initial wide spread
algo_bid = 20
algo_ask = 100
log(f"\nAlgo resets market: BUY @ {algo_bid}, SELL @ {algo_ask}")

# Human now holds the option at loss
human_position_value = fair_value - sell_price
log(f"\nHuman's position value = {human_position_value} (loss of {abs(human_position_value):.2f})")
