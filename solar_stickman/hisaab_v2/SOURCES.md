# Sources and corrections

Checked on 22 and 23 December 2026. `python finance.py` computes every rupee in the video and stops with an error if the script and the model disagree.
All results are **illustrations for one example home**, not a promise: 500 units a month on average, 4 kW sanctioned load, New Delhi.

## What the video says, and where it comes from

| Claim | Value used | Source |
| --- | --- | --- |
| Installation cost | ₹60,000/kW up to 5 kW, ₹55,000/kW for 6-10 kW: ₹1,80,000 / ₹3,00,000 / ₹5,50,000 | [Delhi Solar Portal calculator](https://solar.delhi.gov.in/solar/calculator). The [BSES FAQ](https://www.bsesdelhi.com/documents/55701/1611949183/RTS_FAQ_Sep25.pdf) quotes higher prices (₹60,000-65,000/kW) |
| Units produced | 100 per kW per month | Portal calculator; the BSES FAQ says 100-120, so this is the lower end |
| Roof area | 70-100 sq ft per kW, free of shade | BSES FAQ (70-80), portal calculator (100) |
| Central subsidy | up to ₹78,000 (₹30,000/kW for 2 kW, ₹18,000 for the third) | [Delhi portal, central subsidy](https://solar.delhi.gov.in/page/central-subsidy) |
| Delhi subsidy | up to ₹78,000 (₹26,000/kW up to 3 kW; nothing extra above 3 kW, but systems up to 10 kW still get it) | [Delhi portal, state subsidy](https://solar.delhi.gov.in/page/state-subsidy), [Second Amendment](https://solar.delhi.gov.in/public/assets/solar/delhi_solar_energy_policy_2023_second_amendment.pdf) |
| Bill before solar | ₹3,240 (rounded) | [Official worked bill](https://solar.delhi.gov.in/public/assets/solar/for-more-information.pdf): ₹3,236 for 500 units at 4 kW |
| Energy charge | ₹3 / ₹4.50 / ₹6.50 per unit for 0-200 / 201-400 / 401-800 | [DERC tariff](https://www.derc.gov.in/sites/default/files/Press%20Release%202022%20Eng%2030.09.2021.pdf) |
| Fixed charge | ₹50/kW (above 2 to 5 kW), ₹100/kW (above 5 to 15 kW): ₹200 → ₹1,000 a month from 4 to 10 kW | same tariff |
| Surcharges and tax | factor taken from the official bills; the real surcharge changes by month and company | [FPPAS order](https://www.derc.gov.in/sites/default/files/FPPAS%20FINAL_0.pdf) |
| Rate for surplus units | ₹6.50 (example), ₹3 (cautious what-if) | ₹6.50 is the APPC used in the example of the Second Amendment. ₹3 is **our** what-if, not an official rate |
| Net metering | surplus units are carried forward, the rest is paid at the end of the financial year | [2014 regulations](https://solar.delhi.gov.in/public/assets/solar/1-Renewable-Energy-Net-Metering-Regulations2014.pdf) |
| Load goes up with a bigger plant | sanctioned load raised to the plant size (up to 10 kW) | [2024 amendment](https://solar.delhi.gov.in/public/assets/solar/2-DERC-Net-Metering-for-Renewable-Energy-First-Amendment-Regulations-2024.pdf) |
| Inverter life | 10-12 years | BSES FAQ |
| Upkeep | vendor's duty for the first 5 years, then paid by the owner; no official amount found, so the video gives none | Second Amendment |
| Closing date | 28 February 2027, limited number, first come first served | [Delhi Solar Portal, home page](https://solar.delhi.gov.in/) |

## Results

| | 3 kW | 5 kW | 10 kW |
| --- | --- | --- | --- |
| You pay (both subsidies in full) | ₹24,000 | ₹1,44,000 | ₹3,94,000 |
| Gain per year | ₹25,704 | ₹34,859 | ₹61,942 |
| Simple payback, years | 0.93 | 4.13 | 6.36 |
| Without the Delhi subsidy | 3.97 | 6.37 | 7.62 |
| Surplus at ₹3 instead of ₹6.50 | 0.93 | 4.13 | 9.62 |
| Sanctioned load stays 4 kW | 0.93 | 4.04 | 5.28 |
| Month by month instead of averages | 0.99 | 3.76 | 6.23 |

The order never changes: the smallest system pays back first, the biggest gains most per year. The month-by-month row uses the twelve bills of scene 5
and still assumes equal solar output every month. The model gives the six official example bills to within ₹2.

## Corrected since the first video

1. **Closing date.** The first video said 31 March 2027, the end of the national scheme ([guidelines](https://solar.delhi.gov.in/public/assets/solar/PMSG_Guidelines_for_Residential_CFA_Capex_Mode.pdf)).
   The Delhi portal's home page says 28 February 2027. The new video gives the earlier date and names the portal.
2. **10 kW payback.** Was 5.3 years with the load left at 4 kW. The 2024 amendment raises the load to the plant size, so the fixed charge goes up: now about 6¼ years.
3. **Export rate.** ₹6.50 was used without a what-if. The video now shows ₹3 as well: about 9½ years.
4. **Subsidy.** Now called a maximum and "not guaranteed", in words and on screen.

## Not certain, and said so in the video

- The split of the cost into panels, inverter, structure and so on is an estimate; only the total is the portal's.
- Simple payback leaves out interest, falling output (ageing panels), cleaning, repairs, a new inverter and tariff changes. Paying for a new inverter lengthens
  the picture over 25 years for every size.
- **pmsuryaghar.gov.in could not be read.** It answered every request from our server with "403 Forbidden" on 23 December 2026. The national figures come from the
  Delhi portal and from the [scheme guidelines](https://solar.delhi.gov.in/public/assets/solar/PMSG_Guidelines_for_Residential_CFA_Capex_Mode.pdf) published there.
  Please look at the site once in a normal browser before publishing.
- The Delhi portal's calculator still counted the old state subsidy (₹10,000/kW) when checked; its page on the state subsidy and the Second Amendment give the new one.
- Homes that use up to 400 units a month may be able to get 3 kW free of cost under the Second Amendment; the example home uses 500, so the video leaves this out.
