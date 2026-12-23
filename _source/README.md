# svalatv.com

Sidan byggs av små skript i den här mappen. Det som ligger utanför `_source` är resultatet och ändras inte för hand.

- `words.py`: startsidans texter, på engelska och svenska.
- `pages.py`: supportsidan och integritetspolicyn, på båda språken.
- `pictures.py`: skär till skärmbilderna och skriver dem i `assets/`. `python3 _source/pictures.py <mapp med skärmbilder> <mapp med tecknade bilder>`
- `build.py`: skriver alla sidor. `python3 _source/build.py`
- `app_texts.py`: skriver appens egen hjälp och integritetspolicy ur `pages.py`, så att de säger samma sak. `python3 _source/app_texts.py "<appens mapp>/Resources/Legal"`
- `check.py`: letar efter trasiga länkar, saknade bilder, för långa rubriker och svag kontrast. `python3 _source/check.py`

Filmerna, serierna och kanalerna på bilderna är påhittade. De tecknas av `Scripts/invented` i appens kod.

GitHub Pages lägger ut allt på `main`: att skicka upp dit är att publicera. `CNAME` ska ligga kvar. Lägg inte till `.nojekyll`, då skulle även den här mappen läggas ut.
