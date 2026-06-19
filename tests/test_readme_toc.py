"""README içindekiler (Table of Contents) bağlantılarının doğruluğunu test eder.

Bu test, README.md içindeki TOC bağlantılarının GitHub'ın başlıklardan ürettiği
gerçek anchor (çapa) değerleriyle eşleştiğini doğrular. GitHub, başlık metnini
``github-slugger`` algoritmasıyla anchor'a çevirir:

  1. Küçük harfe çevir.
  2. Harf / rakam / birleşik işaret / boşluk / tire dışındaki karakterleri sil.
  3. Boşlukları tire ile değiştir.
  4. Tekrar eden tireleri BİRLEŞTİRMEZ.

Önemli: ``Finans & Ekonomi`` gibi başlıklarda ``&`` silinir ama onu çevreleyen
iki boşluk korunur ve her biri bir tireye dönüşür; sonuç ``finans--ekonomi``
(çift tire) olur. ``/`` için de aynı kural geçerlidir.

This test guards against broken in-page TOC anchors on GitHub.
"""

import re
import unicodedata
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"


def _js_lower(text: str) -> str:
    """JS String.toLowerCase davranışını ilgili karakterler için taklit eder."""
    out = []
    for ch in text:
        # Türkçe noktalı büyük İ -> 'i' + birleşik nokta (JS davranışı)
        if ch == "İ":  # İ
            out.append("i̇")
        else:
            out.append(ch.lower())
    return "".join(out)


def _slug(text: str) -> str:
    """github-slugger ile aynı anchor değerini üretir."""
    text = _js_lower(text.strip())
    kept = []
    for ch in text:
        if ch in (" ", "-"):
            kept.append(ch)
            continue
        # Harf (L*), rakam (N*) ve birleşik işaretler (M*) korunur.
        if unicodedata.category(ch)[0] in ("L", "N", "M"):
            kept.append(ch)
    return "".join(kept).replace(" ", "-")


def _read_readme() -> str:
    return README.read_text(encoding="utf-8")


def _heading_anchors(text: str):
    """Tüm ## başlıkları için GitHub'ın üreteceği anchor kümesini döndürür."""
    counts = {}
    anchors = set()
    for heading in re.findall(r"^##\s+(.+)$", text, re.MULTILINE):
        base = _slug(heading)
        n = counts.get(base, 0)
        anchor = base if n == 0 else f"{base}-{n}"
        counts[base] = n + 1
        anchors.add(anchor)
    return anchors


def _toc_internal_links(text: str):
    """README'deki sayfa içi (#...) bağlantıları döndürür."""
    return re.findall(r"\]\(#([^)]+)\)", text)


def test_all_toc_links_resolve_to_a_heading():
    """Her TOC bağlantısı gerçek bir başlık anchor'ına işaret etmeli."""
    text = _read_readme()
    anchors = _heading_anchors(text)
    links = _toc_internal_links(text)

    assert links, "README'de hiç sayfa içi bağlantı bulunamadı"

    broken = [link for link in links if link not in anchors]
    assert not broken, (
        "Kırık TOC anchor(lar) bulundu; bunlar hiçbir başlıkla eşleşmiyor: "
        f"{broken}. Mevcut başlık anchor'ları: {sorted(anchors)}"
    )


def _coming_soon_rows(text: str):
    """`yakında` (coming soon) durumundaki tablo satırlarını döndürür.

    Her satır için (isim hücresi, satırın tamamı) ikilisi döner. Yalnızca
    proje tablosu satırları (``| **isim** ... |``) dikkate alınır; başlık ve
    ayraç satırları atlanır.
    """
    rows = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        name_cell = cells[0]
        # Yalnızca kalın yazılmış proje adı içeren veri satırları.
        if not name_cell.startswith("**"):
            continue
        if "yakında" in line.lower():
            rows.append((name_cell, line))
    return rows


def test_coming_soon_entries_have_clock_emoji():
    """`yakında` olarak işaretli her giriş 🔜 emojisini taşımalı."""
    text = _read_readme()
    rows = _coming_soon_rows(text)

    assert rows, "README'de 'yakında' işaretli hiç giriş bulunamadı"

    missing = [name for name, line in rows if "🔜" not in line]
    assert not missing, (
        "'yakında' işaretli ama 🔜 emojisi eksik giriş(ler): "
        f"{missing}. Lejanta göre yakında gelecek projeler 🔜 taşımalıdır."
    )


def test_ampersand_and_slash_headings_use_double_dash():
    """`&` ve `/` içeren başlıklar GitHub'da çift tireli anchor üretir."""
    cases = {
        "Lejant / Legend": "lejant--legend",
        "Finans & Ekonomi": "finans--ekonomi",
        "Hukuk & Mevzuat": "hukuk--mevzuat",
        "Devlet & Kamu": "devlet--kamu",
        "Haber & Medya": "haber--medya",
        "Katkıda Bulunma / Contributing": "katkıda-bulunma--contributing",
        "Lisans / License": "lisans--license",
    }
    for heading, expected in cases.items():
        assert _slug(heading) == expected, (
            f"{heading!r} icin beklenen anchor {expected!r}, "
            f"uretilen {_slug(heading)!r}"
        )
