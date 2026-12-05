# Основная формула
# A = P × (1 + r/n)^(n×t)

# Где:

# A — итоговая сумма (будущая стоимость)

# P — первоначальный вклад (основная сумма)

# r — годовая процентная ставка (в десятичной форме, например, 10% = 0.10)

# n — количество начислений процентов в год

# t — срок в годах

# налог возникает не всегда, а только если процентный доход за календарный год превысит необлагаемый лимит
# Он не фиксированный — его рассчитывают каждый год по формуле: 1 миллион рублей × максимальная ключевая ставка ЦБ РФ, которая действовала на первое число каждого месяца в этом году. 
# Например, в 2025 году максимальная ключевая ставка была 21%, значит, необлагаемый лимит составил 210 000 рублей (1 000 000 × 21%). Если за год по всем вашим вкладам и счетам в российских банках вы получили процентов меньше этой суммы — налог платить не нужно. А если больше — налог считается только с суммы превышения. 
# Важное правило: при расчёте ФНС учитывает общий процентный доход по всем вашим вкладам и счетам в российских банках, а не каждый вклад по отдельности.

# Какие ещё есть исключения
# Вклады (и остатки на счетах), где ставка в течение всего года не превышала 1% годовых, налогом не облагаются. 
# Также не облагаются налогом проценты по счетам эскроу. 
# По валютным вкладам доход пересчитывается в рубли по официальному курсу ЦБ на дату выплаты процентов — и уже с этой суммы считается налог (при этом сам по себе рост курса валюты налогом не облагается). 

# r_real = (r_initial - i) / (1 + i) - расчет реальной ставки, где i - темп инфляции

# Темп инфляции = ((ИПЦ текущий − ИПЦ базовый) / ИПЦ базовый) × 100% 
import cbrapi as cbr
import datetime as date

def start_time():
    start_time = date.date.today()
    return start_time

print(start_time())

def get_current_key_rate_on_date(current_date) -> float:
    start_date = (current_date - date.timedelta(days=30)).isoformat()
    end_date = current_date.isoformat()
    series = cbr.get_key_rate(start_date, end_date)
    # Последнее значение — это ставка, действующая на текущий момент
    rate_percent = series.iloc[-1]
    return float(rate_percent) / 100
print(get_current_key_rate_on_date(start_time()))

#
def percents(initial_contribution, annual_interest_rate, number_of_interest_calculations, period):
    res = initial_contribution * (1 + (annual_interest_rate/number_of_interest_calculations))**(number_of_interest_calculations*period)
    return res
#
# def inflation(consumer_price_index_current, cosumer_price_index_basic):
#     return  ((consumer_price_index_current-cosumer_price_index_basic)/cosumer_price_index_basic)
#
def tax(current_key_interest, res):
    limit_without_tax = 1_000_000 * current_key_interest
    amount_of_tax = (res - limit_without_tax) * current_key_interest
    return amount_of_tax
#
def resulting(amount_of_tax, res):
    return res - amount_of_tax

#
# def main():
#     ...
