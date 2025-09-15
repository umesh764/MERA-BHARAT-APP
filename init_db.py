import os
import sqlite3
from werkzeug.security import generate_password_hash

# Define base directory and database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_dir = os.path.join(BASE_DIR, "Database")
os.makedirs(db_dir, exist_ok=True)

db_path = os.path.join(db_dir, "database.db")

def initialize_database():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Search items table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS search_items(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            query TEXT,
            UNIQUE(title, url)
            
        )
    """)

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            identifier TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    # 🔐 Login history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS login_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            login_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Sample users with hashed passwords
    cursor.execute("INSERT OR IGNORE INTO users (identifier, password) VALUES (?, ?)",
                   ("admin@example.com", generate_password_hash("admin123")))
    cursor.execute("INSERT OR IGNORE INTO users (identifier, password) VALUES (?, ?)",
                   ("9876543210", generate_password_hash("pass1")))

    # Sample search data (optional)
    sample_data = [
    ("Google", "https://www.google.com"),
    ("YouTube", "https://www.youtube.com"),
    ("Bharat Sarkar", "https://www.india.gov.in"),
    ("OpenAI", "https://www.openai.com"),
    ("Flipkart", "https://www.flipkart.com"),
    ("Amazon India", "https://www.amazon.in"),
    ("IRCTC", "https://www.irctc.co.in"),
    ("Paytm", "https://www.paytm.com"),
    ("Aadhaar", "https://uidai.gov.in"),
    ("Income Tax Portal", "https://www.incometax.gov.in"),
    ("CBSE", "https://www.cbse.gov.in"),
    ("UPSC", "https://www.upsc.gov.in"),
    ("MyGov", "https://www.mygov.in"),
    ("National Digital Library", "https://ndl.iitkgp.ac.in"),
    ("Digilocker", "https://www.digilocker.gov.in"),
    ("India Post", "https://www.indiapost.gov.in"),
    ("BHIM UPI", "https://www.bhimupi.org.in"),
    ("Swachh Bharat", "https://swachhbharat.mygov.in"),
    ("CoWIN", "https://www.cowin.gov.in"),
    ("MakeMyTrip", "https://www.makemytrip.com"),
    ("Zomato", "https://www.zomato.com"),
    ("Swiggy", "https://www.swiggy.com"),
    ("LinkedIn", "https://www.linkedin.com"),
    ("Facebook", "https://www.facebook.com"),
    ("Twitter (X)", "https://www.twitter.com"),
    ("Instagram", "https://www.instagram.com"),
    ("Quora", "https://www.quora.com"),
    ("Wikipedia", "https://www.wikipedia.org"),
    ("Stack Overflow", "https://stackoverflow.com"),
    ("GitHub", "https://www.github.com"),
    ("Coursera", "https://www.coursera.org"),
    ("Khan Academy", "https://www.khanacademy.org"),
    ("GeeksforGeeks", "https://www.geeksforgeeks.org"),
    ("Jio Mobile Recharge", "https://www.jio.com/en-in/recharge"),
    ("Airtel", "https://www.airtel.in"),
    ("BSNL", "https://www.bsnl.co.in"),
    ("Property Tax", "https://propertytax.india.gov.in"),
    ("Bhumi Abhilekh Maharashtra", "https://mahabhulekh.maharashtra.gov.in"),
    ("GST Portal", "https://www.gst.gov.in"),
    ("Free Job Alerts", "https://www.freejobalert.com"),
    ("MCA", "https://www.mca.gov.in"),
    ("Khan Academy", "https://www.khanacademy.org"),
    ("Nagpur Municipal Corporation (NMC)", "https://www.nmcnagpur.gov.in"),
    ("Muthoot Finance Payment/Login", "https://www.muthootfinance.com/payments"),
    ("Sharda Auto", "https://shardaauto.in/"), 
    ("Mesho", "https://mesho.com/"), 
    ("Shardashree Ispat Limited", "https://shardashreeispat.com/"),
    ("Google Photos", "https://photos.google.com"),
    ("Google Maps", "https://maps.google.com"),
    ("Gmail", "https://mail.google.com"),
    ("Punjab National Bank", "https://www.pnbindia.in"),
    ("Bank of Baroda", "https://www.bankofbaroda.in"),
    ("Canara Bank", "https://www.canarabank.com"),
    ("Union Bank of India", "https://www.unionbankofindia.co.in"),
    ("Indian Bank", "https://www.indianbank.in"),
    ("Bank of India", "https://www.bankofindia.co.in"),
    ("UCO Bank", "https://www.ucobank.com"),
    ("Punjab & Sind Bank", "https://www.psbindia.com"),
    ("Bank of Maharashtra", "https://www.bankofmaharashtra.in"),
    ("Central Bank of India", "https://www.centralbankofindia.co.in"),
    ("HDFC Bank", "https://www.hdfcbank.com"),
    ("ICICI Bank", "https://www.icicibank.com"),
    ("Axis Bank", "https://www.axisbank.com"),
    ("Kotak Mahindra Bank", "https://www.kotak.com"),
    ("IndusInd Bank", "https://www.indusind.com"),
    ("Yes Bank", "https://www.yesbank.in"),
    ("IDFC FIRST Bank", "https://www.idfcfirstbank.com"),
    ("RBL Bank", "https://www.rblbank.com"),
    ("Federal Bank", "https://www.federalbank.co.in"),
    ("South Indian Bank", "https://www.southindianbank.com"),
    ("City Union Bank", "https://www.cityunionbank.com"),
    ("Karnataka Bank", "https://www.karnatakabank.com"),
    ("AU Small Finance Bank", "https://www.aubank.in"),
    ("Equitas Small Finance Bank", "https://www.equitasbank.com"),
    ("Ujjivan Small Finance Bank", "https://www.ujjivansfb.in"),
    ("Jana Small Finance Bank", "https://www.janabank.com"),
    ("Suryoday Small Finance Bank", "https://www.suryodaybank.com"),
    ("Cosmos Co-operative Bank, Nagpur", "https://www.cosmosbank.com"),
    ("Saraswat Co-operative Bank, Nagpur", "https://www.saraswatbank.com"),
    ("NDTV", "https://www.ndtv.com"),
    ("Times of India", "https://timesofindia.indiatimes.com"),
    ("India Today", "https://www.indiatoday.in"),
    ("ABP News", "https://www.abplive.com"),
    ("Zee News", "https://zeenews.india.com"),
    ("RTI Online", "https://rtionline.gov.in"),
    ("EPFO (Provident Fund)", "https://www.epfindia.gov.in"),
    ("National Voter Service Portal", "https://www.nvsp.in"),
    ("National Emergency Number - 112", "https://112.gov.in"),
    ("Delhi Police", "https://delhipolice.gov.in"),
    ("Mumbai Police", "https://mumbaipolice.gov.in"),
    ("Ambulance Services (EMRI 108)", "https://www.emri.in"),
    ("NDRF (Disaster Response)", "https://ndrf.gov.in"),
    ("Ayushman Bharat", "https://pmjay.gov.in"),
    ("National Health Mission", "https://nhm.gov.in"),
    ("Ministry of Social Justice", "https://socialjustice.gov.in"),
    ("NCPCR (Child Rights)", "https://ncpcr.gov.in"),
    ("India Gov", "https://www.india.gov.in"),
    ("PM India", "https://www.pmindia.gov.in"),
    ("MyGov", "https://www.mygov.in"),
    ("Ambulance (108)", "108"),
    ("Child Helpline", "1098"), 
    ("Fire Brigade", "101"),
    ("NIC Service Desk", "1800‑111‑555"), 
    ("Public Distribution (PDS) Helpline", "1800‑22‑4950"), 
    ("Social Service Branch (SSB)", "0712‑2566628"),
    ("Nagpur City Police", "https://nagpurpolice.gov.in"),
    ("Nagpur Rural Police", "https://nagpurgraminpolice.gov.in"),
    ("Nagpur District Official Website", "https://nagpur.gov.in"),
    ("Maharashtra State Police", "https://www.mahapolice.gov.in"),
    ("Nagpur Traffic Police (Facebook)", "https://www.facebook.com/nagpurtrafficpolice"),
    ("Nagpur Municipal Corporation (NMC)", "https://www.nmcnagpur.gov.in"),
    ("Maharashtra Government Portal", "https://www.maharashtra.gov.in"),
    ("Nagpur Metro Rail", "https://www.metrorailnagpur.com/"),
    ("RTO Nagpur (Transport Department)", "https://transport.maharashtra.gov.in"),
    ("Nagpur District Disaster Management", "https://nagpur.gov.in/disaster-management"),
    ("Nagpur Election Office", "https://ceo.maharashtra.gov.in"),
    ("Aaj Tak", "https://www.aajtak.in"),
    ("Star Sports", "https://www.starsports.com"),
    ("SonyLIV Sports", "https://www.sonyliv.com/sports"),
    ("FanCode", "https://www.fancode.com"),
    ("JioCinema Sports", "https://www.jiocinema.com/sports"),
    ("Tata Motors", "https://www.tatamotors.com"),
    ("Mahindra", "https://www.mahindra.com"),
    ("Maruti Suzuki", "https://www.marutisuzuki.com"),
    ("Bajaj Auto", "https://www.bajajauto.com"),
    ("Ashok Leyland", "https://www.ashokleyland.com"),
    ("MIDC Nagpur", "https://midcindia.org/Pages/Industrial_Area?did=13"),
    ("MIHAN (Nagpur SEZ)", "https://www.mihanindia.org"),
    ("BBC News", "https://www.bbc.com/news"),
    ("Reuters", "https://www.reuters.com"),
    ("Jagran", "https://www.jagran.com"),
    ("Amar Ujala", "https://www.amarujala.com"),
    ("News18 Hindi", "https://hindi.news18.com"),
    ("Zee News Hindi", "https://zeenews.india.com/hindi"),
    ("CNN", "https://edition.cnn.com"),
    ("Sony Sports", "https://www.sonyliv.com/sports"),
    ("Cricbuzz", "https://www.cricbuzz.com"),
    ("Business Today", "https://www.businesstoday.in"),
    ("AutoCar India", "https://www.autocarindia.com"),
    ("Economic Times", "https://economictimes.indiatimes.com"),
    ("Dainik Bhaskar", "https://www.bhaskar.com"), 
    ("Dainik Divya Marathi", "https://www.divyamarathi.bhaskar.com"),
    ("Saamana", "https://www.saamana.com"),
    ("The Hitavada", "https://www.thehitavada.com"),
    ("OYO Rooms", "https://www.oyorooms.com"),
    ("Goibibo Hotels", "https://www.goibibo.com/hotels/"),
    ("MakeMyTrip Hotels", "https://www.makemytrip.com/hotels/"),
    ("Booking.com", "https://www.booking.com"),
    ("Agoda", "https://www.agoda.com"),
    ("redBus", "https://www.redbus.in"),
    ("AbhiBus", "https://www.abhibus.com"),
    ("MakeMyTrip Bus", "https://www.makemytrip.com/bus-tickets/"),
    ("Goibibo Bus", "https://www.goibibo.com/bus/"),
    ("ConfirmTkt", "https://www.confirmtkt.com"),
    ("RailYatri", "https://www.railyatri.in"),
    ("IndiGo", "https://www.goindigo.in"),
    ("Air India", "https://www.airindia.com"),
    ("SpiceJet", "https://www.spicejet.com"),
    ("Vistara", "https://www.airvistara.com"),
    ("Goibibo Flights", "https://www.goibibo.com/flights/"),
    ("MakeMyTrip Flights", "https://www.makemytrip.com/flights/"),
    ("Cleartrip Flights", "https://www.cleartrip.com/flights"),
    ("Thrillophilia", "https://www.thrillophilia.com"),
    ("Yatra", "https://www.yatra.com"),
    ("Thomas Cook India", "https://www.thomascook.in"),
    ("Pune Smart City", "https://www.punesmartcity.in/"),
    ("MapMyIndia Maps", "https://maps.mapmyindia.com/"),
    ("Nagpur Municipal Corporation", "https://www.nmcnagpur.gov.in/"),
    ("MahaOnline Services", "https://mahaonline.gov.in/"),
    ("Traffic Updates (Nagpur Police)", "https://nagpurpolice.gov.in/"),
    ("Public Grievance Portal", "https://pgportal.gov.in/"),
    ("Aaple Sarkar", "https://aaplesarkar.mahaonline.gov.in/"),
    ("UMANG App Portal", "https://web.umang.gov.in/"),
    ("Cyber Crime Reporting Portal (India)", "https://cybercrime.gov.in/"),
    ("Indian Computer Emergency Response Team (CERT-In)", "https://www.cert-in.org.in/"),
    ("Cyber Dost (MHA’s Cyber Safety Twitter)", "https://twitter.com/cyberdost"),
    ("Digital Police Portal", "https://digitalpolice.gov.in/"),
    ("Ministry of Home Affairs", "https://www.mha.gov.in/"),
    ("Cyber Swachhta Kendra", "https://www.cyberswachhtakendra.gov.in/"),
    ("Information Security Education and Awareness (ISEA)", "https://www.isea.gov.in/"),
    ("Data Privacy Resources (MeitY)", "https://www.meity.gov.in/data-privacy"),
    ("National Critical Information Infrastructure Protection Centre (NCIIPC)", "https://nciipc.gov.in/"),
    ("Interpol Cybercrime Unit", "https://www.interpol.int/en/Crimes/Cybercrime"),
    ("ETV Bharat - National Portal", "https://www.etvbharat.com/"),
    ("ETV Bharat Hindi", "https://www.etvbharat.com/hindi/national"),
    ("ETV Bharat Marathi", "https://www.etvbharat.com/marathi/maharashtra"),
    ("ETV Bharat English", "https://www.etvbharat.com/english/national"),
    ("ETV Bharat Uttar Pradesh", "https://www.etvbharat.com/hindi/uttar-pradesh"),
    ("ETV Bharat Madhya Pradesh", "https://www.etvbharat.com/hindi/madhya-pradesh"),
    ("ETV Bharat Rajasthan", "https://www.etvbharat.com/hindi/rajasthan"),
    ("ETV Bharat Bihar", "https://www.etvbharat.com/hindi/bihar"),
    ("ETV Bharat Chhattisgarh", "https://www.etvbharat.com/hindi/chhattisgarh"),
    ("ETV Bharat Telangana", "https://www.etvbharat.com/telugu/telangana"),
    ("ETV Bharat Andhra Pradesh", "https://www.etvbharat.com/telugu/andhra-pradesh"),
    ("ETV Bharat Tamil Nadu", "https://www.etvbharat.com/tamil/tamil-nadu"),
    ("ETV Bharat Kerala", "https://www.etvbharat.com/malayalam/kerala"),
    ("ETV Bharat Maharashtra", "https://www.etvbharat.com/marathi/maharashtra"),
    ("SBI Official Website", "https://www.sbi.co.in/"),
    ("SBI Internet Banking (Personal)", "https://retail.onlinesbi.sbi/"),
    ("SBI Internet Banking (Corporate)", "https://corp.onlinesbi.sbi/"),
    ("YONO SBI (Login Page)", "https://www.sbiyono.sbi/"),
    ("SBI NRI Services", "https://sbi.co.in/web/nri/home"),
    ("SBI Online Nomination Update", "https://www.onlinesbi.sbi/personal/nomination"),
    ("SBI Credit Card Services", "https://www.sbicard.com/"),
    ("IGR Maharashtra", "https://igrmaharashtra.gov.in/"),
    ("Netflix", "https://www.netflix.com"),
    ("Spotify", "https://www.spotify.com"),
    ("Twitch", "https://www.twitch.tv"),
    ("Hulu", "https://www.hulu.com"),
    ("Amazon Prime Video", "https://www.primevideo.com"),
    ("Disney+", "https://www.disneyplus.com"),
    ("Apple Music", "https://music.apple.com"),
    ("SoundCloud", "https://www.soundcloud.com"),
    ("Gaana", "https://www.gaana.com","music", "hindi", "mp3", "ganna"),
    ("JioSaavn", "https://www.jiosaavn.com", "music", "hindi", "mp3", "ganna"),
    ("Wynk Music", "https://wynk.in/music", "music", "mp3", "hindi"),
    ("PagalWorld", "https://www.pagalworld.com", "mp3", "download", "ganna", "hindi"),
    ("DJMaza", "https://www.djmaza.live", "mp3", "remix", "download"),
    ("MX Player", "https://www.mxplayer.in", "video", "movies", "mp4", "download"),
    ("Hotstar", "https://www.hotstar.com", "video", "movies", "series", "mp4"),
    ("e-Shram", "https://eshram.gov.in", "government", "labour", "workers", "india"),
    ("National Scholarship Portal", "https://scholarships.gov.in", "government", "scholarship", "students", "india"),
    ("GeM (Govt e-Marketplace)", "https://gem.gov.in", "government", "marketplace", "procurement", "india"),
    ("Passport Seva", "https://www.passportindia.gov.in", "government", "passport", "documents", "travel"),
    ("RBI", "https://www.rbi.org.in", "government", "finance", "banking", "india"),
    ("AIIMS Nagpur", "https://aiimsnagpur.edu.in"),
    ("Orange City Hospital", "https://www.orangehospitals.com"),
    ("Wockhardt Hospital Nagpur", "https://www.wockhardthospitals.com/hospitals/nagpur"),
    ("Le Meridien Nagpur", "https://www.marriott.com/en-us/hotels/naglm-le-meridien-nagpur"),
    ("Radisson Blu Nagpur", "https://www.radissonhotels.com/en-us/hotels/radisson-blu-nagpur"),
    ("Hotel Centre Point", "https://www.hotelcentrepoint.in"),
    ("KIMS Kingsway Hospital", "https://www.kimskingsway.com"),
    ("Seven Star Hospital Nagpur", "https://sevenstarhospitals.com"),
    ("The Pride Hotel Nagpur", "https://www.pridehotel.com/nagpur"),
    ("Tuli Imperial Hotel Nagpur", "https://www.tulihotels.com/tuli-imperial-nagpur/"),
    ("Ginger Hotel Nagpur", "https://www.gingerhotels.com/ginger-nagpur"),
    ("NeuroGen Brain & Spine Institute Nagpur", "https://www.neurogenbsi.com"),
    ("VNIT Nagpur", "https://vnit.ac.in"),
    ("IIT Nagpur (IIMN Campus)", "https://www.iimnagpur.ac.in"),
    ("Tata Trusts - Tata Medical Center", "https://tmc.gov.in"),
    ("Nagpur Krishi Vibhag", "https://www.mahaagri.gov.in"),
    ("Maharashtra Animal Husbandry Department", "https://mahahp.gov.in"),
    ("Nagpur Zilla Parishad", "https://nagpur.gov.in"),
    ("Nagpur Municipal Corporation", "https://www.nmcnagpur.gov.in"),
    ("Department of Agriculture, Maharashtra", "https://krishi.maharashtra.gov.in"),
    ("Hotel Centre Court", "https://hotelcentrecourt.com"),
    ("Hotel Centre One", "https://hotelcentreone.com"),
    ("Hotel Sai Plaza", "https://www.hotelsaiplaza.com"),
    ("Hotel Sun City", "https://www.hotelsuncitynagpur.com"),
    ("Hotel Blue Moon", "https://www.hotelbluemoonnagpur.com"),
    ("Hotel Chanakya", "https://www.hotelchanakya.com"),
    ("Hotel Radhika", "https://hotelradhika.com"),
    ("Hotel Hardeo", "https://www.hotelhardeo.com"),
    ("Hotel Skylark", "https://www.makemytrip.com/hotels/hotel_skylark_nagpur-details-nagpur.html"),
    ("Hotel Sunny International", "https://www.hotelsunnyinternational.com"),
    ("Hotel Woodlands", "https://www.hotelwoodlandsnagpur.com"),
    ("Regenta Central Hotel & Convention Centre Nagpur", "https://www.regentahotels.com/central-nagpur"),
    ("MTDC Nagpur", "https://www.maharashtratourism.gov.in"),
    ("Urban Hermitage", "https://urbanhermitage.com"),
    ("Hotel Sarja", "https://www.hotelsarja.com"),
    ("Taj Mahal, Agra", "https://www.tajmahal.gov.in"),
    ("Jaipur - City Palace", "https://rajasthan.gov.in/tourism"),
    ("Kerala Backwaters", "https://www.keralatourism.org"),
    ("Goa Beaches", "https://www.goa-tourism.com"),
    ("Varanasi Ghats", "https://varanasi.nic.in"),
    ("Delhi India Gate", "https://delhi.gov.in"),
    ("Hampi Ruins", "https://karnatakatourism.org"),
    ("Mysore Palace", "https://mysoretourism.in"),
    ("Rishikesh", "https://uttarakhandtourism.gov.in"),
    ("Leh Ladakh", "https://leh.nic.in"),
    ("Eiffel Tower, Paris", "https://www.toureiffel.paris/en"),
    ("Great Wall of China", "https://www.travelchinaguide.com/china_great_wall/"),
    ("Colosseum, Rome", "https://parcocolosseo.it/en/"),
    ("Machu Picchu, Peru", "https://www.peru.travel/en/what-to-do/machu-picchu"),
    ("Statue of Liberty, USA", "https://www.nps.gov/stli/index.htm"),
    ("Sydney Opera House, Australia", "https://www.sydneyoperahouse.com"),
    ("Christ the Redeemer, Rio de Janeiro", "https://cristoredentoroficial.com.br"),
    ("Taj Mahal, India", "https://www.tajmahal.gov.in"),
    ("Santorini, Greece", "https://www.visitgreece.gr/islands/cyclades/santorini/"),
    ("Banff National Park, Canada", "https://www.pc.gc.ca/en/pn-np/ab/banff"),
    ("Great Wall of China", "https://en.wikipedia.org/wiki/Great_Wall_of_China"),
    ("Petra, Jordan", "https://en.wikipedia.org/wiki/Petra"),
    ("Christ the Redeemer, Brazil", "https://en.wikipedia.org/wiki/Christ_the_Redeemer_(statue)"),
    ("Chichen Itza, Mexico", "https://en.wikipedia.org/wiki/Chichen_Itza"),
    ("Roman Colosseum, Italy", "https://en.wikipedia.org/wiki/Colosseum"),
    ("Grand Canyon, USA", "https://en.wikipedia.org/wiki/Grand_Canyon"),
    ("Great Barrier Reef, Australia", "https://en.wikipedia.org/wiki/Great_Barrier_Reef"),
    ("Mount Everest, Nepal/China", "https://en.wikipedia.org/wiki/Mount_Everest"),
    ("Aurora Borealis (Northern Lights)", "https://en.wikipedia.org/wiki/Aurora"),
    ("Victoria Falls, Zambia/Zimbabwe", "https://en.wikipedia.org/wiki/Victoria_Falls"),
    ("Galápagos Islands, Ecuador", "https://en.wikipedia.org/wiki/Galápagos_Islands"),
    ("Harbor of Rio de Janeiro, Brazil", "https://en.wikipedia.org/wiki/Guanabara_Bay"),
    ("Ha Long Bay, Vietnam", "https://en.wikipedia.org/wiki/Hạ_Long_Bay"),
    ("Afghanistan", "https://en.wikipedia.org/wiki/Afghanistan"),
    ("India", "https://en.wikipedia.org/wiki/India"),
    ("United States", "https://en.wikipedia.org/wiki/United_States"),
    ("France", "https://en.wikipedia.org/wiki/France"),
    ("Japan", "https://en.wikipedia.org/wiki/Japan"),
    ("Brazil", "https://en.wikipedia.org/wiki/Brazil"),
    ("Australia", "https://en.wikipedia.org/wiki/Australia"),
    ("Canada", "https://en.wikipedia.org/wiki/Canada"),
    ("Germany", "https://en.wikipedia.org/wiki/Germany"),
    ("United Kingdom", "https://en.wikipedia.org/wiki/United_Kingdom"),
    ("Russia", "https://en.wikipedia.org/wiki/Russia"),
    ("Google Translate", "https://translate.google.com"),
    ("Microsoft Translator", "https://www.bing.com/translator"),
    ("DeepL Translator", "https://www.deepl.com/translator"),
    ("Yandex Translate", "https://translate.yandex.com"),
    ("Reverso Context", "https://context.reverso.net/translation"),
    ("PROMT Translator", "https://www.online-translator.com"),
    ("Babylon Translator", "https://www.babylon-software.com/translation/"),
    ("Linguee", "https://www.linguee.com"),
    ("iTranslate", "https://www.itranslate.com"),
    ("Translate.com", "https://www.translate.com"),
    ("Collins Dictionary Translator", "https://www.collinsdictionary.com/translator"),
    ("SYSTRAN Translate", "https://www.systransoft.com/lp/translate/"),
    ("WordReference Translator", "https://www.wordreference.com"),
    ("Memsource", "https://www.memsource.com"),
    ("Z-Library", "https://z-lib.org"),
    ("DocDownloader", "https://www.docdownloader.com"),
    ("Open Library", "https://openlibrary.org"),
    ("Library Genesis", "http://libgen.is"),
    ("Internet Archive", "https://archive.org/details/texts"),
    ("Google Scholar", "https://scholar.google.com"),
    ("ManyBooks", "https://manybooks.net"),
    ("Free-eBooks.net", "https://www.free-ebooks.net"),
    ("Project Gutenberg", "https://www.gutenberg.org"),
    ("PDF Search Engine", "https://www.pdfsearchengine.org"),
    ("Bookboon", "https://bookboon.com"),
    ("Scribd", "https://www.scribd.com"),
    ("PDF Drive", "https://www.pdfdrive.com"),
    ("Dr. Rajesh Gupta - Cardiologist", "https://www.wockhardthospitals.com/nagpur/doctor/rajesh-gupta"),
    ("Dr. Neha Sharma - Dermatologist", "https://www.orangehospitals.com/doctor/neha-sharma"),
    ("Dr. Anil Verma - Neurologist", "https://www.aiimsnagpur.edu.in/department/neurology"),
    ("Dr. Suresh Patil - Orthopedic Surgeon", "https://www.kimskingsway.com/doctor/suresh-patil"),
    ("Dr. Priya Joshi - Pediatrician", "https://www.orangehospitals.com/doctor/priya-joshi"),
    ("Dr. Manoj Deshmukh - ENT Specialist", "https://www.wockhardthospitals.com/nagpur/doctor/manoj-deshmukh"),
    ("Dr. Kavita Rao - Gynecologist", "https://www.orangehospitals.com/doctor/kavita-rao"),
    ("Dr. Sameer Kulkarni - General Surgeon", "https://www.aiimsnagpur.edu.in/department/surgery"),
    ("Dr. Sheetal Patankar - Endocrinologist", "https://www.kimskingsway.com/doctor/sheetal-patankar"),
    ("Dr. Vinod More - Urologist", "https://www.wockhardthospitals.com/nagpur/doctor/vinod-more"),
    ("Mahatma Gandhi", "https://en.wikipedia.org/wiki/Mahatma_Gandhi"),
    ("Sachin Tendulkar", "https://en.wikipedia.org/wiki/Sachin_Tendulkar"),
    ("APJ Abdul Kalam", "https://en.wikipedia.org/wiki/A._P._J._Abdul_Kalam"),
    ("Narendra Modi", "https://en.wikipedia.org/wiki/Narendra_Modi"),
    ("Lata Mangeshkar", "https://en.wikipedia.org/wiki/Lata_Mangeshkar"),
    ("Holi", "https://en.wikipedia.org/wiki/Holi"),
    ("Home Decor Ideas - Houzz", "https://www.houzz.com/photos/home-decor"),
    ("Home Decoration Tips - Better Homes & Gardens", "https://www.bhg.com/decorating/"),
    ("Interior Design Ideas - Architectural Digest", "https://www.architecturaldigest.com/section/interior-design"),
    ("DIY Home Decor - The Spruce", "https://www.thespruce.com/diy-home-decor-ideas-4164796"),
    ("Home Decoration Ideas - Pinterest", "https://www.pinterest.com/search/pins/?q=home%20decoration%20ideas"),
    ("Shah Rukh Khan - Wikipedia", "https://en.wikipedia.org/wiki/Shah_Rukh_Khan"),
    ("Priyanka Chopra - Official Website", "https://www.priyankachopra.com"),
    ("Amitabh Bachchan - Official Website", "https://amitabhbachchan.com"),
    ("Deepika Padukone - Instagram", "https://www.instagram.com/deepikapadukone"),
    ("Virat Kohli - Instagram", "https://www.instagram.com/virat.kohli"),
    ("Alia Bhatt - Wikipedia", "https://en.wikipedia.org/wiki/Alia_Bhatt"),
    ("Salman Khan - Wikipedia", "https://en.wikipedia.org/wiki/Salman_Khan"),
    ("Ranveer Singh - Instagram", "https://www.instagram.com/ranveersingh"),
    ("LIC - Life Insurance Corporation of India", "https://www.licindia.in"),
    ("MSRTC - Maharashtra State Road Transport Corporation", "https://www.msrtc.maharashtra.gov.in"),
    ("Mahadalit Vikas Mission - Bihar", "https://state.bihar.gov.in/scstwelfare/CitizenHome.html"),
    ("Electricity - MSEDCL (Maharashtra)", "https://www.mahadiscom.in"),
    ("Electricity - TANGEDCO (Tamil Nadu)", "https://www.tangedco.org"),
    ("Electricity - BSES Delhi", "https://www.bsesdelhi.com"),
    ("Water Bill - Nagpur Municipal Corporation", "https://www.nmcnagpur.gov.in"),
    ("Water Bill - Delhi Jal Board", "https://djb.gov.in"),  # ✅ yahan comma add kiya gaya hai
    ("HP Gas Booking", "https://myhpgas.in"),
    ("Indane Gas Booking", "https://cx.indianoil.in"),
    ("Bharat Gas Booking", "https://www.ebharatgas.com"),
    ("Gas Subsidy Status - PAHAL", "https://mylpg.in"),
    ("Fuel Prices - Indian Oil", "https://iocl.com/products/PetrolDieselPrices.aspx"),
    ("Fuel Prices - Bharat Petroleum", "https://www.bharatpetroleum.in"),
    ("Fuel Prices - Hindustan Petroleum", "https://www.hindustanpetroleum.com"),
    ("Digital Payment - UMANG App Portal", "https://web.umang.gov.in"),
    ("BBPS - NPCI Bill Payment", "https://www.bharatbillpay.com"),
    ("Vaishno Devi Temple", "https://www.maavaishnodevi.org"),
    ("Tirupati Balaji Temple", "https://www.tirumala.org"),
    ("Kashi Vishwanath Temple, Varanasi", "https://www.shrikashivishwanath.org"),
    ("Somnath Temple, Gujarat", "https://somnath.org"),
    ("Shirdi Sai Baba Temple", "https://www.sai.org.in"),
    ("Badrinath Temple", "https://badrinath-kedarnath.gov.in"),
    ("Kedarnath Temple", "https://badrinath-kedarnath.gov.in"),
    ("Jagannath Temple, Puri", "https://www.shreejagannatha.in/"),
    ("Golden Temple (Harmandir Sahib)", "https://www.goldentempleamritsar.org"),
    ("Takht Sri Patna Sahib", "https://www.patnasahib.org"),
    ("Hazur Sahib, Nanded", "https://www.hazursahib.com"),
    ("Ajmer Sharif Dargah", "https://ajmerdargah.com"),
    ("Haji Ali Dargah, Mumbai", "https://www.hajialidargah.in"),
    ("Jama Masjid, Delhi", "https://delhitourism.gov.in/delhitourism/tourist_place/jama_masjid.jsp"),
    ("Velankanni Church, Tamil Nadu", "https://www.vailankannishrine.net"),
    ("Basilica of Bom Jesus, Goa", "https://www.goatourism.gov.in/destinations/churches/basilica-of-bom-jesus"),
    ("Mahabodhi Temple, Bodh Gaya", "https://bodhgayatemple.com"),
    ("Sarnath, Uttar Pradesh", "https://upstdc.co.in/sarnath"),
    ("Shikharji, Jharkhand", "https://en.wikipedia.org/wiki/Shikharji"),
    ("Palitana Temples, Gujarat", "https://en.wikipedia.org/wiki/Palitana_temples"),
    ("Shirdi Sai Baba Temple", "https://www.sai.org.in"),
    ("Pandharpur Vitthal Mandir", "https://vitthalrukminimandir.org"),
    ("Siddhivinayak Temple, Mumbai", "https://www.siddhivinayak.org"),
    ("Trimbakeshwar Shiva Temple", "https://trimbakeshwartrust.com"),
    ("Bhimashankar Jyotirlinga", "https://bhimashankar.in"),
    ("Tuljabhavani Temple, Tuljapur", "https://www.tuljabhavaniofficial.org"),
    ("Renuka Devi Temple, Mahur", "https://en.wikipedia.org/wiki/Mahur,_Maharashtra"),
    ("Jejuri Khandoba Temple", "https://en.wikipedia.org/wiki/Jejuri"),
    ("Grishneshwar Jyotirlinga, Aurangabad", "https://en.wikipedia.org/wiki/Grishneshwar_Jyotirlinga_Temple"),
    ("Mangi-Tungi Jain Temple", "https://en.wikipedia.org/wiki/Mangi-Tungi"),
    ("Kumbhoj Bahubali, Kolhapur", "https://en.wikipedia.org/wiki/Kumbhoj"),
    ("Deekshabhoomi, Nagpur", "https://en.wikipedia.org/wiki/Deekshabhoomi"),
    ("Mount Mary Church, Mumbai", "https://en.wikipedia.org/wiki/Mount_Mary_Church,_Bandra"),
    ("Shri Gajanan Maharaj Sansthan, Shegaon", "https://www.gajananmaharaj.org"),
    ("Tirumala Tirupati Devasthanams (TTD)", "https://www.tirumala.org"),
    ("Swami Samarth Sansthan Akkalkot", "https://www.swamisamarth.com"),
    ("Sant Tukaram Maharaj Sansthan Dehu", "https://dehusansthan.org"),
    ("Sant Dnyaneshwar Maharaj Samadhi Mandir, Alandi", "https://en.wikipedia.org/wiki/Alandi"),
    ("Vaishno Devi Shrine Board", "https://www.maavaishnodevi.org"),
    ("Amarnath Yatra - Shrine Board", "https://www.shriamarnathjishrine.com"),
    ("CARE Super Specialty Hospital, Nagpur", "https://www.carehospitals.com/hospital-detail/care-super-specialty-hospital-nagpur"),
    ("Ramji Shamji Pohewala - Sitabuldi", "/pages/pohewala.html"),
    ("Haldiram's", "/pages/haldiram_sitabuldi"),
    ("Groww", "https://groww.in"),
    ("Kuvera", "https://kuvera.in"),
    ("ET Money", "https://www.etmoney.com"),
    ("INDmoney", "https://www.indmoney.com"),
    ("Angel One", "https://www.angelone.in"),
    ("5Paisa", "https://www.5paisa.com"),
    ("Moneycontrol Mutual Funds", "https://www.moneycontrol.com/mutualfundindia"),
    ("Fisdom", "https://fisdom.com"),
    ("Groww - Stocks & Mutual Funds", "https://groww.in"),
    ("Kuvera - Direct Mutual Funds", "https://kuvera.in"),
    ("ET Money - Mutual Funds & Loans", "https://www.etmoney.com"),
    ("INDmoney - Wealth Management", "https://www.indmoney.com"),
    ("Angel One - Brokerage & MFs", "https://www.angelone.in"),
    ("5Paisa - Mutual Funds Zero Commission", "https://www.5paisa.com"),
    ("Moneycontrol - MF Data & Tools", "https://www.moneycontrol.com/mutualfundindia"),
    ("Fisdom - Stocks, IPOs & MFs", "https://fisdom.com"),
    ("Rediff Money - Live Stocks & Mutual Funds", "https://money.rediff.com"),
    ("Rediff MoneyWiz - Portfolio & Watchlist", "https://portfolio.rediff.com"),
    ("ChatGPT - AI Assistant by OpenAI", "https://chatgpt.com"),
    ("Apple", "https://www.apple.com"),
    ("CVS Health", "https://cvshealth.com"),
    ("UnitedHealth Group", "https://www.unitedhealthgroup.com"),
    ("Alphabet (Google)", "https://www.abc.xyz"),  # या https://www.google.com
    ("Exxon Mobil", "https://corporate.exxonmobil.com"),
    ("AT&T", "https://www.att.com"),
    ("Costco Wholesale", "https://www.costco.com"),
    ("Procter & Gamble", "https://us.pg.com"),
    ("PepsiCo", "https://www.pepsico.com"),
    ("FedEx", "https://www.fedex.com"),
    ("Goldman Sachs", "https://www.goldmansachs.com"),
    ("Morgan Stanley", "https://www.morganstanley.com"),
    ("Cisco", "https://www.cisco.com"),
    ("Reddit", "https://www.reddit.com"),
    ("WhatsApp", "https://www.whatsapp.com"),
    ("Bing", "https://www.bing.com"),
    ("Reliance Industries", "https://www.ril.com"),
    ("TCS", "https://www.tcs.com"),
    ("HDFC Bank", "https://www.hdfcbank.com"),
    ("Bharti Airtel", "https://www.airtel.in"),
    ("Infosys", "https://www.infosys.com"),
    ("ITC Limited", "https://www.itcportal.com"),
    ("Larsen & Toubro (L&T)", "https://www.larsentoubro.com"),
    ("HCL Technologies", "https://www.hcltech.com"),
    ("NSE (National Stock Exchange)", "https://www.nseindia.com"),
    ("Aditya Birla Group", "https://www.adityabirla.com"),
    ("Shapoorji Pallonji Group", "https://www.shapoorjipallonji.com"),
    ("JSW Group", "https://www.jsw.in"),
    ("Wadia Group", "https://www.wadiagroup.com"),
    ("Tata Group - Corporate Conglomerate", "https://www.tata.com"),
    ("OP Jindal Group - Steel & Power Conglomerate", "https://www.opjems.com/about_opj_grp.html"),
    ("BC Jindal Group - Packaging, Energy, Steel", "https://www.jindalgroup.com"),
    ("Jindal Stainless - Stainless Steel Maker", "https://www.jindalstainless.com"),
    ("Jindal Steel Ltd", "https://www.jindalsteel.com"),
    ("Kotak Mahindra Bank", "https://www.kotak.com"),
    ("Wipro", "https://www.wipro.com"),
    ("Hindustan Unilever (HUL)", "https://www.hul.co.in"),
    ("UltraTech Cement", "https://www.ultratechcement.com"),
    ("Maruti Suzuki", "https://www.marutisuzuki.com"),
    ("Bajaj Auto", "https://www.bajajauto.com"),
    ("Asian Paints", "https://www.asianpaints.com"),
    ("Titan Company", "https://www.titancompany.in"),
    ("JSW Group", "https://www.jsw.in"),
    ("Wadia Group", "https://www.wadiagroup.com"),
    ("Shapoorji Pallonji Group", "https://www.shapoorjipallonji.com"),
    ("Murugappa Group", "https://www.murugappa.com"),
    ("OP Jindal Group", "https://www.opjems.com/about_opj_grp.html"),
    ("Jindal Stainless", "https://www.jindalstainless.com"),
    ("Jindal Steel Ltd", "https://www.jindalsteel.com"),
    ("Serum Institute of India", "https://www.seruminstitute.com"),
    ("Zerodha", "https://www.zerodha.com"),
    ("Dream11", "https://www.dream11.com"),
    ("Zoho Corporation", "https://www.zoho.com"),
    ("Razorpay", "https://www.razorpay.com"),
    ("Parle", "https://www.parleproducts.com"),
    ("Office Box Sharda", "https://officebox.sharda.co/"),  # अलग कंपनी के लिए साफ नाम
    ("TripJack - B2B Travel Platform", "https://www.tripjack.com"),
    ("The Khurana Tours & Travels", "https://www.thekhuranatoursandtravels.com"),
    ("Sanjay Heritage Tours (Jaipur)", "https://sanjayheritagetour.com"),
    ("Sanjay Travels (Indore) - Bus Booking", "https://www.sanjaytravels.com/"),
    ("Sanjay Tour and Travel (Jaipur)", "https://sanjaytravel.in/"),
    ("Sanjay Tours & Travels (Visa & Flight Support)", "https://www.sanjaytravelassist.com/"),
    ("Jagirdar Express / Jagirdar Travels", "https://www.jagirdarexpress.com/"),
    ("Jagirdar Express / Jagirdar Travels", "https://www.jagirdarexpress.com/"),
    ("खजुराहो मंदिर समूह - Madhya Pradesh Tourism", "https://www.mptourism.com/"),
    ("बृहदीश्वर मंदिर - Tamil Nadu Tourism", "https://www.tamilnadutourism.tn.gov.in/"),
    ("ताज महल - Archaeological Survey of India", "https://asi.nic.in/"),
    ("सांची स्तूप - Archaeological Survey of India", "https://asi.nic.in/"),
    ("कोणार्क सूर्य मंदिर - Odisha Tourism", "https://odishatourism.gov.in/"),
    ("बदामी गुफा मंदिर - Karnataka Tourism", "https://karnatakatourism.org/"),
    ("एलोरा गुफाएं - Maharashtra Tourism", "https://www.maharashtratourism.gov.in/"),
    ("हमायूँ का मकबरा - Delhi Tourism", "https://delhitourism.gov.in/"),
    ("मीनाक्षी अम्मान मंदिर, मदुरै - Tamil Nadu Tourism", "https://www.tamilnadutourism.tn.gov.in/"),
    ("रामेश्वरम मंदिर - Tamil Nadu Tourism", "https://www.tamilnadutourism.tn.gov.in/"),
    ("खजुराहो नृत्य समारोह - Madhya Pradesh Tourism", "https://www.mptourism.com/"),
    ("हंपी मंदिर समूह - Karnataka Tourism", "https://karnatakatourism.org/"),
    ("OfficeBOX - Sharda University", "https://officebox.sharda.co/"),
    ("Sharda E-Zone", "https://ezone.sharda.ac.in/"),
    ("Sharda Online Support (SOULS)", "https://souls.shardaonline.ac.in/"),
    ("Sharda Academic Portal", "https://academicportal.sharda.ac.in/"),
    ("Sharda Student Portal", "https://student.sharda.ac.in/"),
    ("Sharda University Official Website", "https://www.sharda.ac.in/"),
    ("Sharda University IT Services", "https://www.sharda.ac.in/campuslife/itservices"),
    ("PM Kisan Samman Nidhi", "https://pmkisan.gov.in/"),
    ("National Rural Livelihood Mission (NRLM) - महिला सशक्तिकरण", "https://aajeevika.gov.in/"),
    ("Mahila E-Haat (महिला उद्यमिता)", "https://mahilaehaat-rmk.gov.in/"),
    ("Pradhan Mantri Awaas Yojana (PMAY) - ग्रामीण आवास योजना", "https://pmayg.nic.in/"),
    ("Deendayal Antyodaya Yojana - राष्ट्रीय ग्रामीण आजीविका मिशन", "https://aajeevika.gov.in/"),
    ("Stand Up India (लघु उद्योग और महिला उद्यमिता)", "https://www.standupmitra.in/"),
    ("National Scheduled Castes Finance and Development Corporation (NSFDC)", "https://nsfdc.nic.in/"),
    ("Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA)", "https://nrega.nic.in/"),
    ("Weather.com", "https://www.weather.com"),
    ("LinkedIn", "https://www.linkedin.com"),
    ("IRCTC Rail Ticketing", "https://www.irctc.co.in"),               #  Top railway ticketing portal :contentReference[oaicite:0]{index=0}
    ("Indian Railways (gov)", "https://indianrail.gov.in"),            #  Official Indian Railways site :contentReference[oaicite:1]{index=1}
    ("India Post", "https://www.indiapost.gov.in"),                    #  Postal service site :contentReference[oaicite:2]{index=2}
    ("Delhivery", "https://www.delhivery.com"),                        #  Major logistics provider :contentReference[oaicite:3]{index=3}
    ("RedBus", "https://www.redbus.in"),                               #  Online bus booking portal :contentReference[oaicite:4]{index=4}
    ("Blue Dart", "https://www.bluedart.com"),                         #  Express logistics service :contentReference[oaicite:5]{index=5}
    ("Shiprocket", "https://www.shiprocket.in"),                       #  E‑commerce shipping aggregator :contentReference[oaicite:6]{index=6}
    ("AbhiBus", "https://www.abhibus.com"),                            #  Bus booking site :contentReference[oaicite:7]{index=7}
    ("DTDC", "https://www.dtdc.in"),                                   #  Courier & logistics network :contentReference[oaicite:8]{index=8}
    ("Shadowfax", "https://www.shadowfax.in"),                         #  Quick commerce & hyperlocal delivery :contentReference[oaicite:9]{index=9}
    ("Ekart Logistics", "https://www.ekartlogistics.com"),             #  E‑commerce logistics arm of Flipkart :contentReference[oaicite:10]{index=10}
    ("Trainman", "https://www.trainman.in"),                           #  Train status & booking info platform :contentReference[oaicite:11]{index=11}
    ("RailYatri", "https://www.railyatri.in"),                         #  Indian rail travel info & bookings :contentReference[oaicite:12]{index=12}
    ("ERail", "https://www.erail.in"),                                 #  Railway travel planner tool :contentReference[oaicite:13]{index=13}
    ("Urban Mass Transit Company (UMTC)", "https://www.umtc.co.in"),   #  Urban transport consultancy :contentReference[oaicite:14]{index=14}
    ("Meru Cabs", "https://www.meru.in"),                              #  Taxi-hailing service in India :contentReference[oaicite:15]{index=15}
    ("Allcargo Logistics", "https://www.allcargologistics.com"),       #  Multimodal transport & logistics :contentReference[oaicite:16]{index=16}
    ("Mahashtra STRTC (MSRTC)", "https://msrtc.maharashtra.gov.in/"),# State-run bus service portal :contentReference[oaicite:17]{index=17}
    ("Himachal Road Transport (HRTC)", "https://www.hrtchp.com"),       # State-run bus service of HP :contentReference[oaicite:18]{index=18}
    ("Vahak", "https://www.vahak.in"),                                # Freight marketplace app :contentReference[oaicite:19]{index=19}
    ("Porter", "https://www.porter.in"),                              # Intra-city logistics app :contentReference[oaicite:20]{index=20}
    ("BlackBuck", "https://www.blackbuck.com"),                        # Trucking marketplace for FTL :contentReference[oaicite:21]{index=21}
    ("NoBroker Transport", "https://www.nobroker.in"),                 # Packers & movers platform :contentReference[oaicite:22]{index=22}
    ("Gati (now Allcargo Gati)", "https://www.gati.com"),              # Express distribution services :contentReference[oaicite:23]{index=23}
    ("TCI (Transport Corp of India)", "https://www.tcil.com"),         # Large logistics company :contentReference[oaicite:24]{index=24}
    ("SafeExpress", "https://www.safexpress.com"),                     # Express logistics & 3PL provider :contentReference[oaicite:25]{index=25}
    ("AAJ Swift", "https://www.aajswift.com"),                         # LTL transport services :contentReference[oaicite:26]{index=26}
    ("VRL Logistics", "https://www.vrlgroup.com"),
    ("Scribd", "https://www.scribd.com"),
    ("Instructure (Canvas LMS)", "https://www.instructure.com"),
    ("Udemy", "https://www.udemy.com"),
    ("Pw.live", "https://pw.live"),
    ("Duolingo", "https://www.duolingo.com"),
    ("Coursera", "https://www.coursera.org"),
    ("edX", "https://www.edx.org"),
    ("FutureLearn", "https://www.futurelearn.com"),
    ("Khan Academy", "https://www.khanacademy.org"),
    ("Alison", "https://www.alison.com"),
    ("Byju's", "https://byjus.com"),
    ("Unacademy", "https://unacademy.com"),
    ("Doubtnut", "https://doubtnut.com"),
    ("Indian Institute of Science (IISc), Bengaluru", "https://www.iisc.ac.in"),
    ("Jawaharlal Nehru University (JNU), New Delhi", "https://www.jnu.ac.in"),
    ("Jamia Millia Islamia, New Delhi", "https://www.jmi.ac.in"),
    ("Manipal Academy of Higher Education (MAHE), Manipal", "https://manipal.edu"),
    ("Banaras Hindu University (BHU), Varanasi", "https://www.bhu.ac.in"),
    ("University of Delhi (DU), New Delhi", "http://www.du.ac.in"),
    ("Amrita Vishwa Vidyapeetham, Coimbatore", "https://www.amrita.edu"),
    ("Aligarh Muslim University (AMU), Aligarh", "https://www.amu.ac.in"),
    ("Jadavpur University, Kolkata", "http://www.jadavpuruniversity.ac.in"),
    ("Vellore Institute of Technology (VIT), Vellore", "https://www.vit.ac.in"),
    ("Banaras Hindu University (BHU), Varanasi", "https://www.bhu.ac.in"),
    ("Indian Institute of Science (IISc), Bengaluru", "https://www.iisc.ac.in"),
    ("IIT Bombay", "https://www.iitb.ac.in"),
    ("IIT Delhi", "https://www.iitd.ac.in"),
    ("IIT Kharagpur", "https://www.iitkgp.ac.in"),
    ("IIT Madras", "https://www.iitm.ac.in"),
    ("University of Delhi (DU), New Delhi", "http://www.du.ac.in"),
    ("University of Hyderabad", "https://www.uohyd.ac.in"),
    ("Birla Institute of Technology & Science (BITS), Pilani", "https://www.bits-pilani.ac.in"),
    ("Manipal Academy of Higher Education (MAHE), Manipal", "https://manipal.edu"),
    ("O. P. Jindal Global University, Sonipat", "https://jgu.edu.in"),
    ("Shiv Nadar University, Greater Noida", "https://www.snu.edu.in"),
    ("Indira Gandhi National Open University (IGNOU)", "https://ignou.ac.in"),
    ("University of Rajasthan", "http://www.uniraj.ac.in"),
    ("Indian Institute of Science (IISc), Bengaluru", "https://www.iisc.ac.in"),
    ("Jawaharlal Nehru University (JNU), New Delhi", "https://www.jnu.ac.in"),
    ("Jamia Millia Islamia, New Delhi", "https://www.jmi.ac.in"),
    ("Manipal Academy of Higher Education (MAHE), Manipal", "https://manipal.edu"),
    ("Banaras Hindu University (BHU), Varanasi", "https://www.bhu.ac.in"),
    ("University of Delhi (DU), New Delhi", "http://www.du.ac.in"),
    ("Amrita Vishwa Vidyapeetham, Coimbatore", "https://www.amrita.edu"),
    ("Aligarh Muslim University (AMU), Aligarh", "https://www.amu.ac.in"),
    ("Jadavpur University, Kolkata", "http://www.jadavpuruniversity.ac.in"),
    ("Vellore Institute of Technology (VIT), Vellore", "https://www.vit.ac.in"),
    ("Indira Gandhi National Open University (IGNOU)", "https://ignou.ac.in"),
    ("University of Rajasthan", "http://www.uniraj.ac.in"),
    ("University of Mumbai", "http://mu.ac.in"),
    ("Savitribai Phule Pune University", "http://www.unipune.ac.in"),
    ("Dr. Babasaheb Ambedkar Marathwada University, Aurangabad", "http://www.bamu.ac.in"),
    ("Shivaji University, Kolhapur", "http://www.unishivaji.ac.in"),
    ("Sant Gadge Baba Amravati University", "http://www.sgbau.ac.in"),
    ("Tilak Maharashtra Vidyapeeth, Pune", "http://www.tmv.edu.in"),
    ("Vasantrao Naik Marathwada Krishi Vidyapeeth, Parbhani", "http://www.vnmkv.ac.in"),
    ("Mahatma Phule Krishi Vidyapeeth, Rahuri", "http://www.mpkv.ac.in"),
    ("Dr. D. Y. Patil Vidyapeeth, Pune", "https://www.dpu.edu.in"),
    ("NMIMS University, Mumbai", "https://www.nmims.edu"),
    ("COEP (College of Engineering, Pune)", "https://www.coep.org.in"),
    ("VJTI (Veermata Jijabai Technological Institute), Mumbai", "https://vjti.ac.in"),
    ("IIT Bombay", "https://www.iitb.ac.in"),
    ("KJ Somaiya College of Engineering, Mumbai", "https://kjsce.somaiya.edu"),
    ("Sir J. J. College of Architecture, Mumbai", "https://sjcarch.org"),
    ("Grant Medical College, Mumbai", "https://grantmcghmc.edu.in"),
    ("B.J. Medical College, Pune", "https://www.bjgmcpune.com"),
    ("Lokmanya Tilak Municipal Medical College, Mumbai", "https://ltmmchmumbai.in"),
    ("Seth Gordhandas Sunderdas Medical College, Mumbai", "https://gsmc.edu.in"),
    ("Government Medical College, Aurangabad", "https://gmcaurangabad.org.in"),
    ("Dr. Vasantrao Pawar Medical College, Nashik", "https://www.vnmkv.ac.in"),
    ("Mahatma Gandhi Institute of Medical Sciences, Sevagram", "https://mgims.ac.in"),
    ("College of Engineering, Pune (COEP)", "https://www.coep.org.in"),
    ("Veermata Jijabai Technological Institute (VJTI), Mumbai", "https://vjti.ac.in"),
    ("Government College of Engineering, Aurangabad", "https://gcoea.ac.in"),
    ("Government Polytechnic, Mumbai", "https://mpolice.gov.in"),  # Note: Just example link
    ("Dr. Babasaheb Ambedkar Technological University, Lonere", "https://dbatu.ac.in"),
    ("Shivaji University, Kolhapur", "http://www.unishivaji.ac.in"),
    ("Sant Gadge Baba Amravati University", "http://www.sgbau.ac.in"),
    ("Rashtrasant Tukadoji Maharaj Nagpur University", "https://www.nagpuruniversity.ac.in"),
    ("Ramdev Baba Vishwavidyalaya", "https://ramdevbabauniversity.in"),
    ("G H Raisoni College of Engineering", "https://www.gec.ac.in"),
    ("Shri Ramdeobaba College of Engineering and Management", "https://srcem.ac.in"),
    ("Government Medical College, Nagpur","https://gmcnagpur.org/"),
    ("Institute of Science, Nagpur", "https://science.nagpuruniversity.ac.in"),
    ("Dr. Ambedkar College, Nagpur", "https://www.dacn.in/"),
    ("Government College of Pharmacy, Nagpur", "http://gcponline.in/"),
    ("Dr. D.Y. Patil Institute of Pharmaceutical Sciences and Research, Pune", "https://www.dypip.edu.in/"),
    ("Mumbai University - Institute of Chemical Technology (ICT), Mumbai", "https://www.ictmumbai.edu.in/"),
    ("L. J. Institute of Pharmacy, Ahmedabad", "https://ljinstitutes.org/ljip/"),
    ("Poona College of Pharmacy, Pune", "http://poona.edu/poona-college-of-pharmacy/"),
    ("Sinhgad Institute of Pharmaceutical Sciences, Pune", "https://sinhgad.edu/sinhgad-school-of-pharmacy/"),
    ("Rashtrasant Tukadoji Maharaj Nagpur University - Pharmacy Department", "https://www.nagpuruniversity.ac.in/"),
    ("Jamia Hamdard, New Delhi - Faculty of Pharmacy", "https://jamiahamdard.edu/"),
    ("NIPER (National Institute of Pharmaceutical Education and Research), Mohali", "https://niper.gov.in/"),
    ("Manipal College of Pharmaceutical Sciences, Manipal", "https://manipal.edu/mcpharma.html"),
    ("Cipla", "https://www.cipla.com/"),
    ("Sun Pharmaceutical Industries", "https://www.sunpharma.com/"),
    ("Dr. Reddy's Laboratories", "https://www.drreddys.com/"),
    ("Divi's Laboratories", "https://www.divislabs.com/"),
    ("Lupin Limited", "https://www.lupin.com/"),
    ("Aurobindo Pharma", "https://www.aurobindo.com/"),
    ("Cadila Healthcare (Zydus)", "https://www.zyduslife.com/"),
    ("Torrent Pharmaceuticals", "https://www.torrentpharma.com/"),
    ("Glenmark Pharmaceuticals", "https://www.glenmarkpharma.com/"),
    ("Biocon", "https://www.biocon.com/"),
    ("Medisys Pharma", "http://medisyspharma.com/"),
    ("Vijay Pharma Traders", "http://vijaypharmatraders.com/"),
    ("Global Pharma Traders", "http://globalpharmatraders.in/"),
    ("Pharma Sales India", "http://pharmasalesindia.in/"),
    ("Bio Sales Solutions", "http://biosalessolutions.com/"),
    ("Medico Remedies", "https://medicoremedies.com/"),
    ("MediPlus Traders", "http://mediplustraders.in/"),
    ("HealthCare Traders", "http://healthcaretraders.in/"),
    ("Alkem Laboratories Distributor", "https://www.alkemlabs.com/"),
    ("MedPlus Distributor", "https://www.medplusmart.com/"),
    ("Apollo Pharmacy Distributor", "https://www.apollopharmacy.in/"),
    ("PharmaNet Distributor", "https://www.pharmanetindia.com/"),
    ("Cipla", "https://www.cipla.com/"),
    ("Sun Pharmaceutical Industries", "https://www.sunpharma.com/"),
    ("Dr. Reddy's Laboratories", "https://www.drreddys.com/"),
    ("Lupin Limited", "https://www.lupin.com/"),
    ("Aurobindo Pharma", "https://www.aurobindo.com/"),
    ("Microsoft", "https://www.microsoft.com"),
    ("Apple", "https://www.apple.com"),
    ("Adobe", "https://www.adobe.com"),
    ("IBM", "https://www.ibm.com"),
    ("Oracle", "https://www.oracle.com"),
    ("JPMorgan Chase", "https://www.jpmorganchase.com"),
    ("Goldman Sachs", "https://www.goldmansachs.com"),
    ("HDFC Bank", "https://www.hdfcbank.com"),
    ("RBI (India)", "https://www.rbi.org.in"),
    ("PayPal", "https://www.paypal.com"),
    ("Harvard University", "https://www.harvard.edu"),
    ("IIT Bombay", "https://www.iitb.ac.in"),
    ("Oxford University", "https://www.ox.ac.uk"),
    ("MIT", "https://www.mit.edu"),
    ("Stanford", "https://www.stanford.edu"),
    ("ISRO", "https://www.isro.gov.in"),
    ("NASA", "https://www.nasa.gov"),
    ("CERN", "https://home.cern"),
    ("SpaceX", "https://www.spacex.com"),
    ("ESA", "https://www.esa.int"),
    ("AliExpress", "https://www.aliexpress.com"),
    ("eBay", "https://www.ebay.com"),
    ("Pinterest", "https://www.pinterest.com"),
    ("Dropbox", "https://www.dropbox.com"),
    ("Twitch", "https://www.twitch.tv"),
    ("Canva", "https://www.canva.com"),
    ("Coursera", "https://www.coursera.org"),
    ("Udemy", "https://www.udemy.com"),
    ("GitHub", "https://github.com"),
    ("GitLab", "https://gitlab.com"),
    ("Medium", "https://medium.com"),
    ("The Guardian", "https://www.theguardian.com"),
    ("The New York Times", "https://www.nytimes.com"),
    ("Myntra", "https://www.myntra.com"),
    ("Snapdeal", "https://www.snapdeal.com"),
    ("AliBaba", "https://www.alibaba.com"),
    ("Paytm", "https://www.paytm.com"),
    ("PhonePe", "https://www.phonepe.com"),
    ("Uber", "https://www.uber.com"),
    ("Ola", "https://www.olacabs.com"),
    ("Airbnb", "https://www.airbnb.com"),
    ("BookMyShow", "https://in.bookmyshow.com"),
    ("BSNL", "https://www.bsnl.co.in"),
    ("Naukri", "https://www.naukri.com"),
    ("LinkedIn Jobs", "https://www.linkedin.com/jobs"),
    ("Indeed", "https://www.indeed.com"),
    ("Monster India", "https://www.monsterindia.com"),
    ("Freepik", "https://www.freepik.com"),
    ("Pixabay", "https://www.pixabay.com"),
    ("Pexels", "https://www.pexels.com"),
    ("Yahoo Mail", "https://mail.yahoo.com"),
    ("ProtonMail", "https://proton.me"),
    ("Zoho Mail", "https://www.zoho.com/mail"),
    ("Crunchbase", "https://www.crunchbase.com"),
    ("edX", "https://www.edx.org"),
    ("Brilliant", "https://www.brilliant.org"),
    ("Skillshare", "https://www.skillshare.com"),
     ("WebMD", "https://www.webmd.com"),
    ("Mayo Clinic", "https://www.mayoclinic.org"),
    ("Healthline", "https://www.healthline.com"),
    ("Apollo Hospitals", "https://www.apollohospitals.com"),
    ("AIIMS Delhi", "https://www.aiims.edu"),
    ("1mg (Tata)", "https://www.1mg.com"),
    ("Domino's", "https://www.dominos.co.in"),
    ("Pizza Hut", "https://www.pizzahut.co.in"),
    ("Internshala", "https://www.internshala.com"),
    ("Ajio", "https://www.ajio.com"),
    ("Nykaa", "https://www.nykaa.com"),
    ("Tata CLiQ", "https://www.tatacliq.com"),
    ("Snapdeal", "https://www.snapdeal.com"),
    ("Reliance Digital", "https://www.reliancedigital.in"),
    ("Faasos", "https://www.faasos.com"),
    ("Rebel Foods", "https://www.rebelfoods.com"),
    ("Airtel", "https://www.airtel.in"),
    ("Vi (Vodafone Idea)", "https://www.myvi.in"),
    ("BSNL", "https://www.bsnl.co.in"),
    ("RedBus", "https://www.redbus.in"),
    ("AbhiBus", "https://www.abhibus.com"),
    ("Paytm", "https://www.paytm.com"),
    ("PhonePe", "https://www.phonepe.com"),
    ("Mobikwik", "https://www.mobikwik.com"),
    ("Razorpay", "https://www.razorpay.com"),
    ("CRED", "https://www.cred.club"),
    ("Shine", "https://www.shine.com"),
    ("Voot", "https://www.voot.com"),
    ("Alt Balaji", "https://www.altbalaji.com"),
    ("Vedantu", "https://www.vedantu.com"),
    ("Toppr", "https://www.toppr.com"),
    ("1mg (Tata)", "https://www.1mg.com"),
    ("NetMeds", "https://www.netmeds.com"),
    ("PharmEasy", "https://pharmeasy.in"),
    ("Croma", "https://www.croma.com"),
    ("Tata CliQ Electronics", "https://www.tatacliq.com/electronics"),
    ("Best Buy (Global)", "https://www.bestbuy.com"),
    ("Newegg (Global)", "https://www.newegg.com"),
    ("Apple Store India", "https://www.apple.com/in"),
    ("Mi.com India", "https://www.mi.com/in"),
    ("CarWale", "https://www.carwale.com"),         # Car comparisons, prices, news :contentReference[oaicite:0]{index=0}
    ("CarTrade", "https://www.cartrade.com"),       # New & used cars, B2C + B2B services :contentReference[oaicite:1]{index=1}
    ("CARS24", "https://www.cars24.com"),           # Used car marketplace with services :contentReference[oaicite:2]{index=2}
    ("Spinny", "https://www.spinny.com"),           # Certified used car platform (market reference) :contentReference[oaicite:3]{index=3}
    ("Truebil", "https://www.truebil.com"),         # AI-based used car pricing and marketplace :contentReference[oaicite:4]{index=4}
    ("CarDekho", "https://www.cardekho.com"),       # Car reviews, comparisons, launched models :contentReference[oaicite:5]{index=5}
    ("AutoPortal", "https://autoportal.com"),       # New & used cars, reviews, prices :contentReference[oaicite:6]{index=6}
    ("V3Cars", "https://www.v3cars.com"),           # Car news, analysis, variant insights :contentReference[oaicite:7]{index=7}
    ("Carbaazar", "https://www.carbaazar.com"),
    ("CarTrade New Car Launches", "https://www.cartrade.com/new-car-launches/"),        # Updated launch details, prices :contentReference[oaicite:2]{index=2}
    ("AutoPortal New & Used Cars", "https://autoportal.com/"),                          # Broad listings, reviews & tools :contentReference[oaicite:3]{index=3}
    ("ZigWheels New Cars", "https://www.zigwheels.com/newcars"),                         # Upcoming launches and trending cars :contentReference[oaicite:4]{index=4}
    ("Autocar India", "https://www.autocarindia.com/car-news"),                         # News, features, analysis on new cars :contentReference[oaicite:5]{index=5}
    ("CarandBike Launches", "https://www.carandbike.com/new-cars/launches/3"),          # News and reviews on launches :contentReference[oaicite:6]{index=6}
    ("Maruti Suzuki", "https://www.marutisuzuki.com"),
    ("Rolls-Royce", "https://www.rolls-roycemotorcars.com"),
    ("Royal Enfield Bullet", "https://www.royalenfield.com"),
    ("Royal Enfield", "https://www.royalenfield.com"),
    ("Hero MotoCorp", "https://www.heromotocorp.com"),
    ("Bajaj Auto", "https://www.bajajauto.com"),
    ("TVS Motor Company", "https://www.tvsmotor.com"),
    ("Honda Motorcycle & Scooter India", "https://www.honda2wheelersindia.com"),
    ("KTM India", "https://www.ktm.com/in"),
    ("Yamaha Motor India", "https://www.yamaha-motor-india.com"),
    ("Suzuki Motorcycle India", "https://www.suzukimotorcycle.co.in"),
    ("Harley-Davidson India", "https://www.harley-davidson.com/in/en/index.html"),
    ("Kawasaki India", "https://www.kawasaki-india.com"),
    ("Maruti Suzuki", "https://www.marutisuzuki.com"),
    ("Hyundai India", "https://www.hyundai.com/in/en"),
    ("Tata Motors", "https://www.tatamotors.com"),
    ("Mahindra", "https://www.mahindra.com"),
    ("Honda Cars India", "https://www.hondacarindia.com"),
    ("Toyota India", "https://www.toyotabharat.com"),
    ("Kia Motors India", "https://www.kia.com/in"),
    ("Renault India", "https://www.renault.co.in"),
    ("Volkswagen India", "https://www.volkswagen.co.in"),
    ("Ford India (Note: Official operations ended but website still active)", "https://www.india.ford.com"),
    ("Rolls-Royce Motor Cars", "https://www.rolls-roycemotorcars.com"),
    ("BMW India", "https://www.bmw.in"),
    ("Audi India", "https://www.audi.in"),
    ("Mercedes-Benz India", "https://www.mercedes-benz.co.in"),
    ("Jaguar India", "https://www.jaguar.in"),
    ("Land Rover India", "https://www.landrover.in"),
    ("Polycab India", "https://www.polycab.com"),
    ("Havells India", "https://www.havells.com"),
    ("Finolex Cables", "https://www.finolexcables.com"),
    ("KEI Industries", "https://www.kei-ind.com"),
    ("Universal Cables", "https://www.universalcables.com"),
    ("V-Guard Industries", "https://www.vguard.in"),
    ("RR Kabel", "https://www.rrkabel.com"),
    ("Delton Cables", "https://www.deltoncables.com"),
    ("Supreme Cables", "https://www.supremecables.in"),
    ("Lapp India", "https://www.lappindia.com"),
    ("General Cable", "https://www.generalcable.com"),
    ("Prysmian Group", "https://www.prysmiangroup.com"),
    ("Southwire Company", "https://www.southwire.com"),
    ("Nexans", "https://www.nexans.com"),
    ("Belden Inc.", "https://www.belden.com"),
    ("Tata Steel", "https://www.tatasteel.com"),
    ("JSW Steel", "https://www.jsw.in/steel"),
    ("Steel Authority of India Limited (SAIL)", "https://www.sail.co.in"),
    ("Jindal Steel and Power Limited (JSPL)", "https://www.jindalsteelpower.com"),
    ("Essar Steel (Now ArcelorMittal Nippon Steel India)", "https://corporate.arcelormittal.com/our-business/steel-manufacturing/india"),
    ("ArcelorMittal", "https://corporate.arcelormittal.com"),
    ("Rashtriya Ispat Nigam Limited (RINL)", "https://www.vizagsteel.com"),
    ("Bhushan Steel (Now part of Tata Steel)", "https://www.tatasteel.com"),
    ("Electrosteel Steels Limited", "https://www.electrosteelsteel.com"),
    ("Jindal Stainless", "https://www.jindalstainless.com"),
    ("Nippon Steel India", "https://www.nipponsteel.com"),
    ("Monnet Ispat & Energy", "https://www.monnetgroup.com"),
    ("Steel Dynamics Inc. (SDI)", "https://www.steeldynamics.com"),
    ("Nucor Corporation", "https://www.nucor.com"),
    ("United States Steel Corporation (U.S. Steel)", "https://www.ussteel.com"),
    ("Bharat Electronics Limited (BEL)", "https://www.bel-india.in"),
    ("Bharat Petroleum Corporation Limited (BPCL)", "https://www.bharatpetroleum.com"),
    ("Container Corporation of India Limited (CONCOR)", "https://www.concorindia.co.in"),
    ("Engineers India Limited (EIL)", "https://www.engineersindia.com"),
    ("GAIL (India) Limited", "https://www.gailonline.com"),
    ("Hindustan Aeronautics Limited (HAL)", "https://hal-india.co.in"),
    ("Hindustan Petroleum Corporation Limited (HPCL)", "https://www.hindustanpetroleum.com"),
    ("Mahanagar Telephone Nigam Limited (MTNL)", "https://mtnl.in"),
    ("National Aluminium Company Limited (NALCO)", "https://www.nalcoindia.com"),
    ("NBCC (India) Limited", "https://www.nbccindia.in"),
    ("NMDC Limited", "https://www.nmdc.co.in"),
    ("Oil India Limited (OIL)", "https://www.oil-india.com"),
    ("Power Finance Corporation Limited (PFC)", "https://www.pfcindia.com"),
    ("Rail Vikas Nigam Limited (RVNL)", "https://www.rvnl.org"),
    ("Rural Electrification Corporation Limited (REC)", "https://www.recindia.nic.in"),
    ("Shipping Corporation of India (SCI)", "https://www.shipindia.com"),
    ("Bharat Heavy Electricals Limited (BHEL)", "https://www.bhel.com"),
    ("India Tourism Development Corporation (ITDC)", "https://www.itdc.co.in"),
    ("National Fertilizers Limited (NFL)", "https://www.nationalfertilizers.com"),
    ("Coal India Limited (CIL)", "https://www.coalindia.in"),
    ("Neyveli Lignite Corporation (NLC India Limited)", "https://www.nlcindia.in"),
    ("Singareni Collieries Company Limited (SCCL)", "https://scclmines.com"),
    ("Mahanadi Coalfields Limited (MCL)", "https://www.mcl.gov.in"),
    ("Northern Coalfields Limited (NCL)", "https://nclcil.in"),
    ("Western Coalfields Limited (WCL)", "https://westerncoal.nic.in"),
    ("Central Coalfields Limited (CCL)", "https://ccl.gov.in"),
    ("Eastern Coalfields Limited (ECL)", "https://eastcoal.in"),
    ("Central Mine Planning & Design Institute Limited (CMPDIL)", "https://www.cmpdi.co.in"),
    ("NMDC Limited (National Mineral Development Corporation)", "https://www.nmdc.co.in"),
    ("Hindustan Zinc Limited (HZL)", "https://www.hzlindia.com"),
    ("Vedanta Limited", "https://www.vedantalimited.com"),
    ("Tata Steel Mining", "https://www.tatasteel.com/business/steel-and-mining"),
    ("NTPC Limited (National Thermal Power Corporation)", "https://www.ntpc.co.in"),
    ("Power Grid Corporation of India Limited (PGCIL)", "https://www.powergrid.in"),
    ("NHPC Limited (National Hydroelectric Power Corporation)", "https://www.nhpcindia.com"),
    ("Tata Power Company Limited", "https://www.tatapower.com"),
    ("Adani Power", "https://www.adanipower.com"),
    ("Reliance Power", "https://www.reliancepower.co.in"),
    ("Torrent Power", "https://www.torrentpower.com"),
    ("Jindal Power Limited", "https://www.jindalpower.com"),
    ("Damodar Valley Corporation (DVC)", "https://www.dvc.gov.in"),
    ("Maharashtra State Electricity Distribution Company Limited (MSEDCL)", "https://www.mahadiscom.in"),
    ("Kerala State Electricity Board (KSEB)", "https://www.kseb.in"),
    ("Bharat Heavy Electricals Limited (BHEL)", "https://www.bhel.com"),
    ("Solar Energy Corporation of India (SECI)", "https://www.seci.co.in"),
    ("Renew Power", "https://www.renewpower.in"),
    ("Indraprastha Power Generation Company Limited (IPGCL)", "https://www.ipgcl-ppcl.gov.in"),
    ("Jainsons Fasteners Pvt Ltd", "https://jainsonsfsp.com"),
    ("Precision Fasteners", "https://www.precisionfasteners.com"),
    ("Gail Fasteners", "https://www.gailfasteners.com"),
    ("Vijay Fasteners", "https://www.vijayfasteners.com"),
    ("Trident Fasteners", "https://www.tridentfasteners.com"),
    ("Kirloskar Oil Engines Ltd", "https://www.koel.co.in"),
    ("Elecon Engineering Company Ltd", "https://www.elecon.com"),
    ("Harsha Engineers International Ltd", "https://www.harshaengineers.com"),
    ("Laxmi Machine Works Pvt Ltd", "https://www.laxmigroup.in"),
    ("Renold India", "https://www.renold.com"),
    ("SKF India Ltd", "https://www.skf.com/in"),
    ("Timken India", "https://www.timken.com/en-in"),
    ("NBC Bearings", "https://www.nbcbearings.com"),
    ("Schneider Electric India (Bearings & Mechanical)", "https://www.se.com/in/en/"),
    ("Schaeffler India (FAG Bearings)", "https://www.schaeffler.com/internet/in/index.html"),
    ("Endurance Technologies Ltd", "https://www.endurancegroup.com"),
     ("MRF Tyres", "https://www.mrftyres.com"),
    ("Apollo Tyres", "https://www.apollotyres.com"),
    ("JK Tyre & Industries Ltd", "https://www.jktyre.com"),
    ("CEAT Tyres", "https://www.ceat.com"),
    ("Bridgestone India", "https://www.bridgestoneindia.com"),
    ("Goodyear India", "https://www.goodyearindia.com"),
    ("Continental India", "https://www.continental-corporation.com"),
    ("Balkrishna Industries Limited (BKT)", "https://www.bkt-tires.com"),
    ("Trelleborg Wheel Systems India", "https://www.trelleborg.com"),
    ("TVS Srichakra", "https://www.tvstyres.com"),
    ("Hankook Tire India", "https://www.hankooktire.com"),
    ("Michelin India", "https://www.michelin.in"),
    ("Cooper Tires", "https://www.coopertire.com"),
    ("Indian Oil Corporation Limited (IOCL)", "https://www.iocl.com"),
    ("Bharat Petroleum Corporation Limited (BPCL)", "https://www.bharatpetroleum.com"),
    ("Hindustan Petroleum Corporation Limited (HPCL)", "https://www.hindustanpetroleum.com"),
    ("Reliance Industries Limited (RIL) - Oil & Gas", "https://www.ril.com"),
    ("Oil and Natural Gas Corporation (ONGC)", "https://www.ongcindia.com"),
    ("GAIL (India) Limited", "https://www.gailonline.com"),
    ("Castrol India", "https://www.castrol.com/in"),
    ("Shell India", "https://www.shell.in"),
    ("ExxonMobil India", "https://corporate.exxonmobil.com/locations/india"),
    ("Adani Wilmar", "https://www.adaniwilmar.com"),
    ("Marico Limited", "https://www.marico.com"),
    ("Ruchi Soya Industries Ltd", "https://www.ruchisoya.com"),
    ("Sundrop Oil & Foods Ltd", "https://www.sundropoil.com"),
    ("Cargill India", "https://www.cargill.in"),
    ("Emami Agrotech Ltd", "https://www.emamiagrotech.in"),
    ("Dhara", "https://www.dharacookingoil.in"),
    ("Fortune (Adani Wilmar Brand)", "https://www.fortuneoil.in"),
    ("Kohinoor Oil", "https://www.kohinoor-oils.com"),
    ("Ballarpur Industries Limited (BILT)", "https://www.bilt.com"),
    ("West Coast Paper Mills", "https://www.westcoastpaper.com"),
    ("JK Paper Limited", "https://www.jkpaper.com"),
    ("International Paper APPM Limited", "https://www.ipappm.com"),
    ("Tamil Nadu Newsprint and Papers Limited (TNPL)", "https://www.tnpl.com"),
    ("Orient Paper & Industries Ltd", "https://www.orientpaperindia.com"),
    ("Seshasayee Paper and Boards Ltd", "https://www.seshasayee.com"),
    ("Hindustan Paper Corporation Limited (HPCL)", "https://www.hindpaper.com"),
    ("UltraTech Cement", "https://www.ultratechcement.com"),
    ("Ambuja Cements", "https://www.ambujacement.com"),
    ("ACC Limited", "https://www.acclimited.com"),
    ("Shree Cement", "https://www.shreecement.com"),
    ("Dalmia Bharat Cement", "https://www.dalmiabharat.com"),
    ("The Ramco Cements", "https://www.ramcocements.in"),
    ("Birla Corporation", "https://www.birlacorporation.com"),
    ("JK Cement", "https://www.jkcement.com"),
    ("India Cement", "https://www.indiacement.co.in"),
    ("Century Cement", "https://www.centurycement.com"),
    ("Andhra Pradesh", "https://www.ap.gov.in"),
    ("Arunachal Pradesh", "https://arunachalpradesh.gov.in"),
    ("Assam", "https://assam.gov.in"),
    ("Bihar", "https://state.bihar.gov.in"),
    ("Chhattisgarh", "https://www.cgstate.gov.in"),
    ("Goa", "https://www.goa.gov.in"),
    ("Gujarat", "https://gujaratindia.gov.in"),
    ("Haryana", "https://haryana.gov.in"),
    ("Himachal Pradesh", "https://himachal.nic.in"),
    ("Jharkhand", "https://jharkhand.gov.in"),
    ("Karnataka", "https://www.karnataka.gov.in"),
    ("Kerala", "https://kerala.gov.in"),
    ("Madhya Pradesh", "https://www.mp.gov.in"),
    ("Maharashtra", "https://www.maharashtra.gov.in"),
    ("Manipur", "https://manipur.gov.in"),
    ("Meghalaya", "https://meghalaya.gov.in"),
    ("Mizoram", "https://mizoram.gov.in"),
    ("Nagaland", "https://nagaland.gov.in"),
    ("Odisha", "https://www.odisha.gov.in"),
    ("Punjab", "https://punjab.gov.in"),
    ("Rajasthan", "https://rajasthan.gov.in"),
    ("Sikkim", "https://sikkim.gov.in"),
    ("Tamil Nadu", "https://www.tn.gov.in"),
    ("Telangana", "https://www.telangana.gov.in"),
    ("Tripura", "https://tripura.gov.in"),
    ("Uttar Pradesh", "https://up.gov.in"),
    ("Uttarakhand", "https://uttarakhand.gov.in"),
    ("West Bengal", "https://wb.gov.in"),
    ("Mumbai", "https://mumbaicity.gov.in"),
    ("Pune", "https://pune.gov.in"),
    ("Nagpur", "https://nagpur.gov.in"),
    ("Thane", "https://thane.gov.in"),
    ("Nashik", "https://nashik.gov.in"),
    ("Aurangabad", "https://aurangabad.gov.in"),
    ("Solapur", "https://solapur.gov.in"),
    ("Kolhapur", "https://kolhapur.gov.in"),
    ("Tata Group", "https://www.tata.com"),
    ("Reliance Industries", "https://www.ril.com"),
    ("Infosys", "https://www.infosys.com"),
    ("Mahindra Group", "https://www.mahindra.com"),
    ("Flipkart", "https://www.flipkart.com"),
    ("Mahatma Gandhi", "https://www.mkgandhi.org"),
    ("Sachin Tendulkar", "https://sachintendulkar.in"),
    ("Amitabh Bachchan", "https://www.ambitiousbaba.com/amitabh-bachchan"),  # No official website, example fan site
    ("Narendra Modi", "https://www.narendramodi.in"),
    ("Lata Mangeshkar", "https://www.latamangeshkar.in"),
    ("Taj Mahal", "https://asiatica.in/tajmahal"),
    ("Red Fort", "https://asiatica.in/redfort"),
    ("Qutub Minar", "https://asiatica.in/qutubminar"),
    ("Hampi", "https://karnataka.com/tourism/hampi/"),
    ("Jaipur City Palace", "https://www.citypalacejaipur.com"),
    ("Tata Group", "https://www.tata.com"),
    ("Reliance Industries", "https://www.ril.com"),
    ("Infosys", "https://www.infosys.com"),
    ("Mahindra Group", "https://www.mahindra.com"),
    ("Flipkart", "https://www.flipkart.com"),
    ("Diwali", "https://www.diwalifestival.org"),
    ("Holi", "https://www.holifestival.org"),
    ("Durga Puja", "https://www.durgapuja.org"),
    ("Eid", "https://www.islamicfinder.org/holidays/eid-al-fitr/"),
    ("Christmas", "https://www.christmas.org"),
    ("Biryani", "https://www.indianhealthyrecipes.com/biryani-recipes/"),
    ("Dosa", "https://www.sailusfood.com/dosa-recipe/"),
    ("Butter Chicken", "https://www.indianhealthyrecipes.com/butter-chicken/"),
    ("Samosa", "https://www.indianhealthyrecipes.com/samosa-recipe/"),
    ("Rasgulla", "https://www.indianhealthyrecipes.com/rasgulla-recipe/"),
    ("Tivoli Pushpanjali (Delhi)", "https://www.venuepool.com/"),         # Listed on Venuepool :contentReference[oaicite:0]{index=0}
    ("Surya Grand Banquet (Delhi)", "https://www.venuepool.com/"),        # Venuepool listing :contentReference[oaicite:1]{index=1}
    ("Eastern Metropolitan Club (Kolkata)", "https://www.weddingz.in/"),  # Featured on Weddingz :contentReference[oaicite:2]{index=2}
    ("Ozora (Kolkata)", "https://www.weddingz.in/"),                      # Terrace banquet in Acropolis Mall :contentReference[oaicite:3]{index=3}
    ("The Stadel Banquet Hall (Kolkata)", "https://www.weddingz.in/"),    # Popular hall near Salt Lake Stadium :contentReference[oaicite:4]{index=4}
    ("Shree Ganga Valley (Kanpur)", "#"),                                # Listed among top venues in Jaipur area listing :contentReference[oaicite:5]{index=5}
    ("Maharaja Function Hall (Hyderabad)", "#"),                         # Part of venue such as Hyderabad's listings :contentReference[oaicite:6]{index=6}
    ("Crescent Convention Centre (Kerala)", "https://crescentconventioncentre.in/"),  # Convention venue in Thrissur :contentReference[oaicite:7]{index=7}
    ("National Fertilizers Limited (NFL)", "https://www.nationalfertilizers.com"),          # Largest government-owned urea producer :contentReference[oaicite:0]{index=0}
    ("Rashtriya Chemicals & Fertilizers (RCF)", "https://www.rcfltd.com"),                  # Government PSU, produces urea & NPK :contentReference[oaicite:1]{index=1}
    ("Madras Fertilizers Limited (MFL)", "http://www.madrasfert.co.in"),                   # Government JV in Chennai :contentReference[oaicite:2]{index=2}
    ("Fertilizers & Chemicals Travancore (FACT)", "https://www.fact.co.in"),               # Public sector, Kerala-based :contentReference[oaicite:3]{index=3}
    ("Gujarat State Fertilizers & Chemicals (GSFC)", "https://www.gsfclimited.com"),        # State govt Gujarat owned :contentReference[oaicite:4]{index=4}
    ("Gujarat Narmada Valley Fertilizers & Chemicals (GNFC)", "https://www.gnfc.in"),       # JV with state govt Gujarat :contentReference[oaicite:5]{index=5}
    ("IFFCO (Indian Farmers Fertiliser Cooperative Limited)", "https://www.iffco.in"),      # Largest cooperative, major urea supplier :contentReference[oaicite:6]{index=6}
    ("Coromandel International", "https://www.coromandelinternational.com"),                # Large private phosphatic fertilizer firm :contentReference[oaicite:7]{index=7}
    ("Chambal Fertilizers & Chemicals", "http://www.chambalfertilisers.com"),                # Largest private-sector urea producer :contentReference[oaicite:8]{index=8}
    ("Deepak Fertilisers & Petrochemicals Corporation Ltd (DFPCL)", "https://www.dfpcl.com"),# Private firm in fertilizers & chemicals :contentReference[oaicite:9]{index=9}
    ("Mangalore Chemicals & Fertilizers (MCF)", "https://www.adventz.com/mcf"), 
    ("Tanishq", "https://www.tanishq.co.in"),                                  # Trusted, pan-India brand with 400+ stores :contentReference[oaicite:0]{index=0}
    ("Kalyan Jewellers", "https://www.kalyanjewellers.net"),                    # 315+ showrooms India + Middle East :contentReference[oaicite:1]{index=1}
    ("Malabar Gold & Diamonds", "https://www.malabargoldanddiamonds.com"),      # 300+ outlets, global expansion :contentReference[oaicite:2]{index=2}
    ("Reliance Jewels", "https://www.reliancejewels.com"),                      # 400+ stores across 200+ cities :contentReference[oaicite:3]{index=3}
    ("PC Jewellers", "https://www.pcjeweller.com"),                             # Extensive design range with 50–80+ showrooms :contentReference[oaicite:4]{index=4}
    ("CaratLane", "https://www.caratlane.com"),                                 # Omni-channel, 270+ stores, tech-driven :contentReference[oaicite:5]{index=5}
    ("Bluestone", "https://www.bluestone.com"),                                # D2C turned omni-channel, 150+ stores :contentReference[oaicite:6]{index=6}
    ("TBZ – The Original", "https://tbztheoriginal.com"),                       # Heritage brand, 37 showrooms :contentReference[oaicite:7]{index=7}
    ("PC Chandra Jewellers", "https://pcchandraindia.com"),                     # East India based, 68+ showrooms, global presence :contentReference[oaicite:8]{index=8}
    ("Amrapali Jewels", "https://amrapalijewels.com"),                          # Heritage & tribal designs, stores in Mumbai/Delhi/Jaipur :contentReference[oaicite:9]{index=9}
    ("Shoppers Stop", "https://www.shoppersstop.com"),          # Premium department chain; 100+ stores :contentReference[oaicite:0]{index=0}
    ("Pantaloons", "https://www.pantaloons.com"),                # Aditya Birla fashion chain with 3000+ outlets :contentReference[oaicite:1]{index=1}
    ("Westside (Tata Trent)", "https://www.westside.com"),       # Tata retail chain – apparel, accessories, home :contentReference[oaicite:2]{index=2}
    ("Lifestyle (Landmark Group)", "https://www.lifestylestores.com"), # Fashion & home decor from Landmark Group :contentReference[oaicite:3]{index=3}
    ("Max Fashion", "https://www.maxfashion.in"),               # Budget-friendly fashion (200+ stores) :contentReference[oaicite:4]{index=4}
    ("Reliance Trends", "https://www.reliancetrends.com"),       # Fast-growing affordable fashion chain :contentReference[oaicite:5]{index=5}
    ("Myntra", "https://www.myntra.com"),                        # E-commerce fashion leader (online presence) :contentReference[oaicite:6]{index=6}
    ("AJIO", "https://www.ajio.com"),                            # Reliance fashion & lifestyle online brand :contentReference[oaicite:7]{index=7}
    ("Pothys", "https://www.pothys.com"),                         # South India textile chain – silk sarees & more :contentReference[oaicite:8]{index=8}
    ("Monte Carlo Fashions", "https://www.montecarlo.in"),       # Pan-India apparel chain (350+ outlets) :contentReference[oaicite:9]{index=9}
    ("Digjam (Suiting Brand)", "https://www.digjam.com"),        # Official brand site
    ("Raymond", "https://www.raymond.in"),                       # Flagship suiting and apparel brand
    ("The Raymond Shop (Retail Chain)", "https://myraymond.com"), # Full retail store locator experience
    ("Digjam Retail Showroom, Ahmedabad (Navrangpura)", "Address: 1-2 Agrawal Avenue, C G Road, Navrangpura, Ahmedabad, Gujarat"),
    ("Digjam Exclusive Showroom, Kolkata (Rabindra Sadan)", "Address: 54 Jawaharlal Nehru Road, Rabindra Sadan, Kolkata, West Bengal"),
    ("Digjam Retail Showroom, Jamnagar (Summair Club Road)", "Address: Summair Club Rd, Jamnagar, Gujarat"),
    ("Digjam Showroom, Bangalore (Nalapan Tambers's)", "Address: 80 Mahatma Gandhi Road, Shivaji Nagar, Bangalore, Karnataka"),
    ("Digjam Retail Showroom, Chennai (Anna Nagar East)", "Address: C47, 2nd Avenue, Anna Nagar East, Chennai, Tamil Nadu"),
    ("Hardok Cosmatic & General Store, Beri (Haryana)", "Main Bazar, Beri, Haryana"),
    ("Meera Cosmatic (Hospital Equipment – Dehradun)", "Near Banjarawala Chowk, Dehradun, Uttarakhand"),
    ("A.S. Grandson Cosmatic & General Store, Bachhraon (UP)", "Mohallah Choudhariyan Kunda Road, Bachhraon, Uttar Pradesh"),
    ("Cosmatic Store, Aurangabad (Bihar)", "Nawadih Rd, Aurangabad, Bihar"),
    ("Bansal Cosmatic, New Delhi", "R.Z.D.1/320‑A, Mahavir Enclave, Palam Dabri Road, New Delhi"),
    ("Nykaa Luxe (VR Mall, Rambagh)", "https://stores.nykaa.com/location/maharashtra/nagpur"),  
    ("Nykaa On Trend (Dharampeth)", "https://stores.nykaa.com/location/maharashtra/nagpur"),
    ("Nykaa On Trend (Somalwada)", "https://stores.nykaa.com/location/maharashtra/nagpur"),
    ("The Body Shop (VR Mall)", "https://stores.thebodyshop.in/Maharashtra-Nagpur"),
    ("The Body Shop (Dharampeth)", "https://stores.thebodyshop.in/Maharashtra-Nagpur"),
    ("Shree Beauty Center (Itwari)", "https://shreebeauty.in/"),  # Local store with online presence
    ("Cosmetic Palace (Itwari)", "https://cosmeticpalace.in/"),  # Local shop with online store
    ("Bombay Emporium (Sitabuldi)", None),                       # Multi-brand cosmetics (Lakme, Revlon, etc.) :contentReference[oaicite:0]{index=0}
    ("Apsara Beauty Herbal Shop (Sitabuldi)", None),             # Lakme, Revlon, Dove, Color Bar :contentReference[oaicite:1]{index=1}
    ("Nupur Sales Corporation (Itwari)", None),                  # General cosmetics agency :contentReference[oaicite:2]{index=2}
    ("Durga Emporium (Sitabuldi)", None),                        # Large variety of makeup products & discounts :contentReference[oaicite:3]{index=3}
    ("Aarogyam The Wellness Store (LIG Colony)", None),          # Natural/organic beauty products :contentReference[oaicite:4]{index=4}
    ("Haldiram's", "https://www.haldirams.com"),
    ("Yewale Amruttulya", "https://www.yewaleamruttulya.com"),
    ("Amul", "https://www.amul.com"),
    ("Mother Dairy", "https://www.motherdairy.com"),
    ("Bikanervala", "https://www.bikanervala.com"),
    ("McDonald's India", "https://www.mcdonaldsindia.com"),
    ("Domino's India", "https://www.dominos.co.in"),
    ("Havmor Ice Cream", "https://www.havmor.com"),
    ("Chitale Bandhu", "https://www.chitalebandhu.in"),
    ("Cafe Coffee Day", "https://www.cafecoffeeday.com"),
    ("Haldiram’s Thaat Baat", "https://www.haldirams.com"),
    ("TDS Restro Lounge", "https://www.example.com/tdsrestro"),  # Placeholder URL
    ("Barbeque Nation (Sadar)", "https://www.example.com/barbequenationnagpur"),
    ("The Lalamama Brewing Company", "https://www.example.com/lalamama"),
    ("Corridor Seven Coffee Roasters", "https://www.example.com/corridorseven"),
    ("Biryani.Inc", "https://www.example.com/biryaninc"),
    ("Ni Hao – Radisson Blu", "https://www.example.com/nihao"),
    ("Tao – Asian Kitchen", "https://www.example.com/taoasiankitchen"),
    ("Zuree Urban Kitchen", "https://www.example.com/zureeurban"),
    ("Fountain Sizzlers & Bistro (FSB)", "https://www.example.com/fsbistro"),
    ("The Breakfast Story", "https://www.example.com/thebreakfaststory"),
    ("High Steaks, Hotel Centre Point", "https://www.example.com/highsteaks"),
    ("Tilt Kitchen & Bar", "https://www.example.com/tiltkitchenbar"),
    ("Highway Glory", "https://www.example.com/highwayglory"),
    ("TSS – The Spirited Spot", "https://www.example.com/tssspirited"),
    ("Little Italy", "https://www.example.com/littleitaly"),
    ("Masala Makhani", "https://www.example.com/masalamakhani"),
    ("Tales and Spirits", "https://www.example.com/talesandspirits"),
    ("La Pasta Fresca Deli", "https://www.example.com/lapastafresca"),
    ("Hitchki", "https://www.example.com/hitchki"),
    ("Majestic Masala", "https://www.example.com/majesticmasala"),
    ("Bouffage Café and Bistro", "https://www.example.com/bouffage"),
    ("Haldiram’s Thaat Baat", "https://www.haldirams.com"),  # North Indian thali speciality :contentReference[oaicite:0]{index=0}
    ("Biryani Inc.", "http://biryaniinc.co.in"),  # Famous for biryani, official site :contentReference[oaicite:1]{index=1}
    ("Corridor Seven Coffee Roasters", "https://corridorseven.com"),  # Known for coffee and ambience :contentReference[oaicite:2]{index=2}
    ("Goli Vada Pav", "https://golivadapav.com"),       # महाराष्ट्र की लोकप्रीय फास्ट‑फूड चेन :contentReference[oaicite:0]{index=0}
    ("Jumbo King", "https://www.jumboking.co.in"),       # मुंबई‑आधारित वेजी बर्गर और वड़ा पाव चेन :contentReference[oaicite:1]{index=1}
    ("Kailash Parbat", "https://www.kailashparbatgroup.com"),  # मुंबई की प्रसिद्ध सिंधी/थाली रेस्टोरेंट चेन :contentReference[oaicite:2]{index=2}
    ("Smokin' Joe’s", "http://www.smokinjoespizza.com"),  # मुंबई‑पुणे में पिज़्ज़ा चेन :contentReference[oaicite:3]{index=3}
    ("Burgs", "http://www.burgs.in"),                     # मुंबई‑पुणे में गोरमेट बर्गर चेन :contentReference[oaicite:4]{index=4}
    ("Bademiya", "https://bademiya.com"),                 # मशहूर मगलई कैबाब स्टॉल/रेस्टोरेंट (Colaba, मुंबई) :contentReference[oaicite:5]{index=5}
    ("Haldiram's", "https://www.haldirams.com"),  # राजस्थान की प्रसिद्ध स्नैक चेन, मिठाइयाँ और नमकीन के लिए जानी जाती है।
    ("Jumbo King", "https://www.jumboking.co.in"),  # मुंबई की वेजिटेरियन बर्गर चेन, वड़ा पाव के लिए प्रसिद्ध।
    ("Kailash Parbat", "https://www.kailashparbatgroup.com"),  # सिंधी और पंजाबी व्यंजनों के लिए प्रसिद्ध चेन।
    ("Barbeque Nation", "https://www.barbequenation.com"),  # लाइव ग्रिल और बुफे स्टाइल डाइनिंग के लिए प्रसिद्ध।
    ("Dindigul Thalappakatti", "https://www.thalappakatti.com"),  # तमिलनाडु की बिरयानी चेन, 1957 से स्थापित।
    ("Café Coffee Day", "https://www.cafecoffeeday.com"),  # भारत की प्रमुख कैफे चेन, 1993 में स्थापित।
    ("Monginis", "https://www.monginis.net"),  # बेकरी और केक चेन, 1958 में स्थापित।
    ("Wow! Momo", "https://www.wowmomo.in"),  # मोमोज़ और स्नैक्स के लिए प्रसिद्ध चेन।
    ("Mio Amore", "https://www.mioamore.in"),  # बेकरी और केक चेन, विशेषकर पश्चिम बंगाल में प्रसिद्ध।
    ("Barista", "https://www.barista.co.in"),  # कैफे चेन, 2000 में स्थापित।
    ("Chai Point", "https://www.chaipoint.com"),  # चाय और स्नैक्स के लिए प्रसिद्ध चेन।
    ("A2B – Adyar Ananda Bhavan", "https://www.a2b.in"),  # दक्षिण भारतीय व्यंजनों के लिए प्रसिद्ध चेन।
    ("Indian Coffee House", "https://www.indiancoffeehouse.com"),  # ऐतिहासिक कैफे चेन, 1957 में स्थापित।
    ("Haldiram's Thaat Baat", "https://www.haldirams.com"),          # प्रसिद्ध थाली और स्नैक्स
    ("Biryani Inc.", "http://biryaniinc.co.in"),                     # खास बिरयानी
    ("Corridor Seven Coffee Roasters", "https://corridorseven.com"), # कॉफी के लिए जाना जाता है
    ("The Breakfast Story", "https://www.thebreakfaststory.com"),    # ब्रेकफास्ट स्पेशलिटी कैफे
    ("The Creative Kitchen (Radisson Blu)", "https://www.radissonhotels.com/en-us/hotels/radisson-nagpur/dining"), # फाइन डाइनिंग
    ("Fountain Sizzlers & Bistro", "https://www.fountainsizzlers.com"), # सिज़लर के लिए मशहूर
    ("Barbeque Nation", "https://www.barbequenation.com"),            # लाइव ग्रिल और बुफे
    ("Bademiya", "https://bademiya.com"),                             # मशहूर कबाब और मगलई व्यंजन
    ("Blinkit", "https://www.blinkit.com"),          # 10-20 मिनट में ग्रॉसरी डिलीवरी, पहले नाम Grofers था
    ("Zepto", "https://www.zepto.com"),              # अल्ट्रा-फास्ट डिलीवरी ऐप (10 मिनट के भीतर)
    ("BigBasket", "https://www.bigbasket.com"),      # भारत का सबसे बड़ा ऑनलाइन ग्रॉसरी स्टोर
    ("Amazon Fresh", "https://www.amazon.in/fmcg/amazonfresh"),  # अमेज़न का ग्रॉसरी सेक्शन
    ("Flipkart Supermart", "https://www.flipkart.com/grocery-supermart-store"),  # फ्लिपकार्ट की ग्रॉसरी सेवा
    ("JioMart", "https://www.jiomart.com"),          # रिलायंस की ऑनलाइन ग्रॉसरी और essentials सेवा
    ("Nature’s Basket", "https://www.naturesbasket.co.in"),      # Godrej का प्रीमियम फूड और ग्रॉसरी ब्रांड
    ("Spencer’s", "https://www.spencers.in"),        # ऑनलाइन और ऑफलाइन ग्रॉसरी रिटेलर
    ("DMart Ready", "https://www.dmart.in"),         # DMart की ऑनलाइन डिलीवरी सेवा
    ("Parle Products", "https://parleproducts.com"),        # प्रकलीत बिस्कुट, स्नैक्स, रस्क, केक आदि
    ("Parle Agro", "https://www.parleagro.com"),            # Frooti, Appy Fizz, Bailley जैसे पेय उत्पाद
    ("Parag Milk Foods", "http://www.paragmilkfoods.com"),  # दूध, दूध पदार्थ, घी, पनीर संबंधी उत्पाद
    ("Marico – Parachute", "https://www.parachutegold.com"),# नारियल आधारित तेल—खाना और बालों के लिए
    ("Dabur", "https://www.dabur.com"),                     # आयुर्वेदिक फ़ूड, स्वास्थ्य उत्पाद
    ("Saffola (Marico)", "https://www.saffolalife.com"),     # हेल्थी खाना पकाने का तेल, ओट्स इत्यादि
    ("Baidyanath", "https://www.baidyanathayurved.com"),   # आधिकारिक ऑनलाइन स्टोर (authentic Ayurvedic products) :contentReference[oaicite:0]{index=0}
    ("Parachute (Marico)", "https://www.parachutegold.com"), # नारियल-आधारित तेल के लिए प्रसिद्ध ब्रांड :contentReference[oaicite:1]{index=1}
    ("Patanjali Dant Kanti", "https://www.patanjaliayurved.net/category/oral-care-102"),  # पतंजलि का दंत मंजन
    ("Dabur Red Toothpaste", "https://www.dabur.com/dabur-red-toothpaste"),               # आयुर्वेदिक टूथपेस्ट
    ("Colgate", "https://www.colgate.com/en-in"),              # सबसे बड़ा टूथपेस्ट ब्रांड
    ("Pepsodent", "https://www.pepsodent.in"),                 # यूनिलीवर का ओरल केयर ब्रांड
    ("Sensodyne", "https://www.sensodyne.in"),                 # दाँतों की संवेदनशीलता के लिए
    ("Meswak", "https://www.dabur.com/meswak"),                # मिसवाक आधारित आयुर्वेदिक टूथपेस्ट (Dabur)
    ("Baidyanath", "https://www.baidyanathayurved.com"),       # आयुर्वेदिक हेल्थ प्रोडक्ट्स
    ("Lifebuoy", "https://www.lifebuoy.in"),                         # यूनिलीवर का सेनेटरी साबुन ब्रांड
    ("Lux", "https://www.lux.com/in/home.html"),                    # पॉपुलर फ्रेग्रेन्स साबुन
    ("Dove", "https://www.dove.com/in/home.html"),                  # स्किन सॉफ्टनेस के लिए मशहूर
    ("Pears", "https://www.pears.in"),                              # पारदर्शी ग्लिसरीन साबुन
    ("Cinthol", "https://www.cinthol.com"),                         # गोदरेज का क्लासिक ब्रांड
    ("Medimix", "https://www.medimixayurveda.com"),                 # आयुर्वेदिक साबुन
    ("Patanjali Soap", "https://www.patanjaliayurved.net/category/beauty-products-54"),  # आयुर्वेद आधारित
    ("Clinic Plus Shampoo", "https://www.hul.co.in/brands/personal-care/clinic-plus/"), # बालों की मजबूती के लिए
    ("Sunsilk", "https://www.sunsilk.in"),                          # यूनिलीवर का हेयर केयर ब्रांड
    ("Head & Shoulders", "https://www.headandshoulders.co.in"),    # डैंड्रफ हटाने वाला शैम्पू
    ("Pantene", "https://www.pantene.in"),                          # शाइन और स्मूदनेस
    ("TRESemmé", "https://www.tresemme.in"),                        # प्रोफेशनल-स्टाइलिंग ब्रांड
    ("Himalaya Shampoo", "https://himalayawellness.in/hair-care"), # हर्बल हेयर केयर
    ("Dabur Vatika", "https://www.dabur.com/our-brands/hair-oil/vatika-naturals"),       # नेचुरल हेयर सॉल्यूशंस
    ("Electrosteel Castings", "https://www.electrosteel.com"),  # Ductile iron pipes का बड़ा निर्माता :contentReference[oaicite:0]{index=0}
    ("Welspun Corp", "https://www.welspuncorp.com"),             # बड़े-डायमीटर स्टील पाइप्स के विशेषज्ञ :contentReference[oaicite:1]{index=1}
    ("Astral Limited", "https://www.astralpipes.com"),           # CPVC, PVC पाइप्स व एडहेसिव्स निर्माता :contentReference[oaicite:2]{index=2}
    ("Tube Products of India", "https://tubeproductsindia.com"), # ERW और स्टील ट्यूब्स निर्माता, Murugappa ग्रुप का हिस्सा :contentReference[oaicite:3]{index=3}
    ("Astral Limited (duplicate)", "https://www.astralpipes.com"), # Duplicate removed
    ("Supreme Industries", "https://www.supreme.co.in"),         # PVC पाइप्स में मार्केट लीडर :contentReference[oaicite:4]{index=4}
    ("Finolex Industries", "https://www.finolexpipes.com"),      # PVC-U पाइप्स व फिटिंग्स निर्माता :contentReference[oaicite:5]{index=5}
    ("Ashirvad Pipes", "https://www.ashirvad.com"),               # UPVC/CPVC पाइप्स व फिटिंग्स के लिए जाना जाता है :contentReference[oaicite:6]{index=6}
    ("Skipper Pipes Limited", "https://www.skipperpipes.in"),     # UPVC, CPVC व SWR पाइप्स विशेषज्ञ :contentReference[oaicite:7]{index=7}
    ("Kejriwal Castings", "https://www.kejriwalcastings.com"),     # Ductile iron (DI) pipes निर्माता :contentReference[oaicite:8]{index=8}
    ("Supra Group", "https://www.supragroup.in"),                 # Pipeline solutions, DI pipes निर्माता :contentReference[oaicite:9]{index=9}
    ("Ministry of Road Transport & Highways", "https://morth.nic.in"),  # सड़कों और राष्ट्रीय राजमार्ग मंत्रालय
    ("National Highways Authority of India (NHAI)", "https://nhai.gov.in"),  # राष्ट्रीय राजमार्ग प्राधिकरण
    ("Ministry of Housing and Urban Affairs (MoHUA)", "https://mohua.gov.in"),  # शहरी विकास मंत्रालय
    ("Smart Cities Mission", "https://smartcities.gov.in"),  # स्मार्ट सिटी प्रोजेक्ट्स
    ("Central Public Works Department (CPWD)", "https://cpwd.gov.in"),  # केंद्रीय लोक निर्माण विभाग
    ("Bharat Sanchar Nigam Limited (BSNL)", "https://bsnl.co.in"),  # दूरसंचार
    ("Railway Ministry", "https://indianrailways.gov.in"),  # भारतीय रेलवे की आधिकारिक वेबसाइट
    ("Power Grid Corporation of India Limited", "https://powergrid.in"),  # बिजली ग्रिड कंपनी
    ("Bharat Heavy Electricals Limited (BHEL)", "https://bhel.com"),  # भारी इलेक्ट्रिकल उपकरण निर्माता
    ("National Infrastructure Pipeline (NIP)", "https://www.nip-infrastructure.gov.in"),  # राष्ट्रीय इंफ्रास्ट्रक्चर पाइपलाइन योजना
    ("Urban Infrastructure Development Scheme for Small and Medium Towns (UIDSSMT)", "https://mohua.gov.in/cms/urban-infrastructure-development-scheme-for-small-and-medium-towns-uidssmt.php"),
    ("Indian Ports Association", "https://www.ipa.nic.in"),  # बंदरगाह प्रबंधन
    ("Ministry of Power", "https://powermin.gov.in"),  # ऊर्जा मंत्रालय
    ("Central Electricity Authority (CEA)", "https://cea.nic.in"),  # बिजली प्राधिकरण
     ("Larsen & Toubro (L&T)", "https://www.larsentoubro.com"),  # भारत की सबसे बड़ी इंजीनियरिंग और कंस्ट्रक्शन कंपनी
    ("Adani Group", "https://www.adani.com"),  # पोर्ट्स, एनर्जी, इंफ्रा, और लॉजिस्टिक्स में बड़ा ग्रुप
    ("Tata Projects", "https://www.tataprojects.com"),  # निर्माण और इंफ्रास्ट्रक्चर समाधान
    ("Reliance Infrastructure", "https://www.rinfra.com"),  # पावर, इंफ्रा और EPC सर्विसेज़
    ("Punj Lloyd", "https://www.punjlloyd.com"),  # इंजीनियरिंग, प्रोक्योरमेंट, और कंस्ट्रक्शन
    ("GMR Group", "https://www.gmrgroup.in"),  # एयरपोर्ट, एनर्जी और इंफ्रास्ट्रक्चर डेवलपमेंट
    ("IRB Infrastructure Developers", "https://www.irbinfra.com"),  # हाइवे और रोड कंस्ट्रक्शन
    ("Ashoka Buildcon", "https://www.ashokabuildcon.com"),  # रोड्स और पावर सेक्टर में कार्यरत
    ("HCC (Hindustan Construction Company)", "https://www.hccindia.com"),  # बड़ी इंजीनियरिंग परियोजनाएं
    ("Punj Lloyd Infrastructure", "https://www.punjlloyd.com"),  # पेट्रोलियम, रिफाइनरी, और पावर प्रोजेक्ट्स
    ("NBCC (India) Limited", "https://www.nbccindia.com"),  # निर्माण और रियल एस्टेट डेवलपमेंट (सरकारी कॉर्पोरेशन लेकिन अक्सर प्राइवेट जैसा काम)
    ("JMC Projects", "https://www.jmcprojects.com"),  # इंफ्रास्ट्रक्चर डेवलपमेंट
     ("Larsen & Toubro (L&T)", "https://www.larsentoubro.com"),  # पूरे भारत में काम, महाराष्ट्र में भी बड़े प्रोजेक्ट्स
    ("HCC (Hindustan Construction Company)", "https://www.hccindia.com"),  # मुंबई और राज्य में कई बड़े निर्माण कार्य
    ("Tata Projects", "https://www.tataprojects.com"),  # महाराष्ट्र में औद्योगिक एवं इंफ्रा प्रोजेक्ट्स
    ("Reliance Infrastructure", "https://www.rinfra.com"),  # मुंबई मुख्यालय, पावर और इंफ्रा
    ("Gammon India", "https://www.gammonindia.com"),  # बड़े निर्माण और इंफ्रा प्रोजेक्ट्स
    ("Kalyani Group", "https://kalyanigroup.com"),  # इंजीनियरिंग और मेटल्स सेक्टर, इंफ्रा में भी सक्रिय
    ("Kalpataru Power Transmission Ltd.", "https://www.kalpatarupower.com"),  # पावर ट्रांसमिशन प्रोजेक्ट्स
    ("Afcons Infrastructure", "https://www.afcons.com"),  # मुंबई आधारित इंजीनियरिंग और कंस्ट्रक्शन कंपनी
    ("IVRCL Ltd.", "https://www.ivrcl.com"),  # सिविल कंस्ट्रक्शन और इंफ्रा प्रोजेक्ट्स
    ("J Kumar Infraprojects Ltd.", "https://www.jkumar.com"),  # मुंबई आधारित इंफ्रा डेवलपर
    ("Power Grid Corporation of India Limited", "https://powergrid.in"),
    ("Bharat Heavy Electricals Limited (BHEL)", "https://bhel.com"),
    ("NTPC Limited", "https://www.ntpc.co.in"),
    ("Tata Power", "https://www.tatapower.com"),
    ("Reliance Infrastructure", "https://www.rinfra.com"),
    ("Adani Power", "https://www.adanipower.com"),
    ("Kalpataru Power Transmission Ltd.", "https://www.kalpatarupower.com"),
    ("Ministry of Housing and Urban Affairs (MoHUA)", "https://mohua.gov.in"),
    ("Smart Cities Mission", "https://smartcities.gov.in"),
    ("NBCC (India) Limited", "https://www.nbccindia.com"),
    ("HCC Real Estate", "https://www.hccindia.com/realestate"),
    ("Sobha Limited", "https://www.sobha.com"),
    ("Bharat Sanchar Nigam Limited (BSNL)", "https://bsnl.co.in"),
    ("Reliance Jio Infocomm", "https://www.jio.com"),
    ("Bharti Airtel", "https://www.airtel.in"),
    ("Vodafone Idea", "https://www.myvi.in"),
    ("VA Tech Wabag", "https://www.wabag.com"),
    ("SUEZ India", "https://www.suez.com/en/our-offering/our-solutions/water-and-wastewater-treatment"),
    ("ION Exchange India Ltd", "https://www.ionindia.com"),
    ("Jim Corbett National Park, Uttarakhand", "https://www.corbettonline.in"),
    ("Kaziranga National Park, Assam", "https://kaziranga-national-park.com"),
    ("Gir National Park, Gujarat", "https://www.girnationalpark.in"),
    ("Bandhavgarh National Park, Madhya Pradesh", "https://bandhavgarh-national-park.in"),
    ("Ranthambore National Park, Rajasthan", "https://ranthamborenationalpark.com"),
    ("Sundarbans National Park, West Bengal", "https://sundarbansworldheritage.org"),
    ("Periyar National Park, Kerala", "https://www.periyartigerreserve.org"),
    ("Kanha National Park, Madhya Pradesh", "https://kanhanationalpark.in"),
    ("Tadoba Andhari Tiger Reserve, Maharashtra", "https://tadobatigerreserve.com"),
    ("Nagarhole National Park, Karnataka", "https://www.nagarholenationalpark.org"),
    ("Bandipur National Park, Karnataka", "https://bandipurnationalpark.in"),
    ("Valley of Flowers National Park, Uttarakhand", "https://valleyofflowers.com"),
    ("Hemis National Park, Ladakh", "https://www.ladakhnationalparks.in/hemis"),
    ("Dudhwa National Park, Uttar Pradesh", "https://dudhwanationalpark.in"),
    ("Yellowstone National Park, USA", "https://www.nps.gov/yell/index.htm"),
    ("Serengeti National Park, Tanzania", "https://www.serengeti.org"),
    ("Banff National Park, Canada", "https://www.pc.gc.ca/en/pn-np/ab/banff"),
    ("Kruger National Park, South Africa", "https://www.sanparks.org/parks/kruger"),
    ("Galápagos National Park, Ecuador", "https://www.galapagos.org/about_galapagos/galapagos-national-park/"),
    ("Fiordland National Park, New Zealand", "https://www.doc.govt.nz/fiordland"),
    ("Sagarmatha National Park, Nepal", "https://www.sagarmathanationalpark.gov.np"),
    ("Taman Negara National Park, Malaysia", "https://www.taman-negara.com"),
    ("Komodo National Park, Indonesia", "https://www.komodonationalpark.org"),
    ("Chitwan National Park, Nepal", "https://www.chitwannationalpark.gov.np"),
    ("Yellowstone National Park, USA", "https://www.nps.gov/yell/index.htm"),
    ("Jasper National Park, Canada", "https://www.pc.gc.ca/en/pn-np/ab/jasper"),
    ("Jim Corbett National Park", "https://www.corbettonline.in"),
    ("Kaziranga National Park", "https://kaziranga-national-park.com"),
    ("Gir National Park", "https://www.girnationalpark.in"),
    ("Bandhavgarh National Park", "https://bandhavgarh-national-park.in"),
    ("Ranthambore National Park", "https://ranthamborenationalpark.com"),
    ("Sundarbans National Park", "https://sundarbansworldheritage.org"),
    ("Periyar National Park", "https://www.periyartigerreserve.org"),
    ("Kanha National Park", "https://kanhanationalpark.in"),
    ("Tadoba Andhari Tiger Reserve", "https://tadobatigerreserve.com"),
    ("Nagarhole National Park", "https://www.nagarholenationalpark.org"),
    ("Bandipur National Park", "https://bandipurnationalpark.in"),
    ("Valley of Flowers National Park", "https://valleyofflowers.com"),
    ("Hemis National Park", "https://www.ladakhnationalparks.in/hemis"),
    ("Dudhwa National Park", "https://dudhwanationalpark.in"),
    ("Tadoba Andhari Tiger Reserve", "https://tadobatigerreserve.com"),
    ("Sanjay Gandhi National Park", "https://sgnpmaharashtra.in"),
    ("Bhivgad National Park", "https://www.maharashtratourism.gov.in/"),
    ("Phansad Wildlife Sanctuary", "https://www.maharashtratourism.gov.in/"),
    ("Chikhaldara Wildlife Sanctuary", "https://www.maharashtratourism.gov.in/"),
    ("Koyna Wildlife Sanctuary", "https://www.maharashtratourism.gov.in/"),
    ("Pench National Park", "https://www.penchnationalpark.in"),
    ("Nagzira Wildlife Sanctuary", "https://www.maharashtratourism.gov.in/"),
    ("Funskool India Ltd", "https://www.funskoolindia.com"),  # भारत की प्रमुख टॉय कंपनी
    ("Mattel India", "https://www.mattel.com"),  # हॉटी वेन ब्रांड जैसे Barbie, Hot Wheels
    ("Hasbro India", "https://hasbro.com"),  # विश्व प्रसिद्ध टॉय कंपनी
    ("Lego India", "https://www.lego.com/en-in"),  # कंस्ट्रक्शन टॉयज़
    ("Fisher-Price India", "https://www.fisher-price.com/en-in"),  # बच्चों के खिलौने
    ("RoboToyz", "https://robotoyz.com"),  # रोबोटिक और एडवांस्ड टॉयज
    ("Chhota Bheem Toys", "https://www.chhotabheem.com"),  # लोकप्रिय कार्टून टॉय ब्रांड
    ("Cubs and Cubs", "https://www.cubsandcubs.com"),  # शैक्षिक खिलौने
    ("Kidloland", "https://www.kidloland.com"),  # शैक्षिक ऐप और खिलौने
    ("Playhut", "https://playhut.in"),  # भारतीय टॉय निर्माता
    ("Bharat Electronics Limited (BEL)", "https://bel-india.in"),  # रक्षा इलेक्ट्रॉनिक्स कंपनी
    ("Voltas", "https://voltas.com"),  # एयर कंडीशनर, कूलर
    ("Havells India", "https://havells.com"),  # इलेक्ट्रिकल उपकरण और घरेलू उपकरण
    ("Luminous Power Technologies", "https://luminousindia.com"),  # इनवर्टर, बैटरी, सोलर उपकरण
    ("Godrej Appliances", "https://godrejappliances.com"),  # घरेलू इलेक्ट्रॉनिक उपकरण
    ("Micromax Informatics", "https://micromaxinfo.com"),  # मोबाइल और इलेक्ट्रॉनिक डिवाइसेस
    ("Videocon Industries", "https://videocon.com"),  # टीवी, घरेलू उपकरण
    ("Voltas", "https://voltas.com"),  # एयर कंडीशनिंग और कूलिंग
    ("Samsung", "https://samsung.com"),  # मोबाइल, टीवी, घरेलू उपकरण
    ("Sony", "https://sony.com"),  # टीवी, कैमरा, ऑडियो उपकरण
    ("Apple", "https://apple.com"),  # मोबाइल, लैपटॉप, टैबलेट
    ("Panasonic", "https://panasonic.com"),  # घरेलू और औद्योगिक इलेक्ट्रॉनिक्स
    ("LG Electronics", "https://lg.com"),  # घरेलू उपकरण, मोबाइल
    ("Intel", "https://intel.com"),  # सेमीकंडक्टर, कंप्यूटर हार्डवेयर
    ("Qualcomm", "https://qualcomm.com"),  # मोबाइल प्रोसेसर और चिप्स
    ("Toshiba", "https://toshiba.com"),  # इलेक्ट्रॉनिक्स, कंप्यूटर
    ("Philips", "https://philips.com"),  # स्वास्थ्य, प्रकाश, घरेलू उपकरण
    ("Dell", "https://www.dell.com"),                # विश्व प्रसिद्ध कंप्यूटर और लैपटॉप निर्माता
    ("HP (Hewlett-Packard)", "https://www.hp.com"),  # लैपटॉप, प्रिंटर, कंप्यूटर
    ("Lenovo", "https://www.lenovo.com"),            # चीन की बड़ी टेक कंपनी, लैपटॉप में अग्रणी
    ("Apple", "https://www.apple.com"),              # MacBook और अन्य इलेक्ट्रॉनिक डिवाइस
    ("Asus", "https://www.asus.com"),                 # गेमिंग और सामान्य लैपटॉप निर्माता
    ("Acer", "https://www.acer.com"),                 # बजट और मिड-रेंज लैपटॉप निर्माता
    ("Microsoft", "https://www.microsoft.com"),      # Surface लैपटॉप और टैबलेट निर्माता
    ("Samsung", "https://www.samsung.com"),          # लैपटॉप और अन्य इलेक्ट्रॉनिक उपकरण
    ("MSI (Micro-Star International)", "https://www.msi.com"),  # गेमिंग लैपटॉप के लिए प्रसिद्ध
    ("Razer", "https://www.razer.com"),              # गेमिंग लैपटॉप और उपकरण
    ("Philips Lighting", "https://www.lighting.philips.com"),        # विश्व प्रसिद्ध ब्रांड, LED और अन्य लाइट्स
    ("Havells", "https://www.havells.com"),                          # इलेक्ट्रिकल उपकरण और लाइटिंग प्रोडक्ट्स
    ("Syska LED", "https://www.syska.co.in"),                        # LED बल्ब और इलेक्ट्रॉनिक लाइटिंग
    ("Wipro Lighting", "https://www.wiprolighting.com"),             # LED और ऊर्जा कुशल लाइटिंग सॉल्यूशंस
    ("Crompton Greaves", "https://www.crompton.co.in"),              # घरेलू और औद्योगिक लाइटिंग
    ("Bajaj Electricals", "https://www.bajajelectricals.com"),       # बल्ब, पंखे और घरेलू उपकरण
    ("Eveready", "https://www.evereadyindia.com"),                   # बैटरी और लाइटिंग उत्पाद
    ("Surya Roshni", "https://www.suryaindia.com"),                  # लाइटिंग और ट्यूब लाइट्स
    ("Anchor by Panasonic", "https://www.anchor-world.com"),         # इलेक्ट्रिकल फिटिंग और लाइटिंग
    ("Orient Electric", "https://www.orientelectric.com"),           # पंखे और लाइटिंग उपकरण
    ("Apple", "https://www.apple.com"),                      # iPhone, AirPods, और एक्सेसरीज
    ("Samsung", "https://www.samsung.com"),                  # मोबाइल, हेडफोन, और एक्सेसरीज
    ("OnePlus", "https://www.oneplus.com"),                  # मोबाइल और वायरलेस हेडफोन
    ("Sony", "https://www.sony.com"),                        # हेडफोन, ईयरफोन, मोबाइल
    ("Bose", "https://www.bose.com"),                        # प्रीमियम हेडफोन और स्पीकर्स
    ("JBL", "https://www.jbl.com"),                          # हेडफोन, स्पीकर्स
    ("Realme", "https://www.realme.com"),                    # मोबाइल, हेडफोन, और एक्सेसरीज
    ("Boat", "https://www.boat-lifestyle.com"),              # लोकप्रिय भारतीय हेडफोन और एक्सेसरीज ब्रांड
    ("Skullcandy", "https://www.skullcandy.com"),            # हेडफोन और ईयरफोन
    ("Anker (Soundcore)", "https://www.anker.com"),          # चार्जर्स, हेडफोन, और मोबाइल एक्सेसरीज
    ("Logitech", "https://www.logitech.com"),                # कंप्यूटर एक्सेसरीज, हेडफोन
    ("Bowers & Wilkins", "https://www.bowerswilkins.com"),   # हाई-फाई ऑडियो उपकरण
    ("Ikea", "https://www.ikea.com"),                         # इंटरनेशनल फर्नीचर और होम डेकोर ब्रांड
    ("Home Centre", "https://www.homecentre.in"),             # भारत में फर्नीचर और डेकोर के लिए लोकप्रिय
    ("Urban Ladder", "https://www.urbanladder.com"),          # ऑनलाइन होम डेकोर और फर्नीचर
    ("FabIndia", "https://www.fabindia.com"),                  # भारतीय हस्तशिल्प और होम डेकोर
    ("Pepperfry", "https://www.pepperfry.com"),                # ऑनलाइन फर्नीचर और डेकोर आइटम
    ("Godrej Interio", "https://www.godrejinterio.com"),       # इंडस्ट्रियल और होम फर्नीचर
    ("H&M Home", "https://www.hm.com/in/home"),                # फैशन और होम डेकोर ब्रांड
    ("West Elm", "https://www.westelm.com"),                    # मॉडर्न फर्नीचर और डेकोर
    ("Wayfair", "https://www.wayfair.com"),                     # ऑनलाइन फर्नीचर और डेकोर
    ("Chumbak", "https://www.chumbak.com"),                     # भारतीय डिजाइनर डेकोर आइटम्
    ("Ikea", "https://www.ikea.com"),                         # इंटरनेशनल फर्नीचर ब्रांड
    ("Godrej Interio", "https://www.godrejinterio.com"),       # भारत की प्रमुख फर्नीचर कंपनी
    ("Urban Ladder", "https://www.urbanladder.com"),           # ऑनलाइन फर्नीचर और होम डेकोर
    ("Pepperfry", "https://www.pepperfry.com"),                 # ऑनलाइन फर्नीचर मार्केटप्लेस
    ("Home Centre", "https://www.homecentre.in"),               # फर्नीचर और होम डेकोर
    ("Nilkamal", "https://www.nilkamalfurniture.com"),          # प्लास्टिक और वुडन फर्नीचर निर्माता
    ("Durian", "https://www.durian.in"),                        # लक्ज़री फर्नीचर ब्रांड
    ("Featherlite", "https://www.featherlitefurniture.com"),    # ऑफिस फर्नीचर निर्माता
    ("Royal Oak", "https://www.royaloakindia.com"),             # लक्ज़री होम फर्नीचर
    ("Evok", "https://www.evok.in"),                            # होम फर्नीचर ब्रांड (Ikea की सहायक कंपनी)
     ("Spacewood", "https://www.spacewood.in"),            # भारत की प्रमुख वुडेन फर्नीचर मैन्युफैक्चरिंग कंपनी
    ("Greenlam", "https://www.greenlam.com"),             # भारतीय लैमिनेट और वुड सर्फेसिंग ब्रांड
    ("Century Plyboards", "https://www.centuryply.com"),  # प्लायवुड और वुड प्रोडक्ट्स
    ("Durian", "https://www.durian.in"),                   # लक्ज़री फर्नीचर और वुड प्रोडक्ट्स
    ("Archidply", "https://www.archidply.com"),           # प्लायवुड, लैमिनेट्स और फर्नीचर मटेरियल
    ("Merino", "https://www.merinolaminates.com"),        # लैमिनेट और कॉम्पैक्ट शीट निर्माता
    ("Arauco", "https://www.arauco.cl/en"),               # इंटरनेशनल वुड प्रोसेसिंग कंपनी (चिली बेस्ड)
    ("Formica", "https://www.formica.com"),                # लैमिनेट्स और काउंटरटॉप मटेरियल
    ("Duratex", "https://www.duratex.com.br"),            # ब्राज़ील की बड़ी वुड और लैमिनेट कंपनी
    ("Greenply Industries", "https://www.greenply.com"),  # प्लायवुड, MDF, और फर्नीचर मटेरियल निर्माता
    ("Jaquar", "https://www.jaquar.com"),                # बाथरूम फिटिंग्स, शावर, फव्वारे
    ("Kajaria Ceramics", "https://www.kajariaceramics.com"),  # टाइल्स और सिरेमिक्स
    ("Somany Ceramics", "https://www.somanyceramics.com"),    # टाइल्स और बाथरूम प्रोडक्ट्स
    ("HSIL", "https://www.hsilgroup.com"),                      # सिरेमिक्स, टाइल्स, और फ्लशिंग सॉल्यूशंस
    ("Cera Sanitaryware", "https://www.cera-india.com"),        # बाथरूम फिटिंग्स और सैनेटरीवेयर
    ("Hindware", "https://www.hindwarehomes.com"),               # बाथरूम फिटिंग्स और टाइल्स
    ("Roca", "https://www.roca.com"),                            # इंटरनेशनल बाथरूम फिटिंग ब्रांड
    ("Asian Granito", "https://www.aglasiangranito.com"),       # टाइल्स और स्लैब्स
    ("Nitco", "https://www.nitco.in"),                           # टाइल्स और फ्लोरिंग प्रोडक्ट्स
    ("Johnson Tiles", "https://www.johnson-tiles.com"),          # टाइल्स और सिरेमिक्स
    ("Jaquar", "https://www.jaquar.com"),                  # भारत की सबसे बड़ी बाथरूम फिटिंग कंपनी
    ("Cera", "https://www.cera-india.com"),                # सस्ते और क्वालिटी नल और फिटिंग्स
    ("Hindware", "https://www.hindwarehomes.com"),         # बाथरूम और किचन फिटिंग्स
    ("Parryware", "https://www.parryware.in"),             # भारत में बहुत लोकप्रिय बाथरूम ब्रांड
    ("Kohler", "https://www.kohler.co.in"),                # प्रीमियम इंटरनेशनल ब्रांड
    ("Grohe", "https://www.grohe.co.in"),                  # जर्मन टेक्नोलॉजी आधारित प्रीमियम नल
    ("Delta Faucets", "https://www.deltafaucet.com"),      # अमेरिका की प्रसिद्ध नल कंपनी
    ("Moen", "https://www.moen.com"),                      # हाई क्वालिटी और प्रीमियम फिनिश ब्रांड
    ("Viking Faucets", "https://www.vikingrange.com"),     # USA बेस्ड लग्ज़री किचन व बाथरूम फिटिंग्स
    ("Plumber Faucets", "https://www.plumberbathware.com"),# भारत में जाना-माना किफायती ब्रांड
    ("Bharatiya Janata Party (BJP)", "https://www.bjp.org"),
    ("Indian National Congress (INC)", "https://www.inc.in"),
    ("Aam Aadmi Party (AAP)", "https://www.aamaadmiparty.org"),
    ("Communist Party of India (Marxist) - CPI(M)", "https://www.cpim.org"),
    ("Communist Party of India (CPI)", "https://www.communistparty.in"),
    ("Nationalist Congress Party (NCP)", "https://www.ncp.org.in"),
    ("Shiv Sena (Shinde Group)", "https://www.shivsena.in"),
    ("Shiv Sena (UBT)", "https://www.shivsenaubt.org"),
    ("Trinamool Congress (TMC)", "https://aitcofficial.org"),
    ("Bahujan Samaj Party (BSP)", "https://www.bspindia.org"),
    ("Samajwadi Party (SP)", "https://samajwadiparty.in"),
    ("Rashtriya Janata Dal (RJD)", "https://www.rjd.co.in"),
    ("Telangana Rashtra Samithi (BRS)", "https://www.trspartyonline.org"),
    ("YSR Congress Party (YSRCP)", "https://www.ysrcongress.com"),
    ("DMK (Dravida Munnetra Kazhagam)", "https://www.dmk.in"),
    ("AIADMK (All India Anna Dravida Munnetra Kazhagam)", "https://www.aiadmk.org"),
    ("Janata Dal (United)", "https://www.jdu.org.in"),
    ("Lok Janshakti Party", "https://www.lokjanshaktiparty.com"),
    ("Democratic Party (USA)", "https://democrats.org"),
    ("Republican Party (USA)", "https://www.gop.com"),
    ("Labour Party (UK)", "https://labour.org.uk"),
    ("Conservative Party (UK)", "https://www.conservatives.com"),
    ("Liberal Party of Canada", "https://liberal.ca"),
    ("Communist Party of China", "http://www.china.org.cn"),
    ("Liberal Democratic Party (Japan)", "https://www.jimin.jp"),
    ("BARTI (Dr. Babasaheb Ambedkar Research & Training Institute)", "https://barti.maharashtra.gov.in"),
    ("National Scholarship Portal (NSP)", "https://scholarships.gov.in"),
    ("MAHADBT (Maharashtra DBT Scholarships)", "https://mahadbt.maharashtra.gov.in"),
    ("AICTE Pragati & Saksham Schemes", "https://www.aicte-pragati-saksham-gov.in"),
    ("UGC Scholarships & Fellowships", "https://www.ugc.ac.in/ugc_schemes/"),
    ("Post Matric Scholarship for SC Students (Maharashtra)", "https://mahadbt.maharashtra.gov.in"),
    ("NSP SC/ST Scholarship for Higher Education", "https://scholarships.gov.in"),
    ("Minority Welfare Scholarships (MOMA)", "https://minorityaffairs.gov.in"),
    ("Eklavya Model Residential School (EMRS)", "https://emrs.tribal.gov.in"),
    ("Shivaji Maharaj", "https://www.maharashtratourism.gov.in/destination/chhatrapati-shivaji-maharaj-statue"),
    ("Bal Thackeray", "https://www.balthackeray.org/"),
    ("Uddhav Thackeray", "https://uddhavthackeray.org/"),
    ("Narayan Rane", "https://www.narayanrane.org/"),
    ("Sharad Pawar", "https://www.sharadpawar.org/"),
    ("Raj Thackeray", "https://www.rajthackeray.org/"),
    ("Devendra Fadnavis", "https://www.devendrafadnavis.com/"),
    ("Ashok Chavan", "https://www.ashokchavan.in/"),
    ("Bal Thackeray", "https://www.balthackeray.org/"),
    ("Uddhav Thackeray", "https://uddhavthackeray.org/"),
    ("Narayan Rane", "https://www.narayanrane.org/"),
    ("Sharad Pawar", "https://www.sharadpawar.org/"),
    ("Raj Thackeray", "https://www.rajthackeray.org/"),
    ("Devendra Fadnavis","https://www.devendrafadnavis.in/"),
    ("Ashok Chavan", "https://www.ashokchavan.in/"),
    ("Nitin Gadkari", "https://www.nitingadkari.org/"),
    ("Prithviraj Chavan", "http://www.prithvirajchavan.com/"),
    ("Eknath Shinde", "https://www.eknathshinde.com/"),
    ("Manohar Joshi", "https://www.manoharjoshi.org/"),
    ("Vilasrao Deshmukh", "https://www.vilasraodeshmukh.org/"),
    ("Pankaja Munde", "https://www.pankajamunde.org/"),
    ("Sushil Kumar Shinde", "https://www.sushilkumarshinde.in/"),
    ("Sonia Gandhi", "https://www.soniagandhi.org/"),
    ("Rahul Gandhi", "https://www.rahulgandhi.in/"),
    ("Prakash Ambedkar", "https://www.prakashambedkar.com/"),
    ("Baba Saheb Ambedkar", "https://www.babasahebambedkar.com/"),
     ("Cold Rolling Mill", "https://www.sms-group.com/"),
    ("Hot Rolling Mill", "https://www.primetals.com/"),
    ("Steel Rebar Rolling Mill", "https://www.meerutrollingmill.com/"),
    ("Section Rolling Mill", "https://www.abb.com/"),
    ("Billet Caster", "https://www.fivesgroup.com/"),
    ("Roller Table", "https://www.andritz.com/"),
    ("Pinch Roll", "https://www.mampl.com/"),
    ("Cooling Bed", "https://www.rathi.com/"),
    ("Straightener Machine", "https://www.yoder.com/"),
    ("Shearing Machine", "https://www.gandhi.in/"),
    ("Reversible Rolling Mill", "https://www.fushunmachine.com/"),
      ("UltraTech Cement", "https://www.ultratechcement.com"),
    ("Ambuja Cement", "https://www.ambujacement.com"),
    ("ACC Cement", "https://www.acclimited.com"),
    ("Birla White Cement", "https://www.birla-white.com"),
    ("JSW Cement", "https://www.jswcement.in"),
    ("Lafarge India", "https://www.lafarge.in"),
    ("Saint-Gobain", "https://www.saint-gobain.in"),
    ("Hindalco", "https://www.hindalco.com"),
    ("Kajaria Ceramics", "https://www.kajariaceramics.com"),
    ("HR Johnson", "https://www.hrjohnsonindia.com"),
    ("Asian Paints", "https://www.asianpaints.com"),
    ("PPC Cement", "https://www.prismjohnson.in"),
    ("Godrej Interio", "https://www.godrejinterio.com"),
    ("Blue Star", "https://www.bluestarindia.com"),
    ("Shree Cement", "https://www.shreecement.com"),
    ("Tata Steel", "https://www.tatasteel.com"),
    ("Laxmi Group", "https://www.laxmi-group.com"),
    ("Ramco Cement", "https://www.theramcocements.com"),
    ("Reliance Cement", "https://www.reliancecement.com"),
    ("Mahalaxmi Infra", "https://www.mahalaxmiinfra.com"),
    ("Cello", "https://www.celloglobal.com"),
    ("Milton", "https://www.milton.in"),
    ("Tupperware", "https://www.tupperwareindia.com"),
    ("Pigeon", "https://www.pigeonindia.com"),
    ("Signoraware", "https://www.signoraware.com"),
    ("Butterfly India", "https://www.butterflyindia.com"),
    ("Prestige", "https://www.prestigexclusive.in"),
    ("Nirlon", "https://www.nirlonindia.com"),
    ("Crockery World", "https://www.crockeryworld.in"),
    ("Plastimo", "https://www.plastimo.in"),
    ("Borosil", "https://www.borosil.com"),
    ("Cinthol", "https://www.cinthol.com"),
    ("Lifelong", "https://www.lifelongindia.com"),
    ("Gala", "https://www.galaclean.com"),
    ("Crest", "https://www.crestglobal.in"),
    ("Hindware", "https://www.hindwarehomes.com"),
    ("Varmora", "https://www.varmora.com"),
    ("Siddhivinayak", "https://www.siddhivinayakplastics.com"),
    ("Mikasa", "https://www.mikasa.com"),
    ("Speedtest by Ookla", "https://www.speedtest.net"),
    ("Fast.com", "https://fast.com"),
    ("TestMy.net", "https://testmy.net"),
    ("SpeedOf.Me", "https://www.speedof.me"),
    ("Xfinity Speed Test", "https://speedtest.xfinity.com"),
    ("Bandwidth Place", "https://www.bandwidthplace.com"),
    ("JioFiber", "https://www.jio.com/fiber"),
    ("Airtel Xstream Fiber", "https://www.airtel.in/broadband"),
    ("BSNL Bharat Fiber", "https://www.bsnl.co.in"),
    ("ACT Fibernet", "https://www.actcorp.in"),
    ("Hathway Broadband", "https://www.hathway.com"),
    ("You Broadband", "https://www.youbroadband.in"),
    ("Tata Sky Broadband", "https://www.tataskybroadband.in"),
    ("MTNL Broadband", "https://www.mtnl.net.in"),
    ("Excitel Broadband", "https://www.excitel.com"),
    ("Siti Broadband", "https://www.siticommunications.com"),
    ("Cadbury", "https://www.cadburyindia.com"),
    ("Nestlé", "https://www.nestle.in"),
    ("Mars", "https://www.mars.com"),
    ("Ferrero Rocher", "https://www.ferrerorocher.in"),
    ("Lindt", "https://www.lindt.com"),
    ("Hershey's", "https://www.hersheys.com"),
    ("Amul", "https://www.amul.com"),
    ("Ghirardelli", "https://www.ghirardelli.com"),
    ("Toblerone", "https://www.toblerone.com"),
    ("Milka", "https://www.milka.com"),
     ("Coca-Cola", "https://www.coca-colaindia.com"),
    ("Pepsi", "https://www.pepsicoindia.co.in"),
    ("Sprite", "https://www.coca-colaindia.com"),
    ("Fanta", "https://www.coca-colaindia.com"),
    ("Mountain Dew", "https://www.pepsicoindia.co.in"),
    ("Thums Up", "https://www.coca-colaindia.com"),
    ("7UP", "https://www.pepsicoindia.co.in"),
    ("Mirinda", "https://www.pepsicoindia.co.in"),
    ("Coca-Cola Zero Sugar", "https://www.coca-colaindia.com"),
    ("Aquafina", "https://www.pepsicoindia.co.in"),
    ("Lays", "https://www.lays.com"),
    ("Kurkure", "https://www.kurkure.com"),
    ("Pringles", "https://www.pringles.com"),
    ("Bingo", "https://www.bingobringit.com"),
    ("Haldiram's", "https://www.haldirams.com"),
    ("Britannia", "https://www.britannia.co.in"),
    ("Parle", "https://www.parleproducts.com"),
    ("Yippee", "https://www.yippee.com"),
    ("Uncle Chips", "https://www.lays.com"),
    ("MTR", "https://www.mtrfoods.com"),
    ("Lakmé", "https://www.lakmeindia.com"),
    ("Maybelline", "https://www.maybelline.com"),
    ("L'Oréal Paris", "https://www.lorealparis.co.in"),
    ("Revlon", "https://www.revlon.com"),
    ("MAC Cosmetics", "https://www.maccosmetics.in"),
    ("Colorbar", "https://www.colorbarcosmetics.com"),
    ("NARS", "https://www.narscosmetics.com"),
    ("Faces Canada", "https://www.facescanada.com"),
    ("Nykaa", "https://www.nykaa.com"),
    ("The Body Shop", "https://www.thebodyshop.in"),
    ("Estee Lauder", "https://www.esteelauder.in"),
    ("Bourjois", "https://www.bourjois.com"),
    ("SUGAR Cosmetics", "https://www.sugarcosmetics.com"),
    ("Sephora", "https://www.sephora.com"),
    ("Lakmé Absolute", "https://www.lakmeabsolute.com"),
     ("National Bank for Agriculture and Rural Development (NABARD)", "https://www.nabard.org"),
    ("Indian Council of Agricultural Research (ICAR)", "https://www.icar.org.in"),
    ("Agricultural and Processed Food Products Export Development Authority (APEDA)", "https://www.apeda.gov.in"),
    ("Ministry of Agriculture & Farmers Welfare", "https://www.agriportal.gov.in"),
    ("Food and Agriculture Organization (FAO)", "https://www.fao.org"),
    ("Krishi Vigyan Kendra (KVK)", "https://www.kvk.icar.gov.in"),
    ("Agri Market", "https://www.agriculturemarket.com"),
    ("Agri India", "https://www.agriindia.in"),
    ("ICICI Bank Agriculture", "https://www.icicibank.com/agriculture"),
    ("Pest Control India", "https://www.pestcontrolindia.com"),
    ("National Plant Protection Organization (NPPO)", "https://www.nppoindia.gov.in"),
    ("Indian Agricultural Research Institute (IARI)", "https://www.iari.res.in"),
    ("Crop Protection and Pest Management (CIPM)", "https://www.cipm.in"),
    ("Pest Control Products Board", "https://www.pcpb.co.in"),
    ("FAO - Integrated Pest Management (IPM)", "https://www.fao.org/ipm"),
    ("PestNet", "https://www.pestnet.org"),
    ("Plantwise (CABI)", "https://www.plantwise.org"),
    ("IPM - Ministry of Agriculture, India", "https://www.agriportal.gov.in"),
    ("ICAR - Plant Protection", "https://www.icar.org.in"),
    ("Airtel", "https://www.airtel.in"),
    ("Jio", "https://www.jio.com"),
    ("Vodafone Idea (Vi)", "https://www.myvi.in"),
    ("BSNL", "https://www.bsnl.co.in"),
    ("MTNL", "https://www.mtnl.net.in"),
    ("Tata Tele Services", "https://www.tatateleservices.com"),
    ("Aircel", "https://www.aircel.com"),
    ("Reliance Communications", "https://www.reliancecommunications.in"),
    ("MTS India", "https://www.mtsindia.in"),
    ("Virgin Mobile India", "https://www.virginmobile.in"),
    ("Balrampur Chini Mills", "https://www.balrampurchinmills.com"),
    ("Shree Renuka Sugars", "https://www.renukasugars.com"),
    ("Dwarikesh Sugar Industries", "https://www.dwarikeshsugar.com"),
    ("Triveni Engineering & Industries", "https://www.trivenigroup.com"),
    ("EID Parry (India)", "https://www.eidparry.com"),
    ("Uttam Sugar Mills", "https://www.uttamsugar.com"),
    ("Sambhar Salts Limited", "https://www.sambharsalt.com"),
    ("Sugarcane Growers Association", "https://www.sugarcane.org"),
    ("Bajaj Hindusthan Sugar Limited", "https://www.bajajhindusthan.com"),
    ("The National Federation of Cooperative Sugar Factories", "https://www.nfcsf.org"),
    ("Avadh Sugar & Energy", "https://www.avadhsugar.com"),
    ("Kesar Enterprises", "https://www.kesarenterprise.com"),
    ("Maharashtra State Co-op Sugar Factories Federation", "https://www.msfsf.in"),
    ("Simbhaoli Sugars", "https://www.simbhaolisugars.com"),
    ("Agarbathi & Fireworks (Asha Fireworks)", "https://www.ashafireworks.com"),
    ("Vishnu Fireworks", "https://www.vishnufireworks.com"),
    ("Shree Krishna Fireworks", "https://www.shreekrishnaworks.com"),
    ("Standard Fireworks", "https://www.standardfireworks.com"),
    ("Sri Kaliswari Fireworks", "https://www.kaliswarifireworks.com"),
    ("Jumbo Fireworks", "https://www.jumbofireworks.com"),
    ("Lalitha Fireworks", "https://www.lalithafireworks.com"),
    ("Kali Fireworks", "https://www.kalifireworks.com"),
    ("Nadar Fireworks", "https://www.nadarfireworks.com"),
    ("Bharat Fireworks", "https://www.bharatfireworks.com"),
    ("FARIDA Fireworks", "https://www.faridafireworks.com"),
    ("Goddess Fireworks", "https://www.goddessfireworks.com"),
    ("Mysore Deep Perfumery Works", "https://www.mysoredeep.com"),
    ("Fireworks Manufacturers Association (FMA)", "https://www.fmaindia.org"),
    ("Explosives India Limited", "https://www.explosivesindia.com"),
    ("Steam", "https://store.steampowered.com"),
    ("Epic Games", "https://www.epicgames.com/store"),
    ("GOG", "https://www.gog.com"),
    ("Ubisoft", "https://www.ubisoft.com"),
    ("EA Games", "https://www.ea.com"),
    ("Blizzard Entertainment", "https://us.battle.net"),
    ("Rockstar Games", "https://www.rockstargames.com"),
    ("Nintendo", "https://www.nintendo.com"),
    ("PlayStation Store", "https://store.playstation.com"),
    ("Xbox Store", "https://www.microsoft.com/en-us/store/b/xbox"),
    ("Bethesda Softworks", "https://bethesda.net"),
    ("Razer", "https://www.razer.com"),
    ("CD Projekt Red", "https://www.cdprojekt.com"),
    ("Square Enix", "https://www.square-enix.com"),
    ("Activision", "https://www.activision.com"),
    ("Valve Corporation", "https://www.valvesoftware.com"),
    ("Minecraft", "https://www.minecraft.net"),
    ("Roblox", "https://www.roblox.com"),
    ("GameSpot", "https://www.gamespot.com"),
    ("IGN", "https://www.ign.com"),
    ("BCCI (Board of Control for Cricket in India)", "https://www.bcci.tv"),
    ("ICC (International Cricket Council)", "https://www.icc-cricket.com"),
    ("NBA (National Basketball Association)", "https://www.nba.com"),
    ("NFL (National Football League)", "https://www.nfl.com"),
    ("MLB (Major League Baseball)", "https://www.mlb.com"),
    ("FIFA (International Federation of Association Football)", "https://www.fifa.com"),
    ("ATP (Association of Tennis Professionals)", "https://www.atptour.com"),
    ("WTA (Women's Tennis Association)", "https://www.wtatennis.com"),
    ("Horse Riding Federation of India", "https://www.horseindianfederation.com"),
    ("Polo Club", "https://www.poloclub.com"),
    ("UCI (Union Cycliste Internationale)", "https://www.uci.org"),
    ("PGA Tour", "https://www.pgatour.com"),
    ("Formula 1", "https://www.formula1.com"),
    ("IOC (International Olympic Committee)", "https://www.olympic.org"),
    ("Rugby World Cup", "https://www.rugbyworldcup.com"),
    ("F1 Racing", "https://www.f1racing.com"),
    ("IPL (Indian Premier League)", "https://www.iplt20.com"),
    ("WWE (World Wrestling Entertainment)", "https://www.wwe.com"),
    ("UFC (Ultimate Fighting Championship)", "https://www.ufc.com"),
    ("MLB (Major League Baseball)", "https://www.mlb.com"),
    ("Tennis Australia", "https://www.tennis.com.au"),
    ("Vicco", "https://www.viccolabs.com"),
    ("Patanjali Ayurved", "https://www.patanjaliayurved.net"),
    ("Dabur India", "https://www.dabur.com"),
    ("Himalaya", "https://www.himalayawellness.com"),
    ("Baidyanath", "https://www.baidyanath.com"),
    ("Zandu", "https://www.zanduayurveda.com"),
    ("Kama Ayurveda", "https://www.kamaayurveda.com"),
    ("Forest Essentials", "https://www.forestessentialsindia.com"),
    ("Biotique", "https://www.biotique.com"),
    ("Amway India", "https://www.amway.in"),
    ("Morpheme Remedies", "https://www.morphemeremedies.com"),
    ("Charak Pharma", "https://www.charak.com"),
    ("Sunsilk", "https://www.sunsilk.in"),
    ("Nivea India", "https://www.nivea.in"),
    ("Garnier", "https://www.garnier.in"),
    ("L'Oréal India", "https://www.lorealparis.co.in"),
    ("Lakmé", "https://www.lakmeindia.com"),
    ("Pond's", "https://www.ponds.in"),
    ("Vaseline", "https://www.vaseline.com"),
    ("Olay", "https://www.olay.in"),
    ("Dove India", "https://www.dove.com/in"),("Nagpur Municipal Corporation", "https://www.nmcnagpur.gov.in"),
    ("Nagpur Tourism", "https://www.nagpurtourism.com"),
    ("Nagpur News", "https://www.nagpurtoday.in"),
    ("Nagpur University (RTMNU)", "https://www.nagpuruniversity.org"),
    ("Orange City Water", "https://www.ocw.nagpur.org.in"),
    ("Nagpur District", "https://nagpur.nic.in"),
    ("Nagpur Police", "https://www.nagpurcitypolice.in"),
    ("Nagpur Railway", "https://www.nagpurdivision.in"),
    ("Nagpur Airport", "https://www.macaero.in"),
    ("Nagpur Metro", "https://www.nagpurmetro.org"),
    ("Vidarbha Chamber of Commerce", "https://www.vccnagpur.com"),
    ("Nagpur Municipal Corporation - Citizen Services", "https://www.nagpur.gov.in"),
    ("Nagpur District Court", "https://www.nagpur.courts.gov.in"),
    ("Nagpur City News", "https://www.nagpurcitynews.com"),
    ("Nagpur Mahila Nagarpalika", "https://www.nmnagpur.org.in"),
    ("Nagpur Metropolitan Region Development Authority", "https://www.nmrdanagpur.org"),
     ("MGNREGA (Mahatma Gandhi National Rural Employment Guarantee Act)", "https://nrega.nic.in"),
    ("PMAY-G (Pradhan Mantri Awas Yojana - Gramin)", "https://pmayg.nic.in"),
    ("PMGSY (Pradhan Mantri Gram Sadak Yojana)", "https://www.pmgsy.gov.in"),
    ("NRLM (National Rural Livelihood Mission)", "https://aajeevika.gov.in"),
    ("Deendayal Antyodaya Yojana - National Urban Livelihoods Mission (DAY-NULM)", "https://nulm.gov.in"),
    ("Swachh Bharat Mission (Gramin)", "https://swachhbharatmission.gov.in"),
    ("Bharat Nirman", "http://www.bharatnirman.gov.in"),
    ("National Rural Health Mission (NRHM)", "https://nhm.gov.in"),
    ("Pradhan Mantri Krishi Sinchayee Yojana (PMKSY)", "http://pmksy.gov.in"),
    ("Soil Health Management", "https://www.nrsm.gov.in"),
    ("Pradhan Mantri Fasal Bima Yojana (PMFBY)", "https://www.pmfby.gov.in"),
    ("Rural Electrification Corporation (REC)", "https://www.recindia.nic.in"),
    ("National Rural Development Institute (NIRD)", "https://www.nird.org.in"),
    ("State Rural Development Missions", "http://www.srdm.in"),
    ("National Social Assistance Program (NSAP)", "https://nsap.nic.in"),
    ("Atal Mission for Rejuvenation and Urban Transformation (AMRUT)", "http://amrut.gov.in"),
    ("Rural Housing Fund", "https://www.nhb.org.in"),
    ("National Urban Rural Mission", "https://nurm.gov.in"),
    ("Pradhan Mantri Gramodaya Yojana", "https://www.pmgov.in"),
    ("Rural Development Ministry", "https://rural.nic.in"),
    ("FabIndia", "https://www.fabindia.com"),
    ("Handloom Mark", "https://www.handloommark.com"),
    ("Channapatna Handicrafts", "https://www.channapatnahandicrafts.com"),
    ("Khadi and Village Industries Commission (KVIC)", "https://www.kvic.org.in"),
    ("Jaypore", "https://www.jaypore.com"),
    ("The Cotton Textiles Export Promotion Council (TEXPROCIL)", "https://texprocil.org"),
    ("Sambalpuri Handloom", "https://www.sambalpurihandloom.com"),
    ("Bunkar", "https://www.bunkar.com"),
    ("India Handloom Brand", "https://www.indiahandloombrand.gov.in"),
    ("Tantuja (West Bengal Handloom)", "https://www.tantuja.com"),
    ("Kalanjali", "https://www.kalanjali.com"),
    ("Loomkart", "https://www.loomkart.com"),
    ("Vastra Udyog", "https://www.vastraudyog.com"),
    ("Uttarakhand Handloom & Handicraft", "https://www.uttarakhandhandloom.com"),
    ("Madhya Pradesh Handloom", "https://www.mphandloom.com"),
    ("Narayan Sewa Sansthan Handloom", "https://www.narayansewasansthan.org/handloom"),
    ("Weavers' Studio", "https://www.weaversstudio.com"),
    ("Fabrics of India", "https://www.fabricsofindia.com"),
    ("Hunar Haat", "https://www.hunarhaat.org"),
    ("Banarasi Saree", "https://www.banarasifashion.com"),
    ("Silk Weaving Industries", "https://www.silkweavingindustries.com"),
    ("Muze", "https://muze.gov.in"),
    ("ES", "https://esahakar.gov.in"),
    ("Mian", "https://mian.gov.in"),
    ("Namo Kisan", "https://namokisan.gov.in"),
    ("PM Kisan", "https://pmkisan.gov.in"),
    ("Agmarknet", "https://agmarknet.gov.in"),
    ("eNAM", "https://enam.gov.in"),
    ("Soil Health Card", "https://soilhealth.dac.gov.in"),
    ("Fertilizer Subsidy", "https://fert.nic.in"),
    ("Rashtriya Krishi Vikas Yojana", "https://rkvy.nic.in"),

    ]





   # Sirf title aur url nikal ke ek naya list banao
    filtered_data = [(item[0], item[1]) for item in sample_data]

    # Insert karo sirf title aur url
    cursor.executemany("INSERT OR IGNORE INTO search_items (title, url) VALUES (?, ?)", filtered_data)

    conn.commit()
    conn.close()
    print("✅ Database initialized with sample data (duplicates ignored).")

if __name__ == "__main__":
    initialize_database()