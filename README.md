# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> Python Pentools

<!-- film -->
![Ten seconds of Python Pentools: the first script prints the headers, the address and the country of an invented shop, and the second finds four of twelve names](about/flow.gif)

The first things to learn about a site before testing it.

**[How it works](https://github.3li.info/pythonpentools/)** | [بالعربية](#بالعربية)
<!-- /film -->

Two small Python scripts that find out what a site shows to anyone who asks.

They are for learning, and for sites you own or have written permission to test. Testing a system without permission is a crime in Kuwait and across the Gulf, whatever the intention.

## The scripts

| Script | What it does | How it is run |
|---|---|---|
| [inforecon.py](inforecon.py) | Prints the headers a site sends, its IP address, and the location, region, city and country that ipinfo.io gives for that address | `python3 inforecon.py example.com` |
| [discover_subdomains.py](discover_subdomains.py) | Takes names from a list, asks for `http://name.domain` with each one, and prints those that answer | `python3 discover_subdomains.py example.com` |

## Before you run them

- Both need Python 3 and the `requests` package: `pip3 install requests`.
- `inforecon.py` takes the name of the site, such as `example.com`. When the site does not answer, or its certificate is not valid, it says so and stops.
- `inforecon.py` sends the IP address to ipinfo.io. The answer is the place of the network that holds the address, which can be a hosting company in another country.
- `discover_subdomains.py` needs a list that is not in this repository: a file named `subdomains-1000.txt` in the folder you run it from, with one name on each line.
- Neither waits for long: `inforecon.py` gives a site ten seconds, and `discover_subdomains.py` passes over a name that has not answered in five.
- `python3 tests/test_scripts.py` tries both scripts with made-up answers, without asking any site.

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Chapter 8 of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), starts from the country of an address when data has to stay inside the state. Chapter 9 looks at what a server says about itself in its headers.

Python Pentools is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
أول ما تجمعه عن الموقع قبل اختباره.

**[شرحها](https://github.3li.info/pythonpentools/ar/)**
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

يبدأ الفصل العاشر من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) من بلد العنوان حين يجب أن تبقى البيانات داخل الدولة، ويقرأ الفصل التاسع ما يقوله الخادم عن نفسه في ترويساته.

&rlm;Python Pentools من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## License

MIT, see [LICENSE](LICENSE).
