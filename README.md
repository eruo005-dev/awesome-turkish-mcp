# Awesome Turkish MCP [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](http://creativecommons.org/publicdomain/zero/1.0/) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> Türk geliştiriciler ve Türkiye'ye özel servisler için **Model Context Protocol (MCP)** sunucuları rehberi.
> A curated directory of **Model Context Protocol (MCP)** servers relevant to Turkey and Turkish services.

Bu liste, Türkiye'ye özel servisleri ve verileri entegre etmek isteyen Türk geliştiriciler ve LLM/agent geliştiricileri içindir.

*This list is for Turkish developers and LLM/agent builders who want to integrate Turkey-specific services and data.*

**Model Context Protocol (MCP)**, dil modellerinin (LLM) harici veri kaynaklarına ve araçlara standart bir arayüz üzerinden bağlanmasını sağlayan açık bir protokoldür. Bu liste, Türkiye'ye özgü verilere (döviz kurları, mevzuat, borsa, hava durumu, kamu servisleri) erişen MCP sunucularını bir araya getirir; böylece herhangi bir LLM veya agent geliştiricisi Türkçe ve Türkiye odaklı kaynaklara kolayca bağlanabilir.

*MCP is an open protocol that lets LLMs and agents connect to external data and tools through a standard interface. This list gathers MCP servers that expose Turkey-specific data so any agent builder can plug into Turkish data.*

---

## İçindekiler / Table of Contents

