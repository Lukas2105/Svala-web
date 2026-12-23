"""The support page and the privacy policy, in both languages. Plain HTML inside the frame that build.py puts round it."""

MAIL = '<a href="mailto:support@svalatv.com">support@svalatv.com</a>'

EN = dict(
    support=dict(
        title='Support. Svala', h1='Support',
        description='How to get started with Svala on Apple TV, iPhone and iPad, answers to common questions and how to reach us.',
        lead=f'Something that does not work, or a question? Look here first, or write to {MAIL}. We normally answer within one or two working days.',
        body='''
<h2 id="start">Get started</h2>
<ol>
<li><strong>Have your details ready.</strong> You need a TV service or a playlist of your own. The provider gives you either a login (server address, user name and password) or an M3U link.</li>
<li><strong>Add it to one device.</strong> Svala asks for it the first time you open the app. Later you find the same thing under Settings, Add source. An iPhone is the easiest place to type.</li>
<li><strong>Let iCloud do the rest.</strong> Are your devices signed in to the same Apple Account, with iCloud on? Then the source, your lists and your place follow to the others by themselves.</li>
</ol>

<h2 id="questions">Common questions</h2>
<details><summary>Does Svala come with any channels?</summary><p>No. Svala is a player. It provides, hosts and sells no channels, films, series or playlists. You add a service or a list that you have the right to use.</p></details>
<details><summary>Can you recommend a provider?</summary><p>No. We have no connection to any provider and cannot help with subscriptions, passwords or which channels one includes. The provider does that.</p></details>
<details><summary>Can I try it without a service of my own?</summary><p>Yes. Choose Try the demo the first time you open the app. It opens a small test library that is already on the device, with no network needed.</p></details>
<details><summary>Which devices does it work on?</summary><p>Apple TV with tvOS 17.4 or later, iPhone with iOS 17.4 or later and iPad with iPadOS 17.4 or later.</p></details>
<details><summary>Which kinds of lists can I use?</summary><p>An Xtream Codes login, an M3U link or a direct stream link. On iPhone and iPad you can also open an M3U file. A TV guide in XMLTV format is read together with the list, and you can add guides of your own, up to six in all.</p></details>
<details><summary>My source does not show up on the Apple TV</summary><p>Check that both devices are signed in to the same Apple Account and that iCloud is on for Svala. In Svala, open Settings, then Backup and sync, then iCloud sync. There you can see when the device last synced. The first time can take a minute. If both devices already had a library of their own, Svala asks which one to keep.</p></details>
<details><summary>Nothing plays, or the picture stops</summary><ul><li>Try another channel or film. If only one fails, the fault is usually with the provider.</li><li>Is the account in use on another device? Many providers allow one or two streams at a time.</li><li>Refresh the source in Settings, so that Svala has the latest addresses.</li><li>Try another player under Settings, Playback, Player engine.</li></ul></details>
<details><summary>The TV guide is empty or the times are wrong</summary><p>Open the source in Settings and then Programme guides and channel mappings. There you can see when each guide was fetched and which channels lack programmes. You can add a guide of your own, connect a channel to the right one and move its times.</p></details>
<details><summary>Why can some programmes not be recorded?</summary><p>Svala records from the provider’s archive, often called catch-up. Channels without an archive need Svala Server, a small program for a computer of your own, which is not out yet. The programme’s page says which applies.</p></details>
<details><summary>Can I download films?</summary><p>Yes, on iPhone and iPad. Open the film or the episode and choose Download. If there are several versions you see the size of each first, and you can take a whole season at once. An Apple TV may not keep large files, so downloads are not there.</p></details>
<details><summary>I have forgotten the PIN</summary><p>On an iPhone or iPad you can use Face ID, Touch ID or the device’s passcode instead, unless that has been turned off. Then choose a new PIN under Settings, Library and profiles, Parental controls. With iCloud sync on, the new one applies on your other devices too. We cannot see or reset your PIN.</p></details>
<details><summary>How do I remove everything?</summary><p>In Svala, open Settings, then Help and privacy, then Manage local data. There you can erase everything on the device. Do it before you uninstall the app: iOS may keep saved passwords after an app is gone. The library in iCloud stays, for your other devices. You delete it in Settings on an iPhone or iPad: your name, iCloud, Storage and then Svala. After that Svala stops syncing and does not put it back.</p></details>

<h2 id="write">Writing to us</h2>
<p>Tell us what you did, what you expected and what happened instead. The device and the version help too. You find the version at the bottom of Settings.</p>
<p><strong>Never send your password or the whole address of your playlist.</strong> The address often contains your login. We do not need either to help you.</p>
'''),
    privacy=dict(
        title='Privacy policy. Svala', h1='Privacy',
        description='What Svala keeps on your device, what is sent and to whom. No account, no ads, no analytics.',
        lead='The short version: we do not know who you are or which service you use, and we keep nothing about what you watch. Here is the long one. It covers the Svala app and this website. Last changed on 23 December 2026.',
        body=f'''
<h2>What we collect</h2>
<p>Nothing about you. There is no account, no advertising and no analytics in Svala. The app does not send us your viewing history, your sources or crash reports. What it does ask us about is further down, under facts about films, series and sports.</p>
<p>If you write to {MAIL} we receive your address and what you write. We use it to answer you and delete it when it is no longer needed.</p>

<h2>What stays on your device</h2>
<p>Your sources with their logins, profiles, lists, history, settings and PIN are kept in the device’s Keychain. The channel list, the guide and film facts are kept in an encrypted cache. Posters and logos are kept as ordinary picture files, which the system may remove. Films and recordings that you download are kept inside the app and are left out of device backups. On an Apple TV the home screen can show what you have started.</p>
<p>You can erase everything in the app under Settings, Help and privacy, Manage local data.</p>

<h2>iCloud</h2>
<p>With iCloud sync on, which it is from the start, a copy of your library is kept in your own private iCloud database: sources with their logins, profiles, lists, history, settings and the PIN, which is scrambled. We cannot open it. Apple encrypts it on the way and on its servers, but it is not end-to-end encrypted. Sync can be turned off on each device under Backup and sync. You delete the copy in iCloud in Settings on an iPhone or iPad: your name, iCloud, Storage and then Svala. After that Svala stops syncing, until you turn sync on again.</p>

<h2>Your TV service</h2>
<p>When you add a source, watch, download or record, your device talks directly to the server that you or your provider chose. The provider sees your IP address, your login and what you ask for. The stream never passes through our server. If the address begins with http and not https, both the login and the stream are sent unencrypted. That is the provider’s choice, and worth knowing.</p>

<h2>Facts about films, series and sports</h2>
<p>To find posters, plot, cast and scores, Svala asks a small server of ours at Cloudflare. It passes the question on to TMDB for films and series, to TheIntroDB, IntroDB, AniSkip and ARM for when intros begin and end, and to TheSportsDB for sports. The question holds the title or its number, the year and the language. When you use Search, it holds what you type. It never holds your name, your source or your login. The app asks about the titles in your library, not only those you open.</p>
<p>The server sees your IP address, as every server does. To stop misuse it counts the calls from an address and from a device, a minute at a time. It keeps answers for up to 30 days so that it can give them again, but not who asked. It logs that a call was refused and why, but not what was asked or by whom. So that only the real app can use it, Apple vouches for your device with App Attest. That gives us no information about who you are.</p>
<p>If our server does not answer, the app asks TheSportsDB itself. Pictures come from TMDB, TheSportsDB, Wikipedia and the addresses in your list, and those servers see your IP address. Wikipedia and Wikidata are sent an actor’s name when TMDB lacks something about that person.</p>
<p>You can turn film facts off under Settings, Library and profiles, Movie data and ratings. Facts about actors then come from Wikipedia and Wikidata alone. Sports are fetched all the same.</p>

<h2>Subtitles</h2>
<p>When you look for subtitles, the app asks OpenSubtitles.com directly for the title, the season, the episode and the languages you chose. If you sign in with an OpenSubtitles account of your own, the password is kept in that device’s Keychain and is sent only to OpenSubtitles.</p>

<h2>Trailers, AirPlay and Chromecast</h2>
<p>Trailers are shown by YouTube, which then receives your IP address and may show advertising. When you send a film to a TV with AirPlay or Chromecast, that device receives the address of the stream, which may contain your login, and fetches the film itself. A film that a Chromecast cannot read goes through your iPhone or iPad instead. Google and Apple handle this under their own terms. To find a Chromecast the app asks for permission to look around your local network.</p>

<h2>Svala Server</h2>
<p>Svala Server is optional and runs on a computer of your own. If you use it, the app sends it your library, protected with a password that you choose. Recordings are ordered with the channel’s address, which may contain your login. We have no access to any of it.</p>

<h2>Children</h2>
<p>A child’s profile works like the others. The time a child has watched is counted on the device and follows through your own iCloud. The child sees how much is left of the day. We receive none of it.</p>

<h2>This website</h2>
<p>There are no cookies, no analytics and nothing fetched from other companies on this website. It is hosted by GitHub, which logs visitors’ IP addresses for security reasons.</p>

<h2>Your rights</h2>
<p>Since we keep nothing about you, there is usually nothing to hand out, correct or delete. If you have written to us you can ask to see the correspondence or have it deleted. You can also complain to the data protection authority where you live. In Sweden that is Integritetsskyddsmyndigheten.</p>

<h2>Changes</h2>
<p>If Svala begins to handle information in another way, this page is changed first, with a new date at the top. Questions go to {MAIL}.</p>
'''),
)

