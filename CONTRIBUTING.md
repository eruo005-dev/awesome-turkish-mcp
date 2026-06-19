# Katkı Rehberi / Contributing Guide

`awesome-turkish-mcp` listesine katkıda bulunduğunuz için teşekkürler! Bu liste yalnızca **gerçek, çalışan ve Türkiye'yle ilgili** MCP sunucularını barındırır.

*Thanks for contributing! This list only includes real, working, Turkey-relevant MCP servers.*

---

## Altın Kurallar / Golden Rules

1. **Ölü bağlantı yok / No dead links.** Eklediğiniz her URL gönderim anında çalışıyor olmalıdır. Şüpheniz varsa bağlantı eklemeyin; girişi `(yakında)` olarak işaretleyin.
2. **Gerçek projeler / Real projects only.** Sahte, hayali veya "ileride yapılacak" depoları gerçek bağlantı ile eklemeyin. Yalnızca herkese açık ve erişilebilir projeler kabul edilir.
3. **Türkiye'yle ilgili / Turkey-relevant.** Sunucu, Türkiye'ye özgü bir veri kaynağına (TCMB, BIST, mevzuat, MGM, e-Devlet vb.) ya da Türkçe diline yönelik olmalıdır.
4. **Reklam yok / No ads.** Tanıtım amaçlı, ücretli veya yönlendirme (referral) bağlantıları kabul edilmez.
5. **Doğru kategori ve etiket / Correct category & tags.** Girişi en uygun kategoriye koyun ve lejanttaki işaretleri (🇹🇷 🧪 🏛️ 🔜) doğru kullanın.

---

## Giriş Biçimi / Entry Format

Her giriş, ilgili kategorinin tablosuna tek bir satır olarak eklenir:

```markdown
| **sunucu-adi** 🇹🇷 🧪 | Kısa, tarafsız açıklama (tek cümle). | Python | Topluluk | [owner/repo](https://github.com/owner/repo) |
```

Alanlar:

- **Sunucu / Server:** Depo adı, kalın yazılır. Ardından lejant işaretleri.
- **Açıklama / Description:** En fazla bir-iki cümle, tarafsız. Pazarlama dili kullanmayın.
- **Dil / Language:** Sunucunun ana programlama dili (Python, TypeScript vb.).
- **Tür / Type:** `Topluluk` veya `Resmi`.
- **Bağlantı / Link:** `[owner/repo](url)` biçiminde, çalışan bir URL. Henüz yayımlanmadıysa `*(yakında)*` yazın.

---

## Adımlar / Steps

1. Depoyu fork'layın.
2. Girişinizi doğru kategori tablosuna ekleyin (alfabetik veya mantıklı bir sırada).
3. Tablonun düzgün hizalandığından ve Markdown'ın bozulmadığından emin olun.
4. Bağlantınızı tarayıcıda açıp gerçekten çalıştığını doğrulayın.
5. Bir Pull Request açın. PR açıklamasında neden eklendiğini kısaca belirtin.

Yeni sunucu önerisi için isterseniz önce bir [issue](.github/ISSUE_TEMPLATE/yeni-mcp.md) açabilirsiniz.

---

## İnceleme / Review

Bakımcılar her PR'ı şu açılardan inceler:

- Bağlantı çalışıyor mu?
- Proje gerçekten bir MCP sunucusu mu?
- Türkiye/Türkçe ile ilgisi var mı?
- Kategori ve etiketler doğru mu?
- Açıklama tarafsız mı?

Teşekkürler! / Thank you!
