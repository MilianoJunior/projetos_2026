# | id | nome       | principio_ativo | classe          |
# | -- | ---------- | --------------- | --------------- |
# | 1  | Albendazol | albendazol      | antiparasitário |


# | id | nome_cientifico           | nome_comum       | grupo       |
# | -- | ------------------------- | ---------------- | ----------- |
# | 1  | Ascaris lumbricoides      | ascaridíase      | nematódeo   |
# | 2  | Enterobius vermicularis   | enterobíase      | nematódeo   |
# | 3  | Ancylostoma duodenale*    | ancilostomíase   | nematódeo   |
# | 4  | Trichuris trichiura       | tricuríase       | nematódeo   |
# | 5  | Giardia lamblia           | giardíase        | protozoário |
# | 6  | Necator americanus        | (—)              | nematódeo   |
# | 7  | Strongyloides stercoralis | estrongiloidíase | nematódeo   |
# | 8  | Taenia spp.**             | teníase          | cestódeo    |

# | id | tipo   | referencia_texto                                  | ano  | url  |
# | -- | ------ | ------------------------------------------------- | ---- | ---- |
# | 1  | bula   | “Albendazol suspensão — ANVISA (texto da bula)”   | null | null |
# | 2  | artigo | JAGOTA, SC. et al. Clin Ther, 8(2):226-23         | 1986 | null |
# | 3  | artigo | HORTON, J. Curr Opin Infect Dis, 15(6):599-608    | 2002 | null |
# | 4  | artigo | DUTTA, AK. et al. Indian J Pediatr, 61(6):689-693 | 1994 | null |

# | id | medicamento_id | parasita_id | condicao_texto                   | eficacia_pct | regime_texto                 | populacao | fonte_id | trecho_original |
# | -- | -------------- | ----------- | -------------------------------- | ------------ | ---------------------------- | --------- | -------- | --------------- |
# | 1  | 1              | 1           | ascaridíase                      | 100          | suspensão; dose única diária | geral     | 1        | (parágrafo)     |
# | 2  | 1              | 2           | enterobíase                      | 100          | suspensão; dose única diária | geral     | 1        | (parágrafo)     |
# | 3  | 1              | 3           | ancilostomíase                   | 92           | suspensão; dose única diária | geral     | 1        | (parágrafo)     |
# | 4  | 1              | 4           | tricuríase                       | 90           | suspensão; dose única diária | geral     | 1        | (parágrafo)     |
# | 5  | 1              | 5           | giardíase                        | 97           | suspensão; dose única diária | crianças  | 1        | (parágrafo)     |
# | 6  | 1              | 6           | erradicação (Necator americanus) | 75           | suspensão; dose única diária | geral     | 1        | (parágrafo)     |