SV = dict(
    support=dict(
        title='Support. Svala', h1='Support',
        description='Så kommer du igång med Svala på Apple TV, iPhone och iPad, svar på vanliga frågor och hur du når oss.',
        lead=f'Är det något som inte fungerar, eller undrar du något? Titta här först, eller skriv till {MAIL}. Vi svarar normalt inom en eller två arbetsdagar.',
        body='''
<h2 id="start">Kom igång</h2>
<ol>
<li><strong>Ha uppgifterna framme.</strong> Du behöver en egen TV-tjänst eller spellista. Leverantören ger dig antingen en inloggning (serveradress, användarnamn och lösenord) eller en M3U-länk.</li>
<li><strong>Lägg till den på en enhet.</strong> Svala frågar första gången du öppnar appen. Senare finns samma sak under Inställningar, Lägg till källa. Det är lättast att skriva på en iPhone.</li>
<li><strong>Låt iCloud göra resten.</strong> Är dina enheter inloggade på samma Apple-konto, med iCloud på? Då följer källan, dina listor och din plats med till de andra av sig själva.</li>
</ol>

<h2 id="questions">Vanliga frågor</h2>
<details><summary>Ingår det några kanaler i Svala?</summary><p>Nej. Svala är en spelare. Den tillhandahåller, lagrar och säljer inga kanaler, filmer, serier eller spellistor. Du lägger till en tjänst eller lista som du har rätt att använda.</p></details>
<details><summary>Kan ni tipsa om en leverantör?</summary><p>Nej. Vi har ingen koppling till någon leverantör och kan inte hjälpa till med abonnemang, lösenord eller vilka kanaler som ingår. Det gör leverantören.</p></details>
<details><summary>Går det att prova utan en egen tjänst?</summary><p>Ja. Välj Testa demo första gången du öppnar appen. Då öppnas ett litet testbibliotek som redan ligger på enheten, så det går även utan nät.</p></details>
<details><summary>Vilka enheter fungerar den på?</summary><p>Apple TV med tvOS 17.4 eller senare, iPhone med iOS 17.4 eller senare och iPad med iPadOS 17.4 eller senare.</p></details>
<details><summary>Vilka sorters listor kan jag använda?</summary><p>En inloggning av typen Xtream Codes, en M3U-länk eller en direkt strömlänk. På iPhone och iPad kan du också öppna en M3U-fil. En TV-guide i formatet XMLTV läses in tillsammans med listan, och du kan lägga till egna guider, upp till sex sammanlagt.</p></details>
<details><summary>Min källa syns inte på Apple TV</summary><p>Kontrollera att båda enheterna är inloggade på samma Apple-konto och att iCloud är på för Svala. Öppna Inställningar i Svala, sedan Säkerhetskopia och synk och iCloud-synk. Där står när enheten synkade senast. Första gången kan ta någon minut. Hade båda enheterna redan ett eget bibliotek frågar Svala vilket du vill behålla.</p></details>
<details><summary>Inget spelas, eller bilden stannar</summary><ul><li>Prova en annan kanal eller film. Är det bara en som inte fungerar ligger felet oftast hos leverantören.</li><li>Används kontot på en annan enhet? Många leverantörer tillåter en eller två strömmar åt gången.</li><li>Uppdatera källan i Inställningar, så att Svala har de senaste adresserna.</li><li>Prova en annan spelare under Inställningar, Uppspelning, Spelarmotor.</li></ul></details>
<details><summary>TV-guiden är tom eller visar fel tider</summary><p>Öppna källan i Inställningar och sedan Programguider och kanalkopplingar. Där står när varje guide hämtades och vilka kanaler som saknar program. Du kan lägga till en egen guide, koppla en kanal till rätt guide och flytta dess tider.</p></details>
<details><summary>Varför går vissa program inte att spela in?</summary><p>Svala spelar in från leverantörens arkiv, som ofta kallas catch-up. Kanaler utan arkiv kräver Svala Server, ett litet program för en egen dator, som inte har släppts än. På programmets sida står vad som gäller.</p></details>
<details><summary>Kan jag ladda ner filmer?</summary><p>Ja, på iPhone och iPad. Öppna filmen eller avsnittet och välj Ladda ner. Finns det flera versioner ser du först hur stor varje är, och du kan ta en hel säsong på en gång. En Apple TV får inte spara stora filer, så där finns inga nedladdningar.</p></details>
<details><summary>Jag har glömt PIN-koden</summary><p>På en iPhone eller iPad kan du använda Face ID, Touch ID eller enhetens lösenkod i stället, om det inte har stängts av. Välj sedan en ny PIN-kod under Inställningar, Bibliotek och profiler, Föräldralås. Med iCloud-synk på gäller den nya även på dina andra enheter. Vi kan varken se eller återställa din PIN-kod.</p></details>
<details><summary>Hur tar jag bort allt?</summary><p>Öppna Inställningar i Svala, sedan Hjälp och integritet och Hantera lokala uppgifter. Där raderar du allt på enheten. Gör det innan du avinstallerar appen: iOS kan ha kvar sparade lösenord när en app är borta. Biblioteket i iCloud blir kvar åt dina andra enheter. Det raderar du i Inställningar på en iPhone eller iPad: ditt namn, iCloud, Lagring och sedan Svala. Efter det slutar Svala att synka och lägger inte tillbaka det.</p></details>

<h2 id="write">Skriv till oss</h2>
<p>Berätta vad du gjorde, vad du väntade dig och vad som hände i stället. Enheten och versionen hjälper också. Versionen står längst ner i Inställningar.</p>
<p><strong>Skicka aldrig ditt lösenord eller hela adressen till din spellista.</strong> Adressen innehåller ofta din inloggning. Vi behöver ingetdera för att hjälpa dig.</p>
'''),
    privacy=dict(
        title='Integritetspolicy. Svala', h1='Integritet',
        description='Vad Svala sparar på din enhet, vad som skickas och till vem. Inget konto, ingen reklam, ingen statistik.',
        lead='Kort sagt: vi vet inte vem du är eller vilken tjänst du använder, och vi sparar inget om vad du tittar på. Här är den långa versionen. Den gäller appen Svala och den här webbplatsen. Senast ändrad den 23 december 2026.',
        body=f'''
<h2>Vad vi samlar in</h2>
<p>Inget om dig. Det finns inget konto, ingen reklam och ingen statistik i Svala. Appen skickar oss varken din tittarhistorik, dina källor eller kraschrapporter. Vad den frågar oss om står längre ner, under fakta om filmer, serier och sport.</p>
<p>Skriver du till {MAIL} får vi din adress och det du skriver. Vi använder det för att svara dig och raderar det när det inte behövs längre.</p>

<h2>Vad som stannar på din enhet</h2>
<p>Dina källor med inloggningar, profiler, listor, historik, inställningar och PIN-kod ligger i enhetens nyckelring. Kanallistan, guiden och filmfakta ligger i en krypterad cache. Affischer och logotyper sparas som vanliga bildfiler, som systemet kan ta bort. Filmer och inspelningar som du laddar ner ligger inne i appen och följer inte med i enhetens säkerhetskopior. På en Apple TV kan hemskärmen visa det du har börjat på.</p>
<p>Du kan radera allt i appen under Inställningar, Hjälp och integritet, Hantera lokala uppgifter.</p>

<h2>iCloud</h2>
<p>När iCloud-synk är på, och det är den från början, finns en kopia av ditt bibliotek i din egen privata iCloud-databas: källor med inloggningar, profiler, listor, historik, inställningar och PIN-koden, som är förvrängd. Vi kan inte öppna den. Apple krypterar den på vägen och på sina servrar, men den är inte totalsträckskrypterad. Synken går att stänga av på varje enhet under Säkerhetskopia och synk. Kopian i iCloud raderar du i Inställningar på en iPhone eller iPad: ditt namn, iCloud, Lagring och sedan Svala. Efter det slutar Svala att synka, tills du slår på synken igen.</p>

<h2>Din TV-tjänst</h2>
<p>När du lägger till en källa, tittar, laddar ner eller spelar in talar enheten direkt med den server som du eller din leverantör har valt. Leverantören ser din IP-adress, din inloggning och vad du ber om. Strömmen passerar aldrig vår server. Börjar adressen med http och inte https skickas både inloggningen och strömmen okrypterat. Det är leverantörens val, och bra att känna till.</p>

<h2>Fakta om filmer, serier och sport</h2>
<p>För att hitta affischer, handling, skådespelare och resultat frågar Svala en liten server som vi har hos Cloudflare. Den skickar frågan vidare till TMDB för filmer och serier, till TheIntroDB, IntroDB, AniSkip och ARM för när intron börjar och slutar och till TheSportsDB för sport. Frågan innehåller titeln eller dess nummer, året och språket. När du använder Sök innehåller den det du skriver. Den innehåller aldrig ditt namn, din källa eller din inloggning. Appen frågar om titlarna i ditt bibliotek, inte bara dem du öppnar.</p>
<p>Servern ser din IP-adress, som alla servrar gör. För att stoppa missbruk räknar den anropen från en adress och från en enhet, en minut i taget. Den sparar svaren i upp till 30 dagar för att kunna ge dem igen, men inte vem som frågade. Den loggar att ett anrop nekades och varför, men inte vad som frågades eller av vem. För att bara den riktiga appen ska kunna använda servern går Apple i god för din enhet med App Attest. Det säger oss inget om vem du är.</p>
<p>Svarar inte vår server frågar appen TheSportsDB själv. Bilderna kommer från TMDB, TheSportsDB, Wikipedia och adresserna i din lista, och de servrarna ser din IP-adress. Wikipedia och Wikidata får en skådespelares namn när TMDB saknar något om personen.</p>
<p>Du kan stänga av filmfakta under Inställningar, Bibliotek och profiler, Filmdata och betyg. Då kommer uppgifter om skådespelare bara från Wikipedia och Wikidata. Sport hämtas ändå.</p>

<h2>Undertexter</h2>
<p>När du letar efter undertexter frågar appen OpenSubtitles.com direkt efter titeln, säsongen, avsnittet och språken du har valt. Loggar du in med ett eget konto hos OpenSubtitles ligger lösenordet i den enhetens nyckelring och skickas bara till OpenSubtitles.</p>

<h2>Trailrar, AirPlay och Chromecast</h2>
<p>Trailrar visas av YouTube, som då får din IP-adress och kan visa reklam. När du skickar en film till en TV med AirPlay eller Chromecast får den enheten strömmens adress, som kan innehålla din inloggning, och hämtar filmen själv. En film som en Chromecast inte kan läsa går i stället genom din iPhone eller iPad. Google och Apple hanterar det enligt sina egna villkor. För att hitta en Chromecast ber appen om lov att söka i ditt lokala nätverk.</p>

<h2>Svala Server</h2>
<p>Svala Server är frivillig och körs på en egen dator. Använder du den skickar appen ditt bibliotek dit, skyddat med ett lösenord som du väljer. Inspelningar beställs med kanalens adress, som kan innehålla din inloggning. Vi har ingen tillgång till något av det.</p>

<h2>Barn</h2>
<p>En barnprofil fungerar som de andra. Tiden ett barn har tittat räknas på enheten och följer med genom ditt eget iCloud. Barnet ser hur mycket som är kvar av dagen. Vi får inget av det.</p>

<h2>Den här webbplatsen</h2>
<p>Här finns inga kakor, ingen statistik och inget som hämtas från andra företag. Webbplatsen ligger hos GitHub, som loggar besökares IP-adresser av säkerhetsskäl.</p>

<h2>Dina rättigheter</h2>
<p>Eftersom vi inte sparar något om dig finns det oftast inget att lämna ut, rätta eller radera. Har du skrivit till oss kan du be att få se mejlen eller få dem raderade. Du kan också klaga hos Integritetsskyddsmyndigheten.</p>

<h2>Ändringar</h2>
<p>Om Svala börjar hantera uppgifter på ett annat sätt ändras den här sidan först, med ett nytt datum överst. Frågor går till {MAIL}.</p>
'''),
)
