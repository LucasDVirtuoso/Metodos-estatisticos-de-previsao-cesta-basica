# Data

[Português](dados.md)

## Sources

| Data | Source |
|:--|:--|
| Monthly food basket cost in São João del-Rei | [NEPE/UFSJ](https://ufsj.edu.br/dceco/cesta_basica.php), following the DIEESE methodology |
| Price index | IPCA, IBGE (index number, Dec 1993 = 100) |

## Files

- **`data/raw/basket_nominal.csv`**: cost in current reais (`cost_brl`), empty in months without collection.
- **`data/raw/ipca_index.csv`**: IPCA index number.
- **`data/raw/nepe_bulletins/`**: original yearly bulletins, 1995 to 2010, in Word and in Portuguese.
- **`data/processed/basket_items.csv`**: cost of the 13 items, extracted from the 1995–2007 and 2009 bulletins. The 2008 and 2010 ones are pictures and were not read.
- **`data/processed/basket_real.csv`**: series used in the models.

| Column in `basket_real.csv` | Meaning |
|:--|:--|
| `date` | Month, Jan 1995 to Nov 2024 |
| `cost_brl` | Cost in current reais, with gaps interpolated |
| `interpolated` | 1 = month without collection, filled by linear interpolation |
| `ipca_index` | IPCA index number |
| `cost_real` | Cost in January 1995 reais |

## Checks

- **Sum of the items:** in 146 of 147 months, the 13 items add up to the value in the series. The exception is Oct 2007, with a gap of R$ 0.06.
- **Typo in a bulletin:** in Sep 1998, coffee is printed as "307". The correct value, 3.07, makes the sum match, and the fix is recorded in the code.
- **Months without collection:** 32, mostly in 1998, 2001, 2010 and 2019.
- **Jump in January 2018:** a 34% rise in one month, with no explanation in the files.
