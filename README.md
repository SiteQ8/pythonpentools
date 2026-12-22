<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="Python Pentools">
  </picture>
</p>
<!-- /logo -->

# Python Pentools

Two small Python scripts for the first step of a test, which is to find out what a site shows to anyone who asks.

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
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Python Pentools is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). When browsers adopt a new security header, the script is run on a site that sends it, and what it prints becomes the example in the chapter on applications. It adds:

- The country a site’s address belongs to, the first question when the rules ask for data to stay inside the state (chapter 8, Network and Cloud Security, Residency and Sovereignty)
- What a server says about itself in its response headers, such as the name of its software, before any testing starts (chapter 9, Application Security and Open Banking)

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

&rlm;Python Pentools برنامجان صغيران بلغة بايثون لأول خطوة في الاختبار، وهي معرفة ما يظهره الموقع لكل من يسأل: عنوانه وأسماؤه الفرعية وترويسات استجابته.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

حين تعتمد المتصفحات ترويسة أمنية جديدة يجرب البرنامج على موقع يرسلها، ويصير ما يطبعه مثالا في فصل التطبيقات.

- ما يقوله الخادم عن نفسه في ترويسات الاستجابة، كاسم برنامجه، قبل أن يبدأ أي اختبار (الفصل 9، أمن التطبيقات والتطوير الآمن)
- البلد الذي يتبعه عنوان الموقع، وهو أول سؤال حين تشترط القواعد بقاء البيانات داخل الدولة (الفصل 10، أمن الحوسبة السحابية)

<br clear="both">

</div>
<!-- /about -->

## License

MIT, see [LICENSE](LICENSE).