- [MCP nedir?](#mcp-nedir)
- [Lejant / Legend](#lejant--legend)
- [Finans & Ekonomi](#finans--ekonomi)
- [Hukuk & Mevzuat](#hukuk--mevzuat)
- [Devlet & Kamu](#devlet--kamu)
- [Hava Durumu & Coğrafya](#hava-durumu--coğrafya)
- [E-Ticaret](#e-ticaret)
- [Haber & Medya](#haber--medya)
- [Genel Türkçe NLP](#genel-türkçe-nlp)
- [Ajans ve Stüdyo Dizinleri](#ajans-ve-stüdyo-dizinleri)
- [Kendi Türkçe MCP Sunucunu Yaz](#kendi-türkçe-mcp-sunucunu-yaz)
- [Katkıda Bulunma / Contributing](#katkıda-bulunma--contributing)
- [Lisans / License](#lisans--license)

---

## MCP nedir?

**Model Context Protocol (MCP)**, Anthropic tarafından açık kaynak olarak duyurulan ve LLM tabanlı uygulamaların (Claude Desktop, IDE eklentileri, özel agent'lar vb.) dış sistemlere bağlanması için ortak bir "fiş standardı" sunan bir protokoldür. USB-C'nin cihazlar için yaptığını MCP, yapay zeka uygulamaları için yapar: tek bir standart arayüz.

Bir **MCP sunucusu**, bir veri kaynağını veya aracı (örneğin bir API, veritabanı veya dosya sistemi) MCP üzerinden dışa açar. Bir **MCP istemcisi** (host) ise bu sunuculara bağlanarak modelin bu araçları kullanmasını sağlar. Bir sunucu genellikle üç tür yetenek sunar:

- **Tools (Araçlar):** Modelin çağırabileceği, yan etkileri olabilen fonksiyonlar (örn. "şu tarihteki dolar kurunu getir").
- **Resources (Kaynaklar):** Modele bağlam olarak sunulan veriler (örn. bir mevzuat metni).
- **Prompts (İstemler):** Yeniden kullanılabilir, parametreli istem şablonları.

Resmi dokümantasyon: [modelcontextprotocol.io](https://modelcontextprotocol.io)

---

## Lejant / Legend

| İşaret | Anlamı |
|--------|--------|
| 🇹🇷 | Türkiye'ye özel veri / Turkey-specific data |
| 🧪 | Topluluk projesi / Community project |
| 🏛️ | Resmi / kurumsal sahip / Official or institutional owner |
| 🔜 | Yakında / Coming soon |

> Bu listedeki tüm projeler bağımsız geliştiriciler veya topluluk tarafından üretilmiştir. "Resmi" işareti yalnızca bir kurumun **kendi** sunucusu için kullanılır. Bilinen hiçbir Türk kamu kurumu henüz resmi bir MCP sunucusu yayımlamamıştır; bu nedenle aşağıdaki çoğu giriş topluluk projesidir (🧪).

---

## Finans & Ekonomi

Döviz, borsa, fon ve makroekonomik verilere erişen MCP sunucuları.

| Sunucu | Açıklama | Dil | Tür | Bağlantı |
|--------|----------|-----|-----|----------|
| **doviz-mcp** 🇹🇷 🧪 🔜 | TCMB (Türkiye Cumhuriyet Merkez Bankası) döviz kurlarını MCP üzerinden sunar. *Bu listenin yazarına ait projedir; sahip kullanıcı adı yayımlanınca bağlantı eklenecektir.* | Python | Topluluk | *(yakında — owner placeholder)* |
| **borsa-mcp** 🇹🇷 🧪 | Borsa İstanbul (BIST) ve ABD borsaları, TEFAS fonları, kripto ve döviz verisi. KAP ve Yahoo Finance kaynaklı 26 araç. | Python | Topluluk | [saidsurucu/borsa-mcp](https://github.com/saidsurucu/borsa-mcp) |

---

## Hukuk & Mevzuat

Türk hukuk kaynakları, içtihat ve mevzuat arama sunucuları.

| Sunucu | Açıklama | Dil | Tür | Bağlantı |
|--------|----------|-----|-----|----------|
| **yargi-mcp** 🇹🇷 🧪 | Türk hukuk veritabanları: Yargıtay, Danıştay, Anayasa Mahkemesi, emsal kararlar, KİK, Rekabet Kurumu ve Sayıştay kararları. | Python | Topluluk | [saidsurucu/yargi-mcp](https://github.com/saidsurucu/yargi-mcp) |
| **mevzuat-mcp** 🇹🇷 🧪 | T.C. Adalet Bakanlığı Mevzuat Bilgi Sistemi (mevzuat.gov.tr) üzerinden Türk mevzuatında arama ve metin getirme. | Python | Topluluk | [saidsurucu/mevzuat-mcp](https://github.com/saidsurucu/mevzuat-mcp) |

---

## Devlet & Kamu

E-Devlet, kamu kurumları ve resmi açık veri servisleri için MCP sunucuları.

> Bu kategori katkı bekliyor / **Contributions welcome.** E-Devlet, açık veri portalları (data.gov.tr), belediye servisleri veya benzeri kaynaklara erişen güvenilir bir MCP sunucusu biliyorsanız [katkıda bulunun](CONTRIBUTING.md). Lütfen yalnızca gerçekten var olan ve çalışan projeleri önerin.

---

## Hava Durumu & Coğrafya

Türkiye hava durumu, meteoroloji ve coğrafi veri sunucuları.

| Sunucu | Açıklama | Dil | Tür | Bağlantı |
|--------|----------|-----|-----|----------|
| **mcp-turkey-weather** 🇹🇷 🧪 | Türkiye şehirleri için anlık durum, saatlik tahmin, hava kalitesi, şehir karşılaştırma ve aktivite önerileri (OpenWeather API). | Python | Topluluk | [emredeveloper/mcp-turkey-weather](https://github.com/emredeveloper/mcp-turkey-weather) |
| **hava-durumu-mcp** 🇹🇷 🧪 🔜 | MGM (Meteoroloji Genel Müdürlüğü) verileriyle Türkiye hava durumu sunucusu. *Bu listenin yazarı tarafından geliştiriliyor; yayımlanınca bağlantı eklenecektir.* | Python | Topluluk | *(yakında)* |

---

## E-Ticaret

Türkiye pazaryerleri, kargo takibi ve ödeme servisleri için MCP sunucuları.

> Bu kategori katkı bekliyor / **Contributions welcome.** Türkiye'ye özgü bir e-ticaret, kargo veya ödeme servisi için MCP sunucusu biliyorsanız [katkıda bulunun](CONTRIBUTING.md).

---

## Haber & Medya

Türkçe haber kaynakları, RSS ve medya servisleri için MCP sunucuları.

> Bu kategori katkı bekliyor / **Contributions welcome.** Türkçe haber/medya kaynaklarına erişen güvenilir bir MCP sunucusu biliyorsanız [katkıda bulunun](CONTRIBUTING.md).

---

## Genel Türkçe NLP

Türkçe doğal dil işleme (morfoloji, normalizasyon, varlık ismi tanıma vb.) araçlarını MCP olarak sunan sunucular.

> Bu kategori katkı bekliyor / **Contributions welcome.** Türkçe NLP araçlarını (ör. zemberek, morfolojik analiz, deasciifier) MCP üzerinden sunan bir proje biliyorsanız [katkıda bulunun](CONTRIBUTING.md).

---

## Ajans ve Stüdyo Dizinleri

Türkiye'de ajans, yazılım firması ve hizmet sağlayıcı aramak için kullanılan dizin ve pazaryeri MCP sunucuları.

| Sunucu | Açıklama | Dil | Tür | Bağlantı |
|--------|----------|-----|-----|----------|
| **dijitalajanslar-mcp** 🇹🇷 🏛️ | dijitalajanslar.com'daki (DAX) Türkiye dijital ajanslarını arama, karşılaştırma ve reklam ödüllerinde arama yapma olanağı sunan ücretsiz uzak MCP sunucusu (`https://mcp.dijitalajanslar.com/mcp`). | Belirtilmemiş | Resmi | [Edvido/dijitalajanslar-mcp](https://github.com/Edvido/dijitalajanslar-mcp) |
| **edvido-mcp** 🇹🇷 🏛️ | Edvido üzerinden Türkiye'deki, Birleşik Arap Emirlikleri'ndeki ve diğer ülkelerdeki dijital ajansları ve yazılım firmalarını arayan, karşılaştıran ve reklam ödüllerinde arama yapan ücretsiz uzak MCP sunucusu (`https://mcp.edvido.com/mcp`). | Belirtilmemiş | Resmi | [Edvido/edvido-mcp](https://github.com/Edvido/edvido-mcp) |
| **pilates-mcp** 🇹🇷 🏛️ | Pilates Rehberi üzerinden Türkiye'deki Pilates stüdyolarını arama ve tahmini fiyat aralıklarını görüntüleme olanağı sunan ücretsiz uzak MCP sunucusu (`https://mcp.pilatesrehberi.com/mcp`); rezervasyon veya ödeme yapmaz. | TypeScript | Resmi | [pilatesrehberi/pilates-mcp](https://github.com/pilatesrehberi/pilates-mcp) |

---

## Kendi Türkçe MCP Sunucunu Yaz

Türkiye'ye özel bir veri kaynağını (bir API, açık veri seti veya kendi servisin) MCP üzerinden dışa açmak şaşırtıcı derecede kolaydır. Resmi Python SDK'sı (`mcp`) ve onun üzerine kurulu `FastMCP` arayüzü ile birkaç satırda bir sunucu yazabilirsin.

**1. Kurulum**

```bash
pip install "mcp[cli]"
# veya
uv add "mcp[cli]"
```

**2. Basit bir sunucu iskeleti**

Aşağıdaki örnek, bir döviz kuru aracı sunan minimal bir Türkçe MCP sunucusudur:

```python
from mcp.server.fastmcp import FastMCP

# Sunucu örneğini oluştur
mcp = FastMCP("Doviz")

@mcp.tool()
def dolar_kuru(tarih: str = "bugun") -> str:
    """Belirtilen tarihteki TCMB dolar satış kurunu döndürür.

    Args:
        tarih: 'YYYY-MM-DD' biçiminde tarih ya da 'bugun'.
    """
    # Burada TCMB API'sine istek atıp sonucu döndürürsün.
    # Bu yalnızca bir iskelettir:
    return f"{tarih} tarihli USD/TRY kuru: ..."

@mcp.resource("kur://gunluk")
def gunluk_kurlar() -> str:
    """Güncel günlük kur listesini bağlam olarak sunar."""
    return "USD: ..., EUR: ..., GBP: ..."

if __name__ == "__main__":
    # Yerel kullanım için stdio, uzak sunucu için streamable-http
    mcp.run()
```

*(Yukarıdaki kod bir şablon/iskelettir: yorum satırlarını gerçek API çağrılarıyla değiştirmen gerekir. Yerelde denemek için `mcp dev server.py` komutunu kullanabilirsin. / This is a template/skeleton — replace the comments with actual API calls, and you can test it locally with `mcp dev server.py`.)*

**3. Test etme**

```bash
# MCP Inspector ile yerel olarak dene
mcp dev server.py
```

**4. Daha fazlası**

- Resmi dokümantasyon ve örnekler: [modelcontextprotocol.io](https://modelcontextprotocol.io)
- Python SDK: [github.com/modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk)

Sunucunu yayımladıktan sonra bu listeye eklemek için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasındaki giriş biçimini takip et.

---

## Katkıda Bulunma / Contributing

Katkılar memnuniyetle karşılanır! Yeni bir MCP sunucusu eklemek, mevcut bir girişi güncellemek veya bir kategoriyi büyütmek için lütfen [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını okuyun.

Temel kurallar:

1. **Ölü bağlantı yok.** Eklediğiniz her URL çalışır durumda olmalı.
2. **Gerçek projeler.** Yalnızca gerçekten var olan, erişilebilir projeleri önerin.
3. **Reklam yok.** Liste tarafsız ve topluluk odaklıdır.
4. **Net etiketleme.** Topluluk (🧪) ve resmi (🏛️) projeleri doğru işaretleyin.

Yeni bir sunucu önermek için [yeni MCP issue şablonunu](.github/ISSUE_TEMPLATE/yeni-mcp.md) kullanabilirsiniz.

---

## Lisans / License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](http://creativecommons.org/publicdomain/zero/1.0/)

Bu eser, [CC0 1.0 Universal](LICENSE) kapsamında kamu malına (public domain) adanmıştır. Dilediğiniz gibi kopyalayın, değiştirin ve dağıtın.

*To the extent possible under law, the contributors have waived all copyright and related rights to this work.*

---

## 🔗 İlgili Projeler / Related Projects

Bu proje, Türkçe yapay zeka ekosistemi için geliştirilen açık kaynak araç koleksiyonunun bir parçasıdır:

- [harika-turkce-yapay-zeka](https://github.com/eruo005-dev/harika-turkce-yapay-zeka) — Türkçe yapay zeka kaynak listesi
- [doviz-mcp](https://github.com/eruo005-dev/doviz-mcp) — TCMB döviz kuru MCP sunucusu
- [turkce-ai-ajan](https://github.com/eruo005-dev/turkce-ai-ajan) — Türkçe-öncelikli yapay zeka ajan çatısı
- [turkce-rag](https://github.com/eruo005-dev/turkce-rag) — Türkçe'ye özel RAG araç seti
- [turkce-prompt-sablonlari](https://github.com/eruo005-dev/turkce-prompt-sablonlari) — Türkçe prompt şablonları kütüphanesi + CLI
- [turkce-yapay-zeka-promptlari](https://github.com/eruo005-dev/turkce-yapay-zeka-promptlari) — Türkçe persona prompt koleksiyonu
- [turkce-claude-skills](https://github.com/eruo005-dev/turkce-claude-skills) — Türkçe Claude Skill koleksiyonu
- [hava-durumu-mcp](https://github.com/eruo005-dev/hava-durumu-mcp) — Türkiye hava durumu MCP sunucusu
