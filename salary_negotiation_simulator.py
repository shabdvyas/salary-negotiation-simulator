# Salary Negotiation Simulator
def total_comp(base,bonus_pct,equity_per_year,benefits):
    return base+base*bonus_pct+equity_per_year+benefits
def score_offer(offer,market_median,batna):
    total=total_comp(**offer)
    market_score=min(total/market_median,1.2)/1.2*60
    batna_score=40 if total>batna else total/batna*40
    return round(market_score+batna_score,1)
def counter_strategy(current_ask,offer_total,steps=3):
    gap=current_ask-offer_total
    return [round(offer_total+gap*f,0) for f in (0.7,0.5,0.35)][:steps]
if __name__=="__main__":
    offers={
        "Startup":{"base":900000,"bonus_pct":0.10,"equity_per_year":300000,"benefits":60000},
        "MNC":{"base":1200000,"bonus_pct":0.15,"equity_per_year":100000,"benefits":120000},
        "Agency":{"base":800000,"bonus_pct":0.05,"equity_per_year":0,"benefits":40000}}
    market,batna=1500000,1100000
    for name,offer in offers.items():
        print(f"{name:8s} total Rs {total_comp(**offer):,.0f}  score {score_offer(offer,market,batna)}/100")
    best=max(offers,key=lambda n:score_offer(offers[n],market,batna))
    print("Best offer:",best)
    print("Counter steps toward Rs 16,00,000 ask:",counter_strategy(1600000,total_comp(**offers[best])))
