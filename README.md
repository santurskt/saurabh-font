# सौरभ — Saurabh Font Family (v2.0)

**सौरभ (Saurabh)** नेपाली देवनागरी युनिकोडका लागि तयार पारिएको पारम्परिक **गीता तथा पुस्तक शैलीको ५-तौल (5-Weight) कलात्मक सेरिफ फन्ट परिवार** हो।

**Saurabh** is an open-source, 5-weight classical calligraphic Nepali Devanagari Unicode book-serif typeface family inspired by traditional Nepali literature and Gita book printing — featuring tight cohesive spacing, 32° bamboo *kalam* (reed-pen) stroke contrast, lyrical sweeping vowel arches, automatic pure Nepali forms (`झ`, `५`, `८`, `९`), and full English/Latin support.

![Saurabh 5-Weight Font Family Specimen](docs/specimen-weights.png)

---

## विशेषताहरू / Highlights

- **५ वटा सन्तुलित तौल (5 Weights):** `Light (300)`, `Regular (400)`, `Medium (500)`, `SemiBold (600)`, र `Bold (700)` — एकै परिवारमा किताब, निवेदन, प्रतिवेदन, प्रमाणपत्र र शीर्षक सबैका लागि।
- **स्वचालित शुद्ध नेपाली रूप (Automatic Nepali Defaults):** MS Word, LibreOffice, ब्राउजर, Windows, macOS वा Android मा कुनै अतिरिक्त भाषा (`lang="ne"`) सेटिङ बिना नै शुद्ध नेपाली **`झ`, `५`, `८`, `९`** र सम्पूर्ण संयुक्ताक्षर (`क्ष`, `त्र`, `ज्ञ`, `श्र`, `प्र`, `द्व`, `द्य`, `राष्ट्र`, `काठमाडौँ`) स्वचालित रूपमा शुद्ध देखिन्छन्।
- **कलात्मक कलम-निब डिजाइन:** ३२° बाँसको कलमको स्वाभाविक मोटाइ-पातलोपना, लयात्मक मात्रा चाप (`ि`, `ी`, `े`, `ै`, `ो`, `ौ`), हल्का कलम-फ्लिक खुट्टा र विशेष पूर्णविराम (`।`, `॥`)।
- **टाइट र सन्तुलित डकुमेन्ट स्पेसिङ:** `USE_TYPO_METRICS` सहित कसिलो पुस्तक लाइन-हाइट र पर्याप्त माथिल्लो/तल्लो मार्जिन भएकाले `कीं`, `र्कैं`, `श्रीं`, `ष्ट्र` जस्ता मात्रा कहिल्यै काटिँदैनन्।
- **पूर्ण अङ्ग्रेजी समर्थन (Full English / Latin Support):** सम्पूर्ण `A–Z`, `a–z`, `0–9`, Latin-Extended अक्षर र विरामचिह्न समावेश भएकाले नेपाली र अङ्ग्रेजी मिसाएर लेख्दा फन्ट बदलिरहनु पर्दैन।

![Saurabh Classical Gita and Nepali Document Proof](docs/specimen-document.png)

---

## समावेश फाइलहरू / Family Weights

| Weight | CSS Weight | Desktop (`.ttf`) | Webfont (`.woff2`) | Recommended Use |
| :--- | :---: | :--- | :--- | :--- |
| **Light** | `300` | `fonts/ttf/Saurabh-Light.ttf` | `fonts/webfonts/Saurabh-Light.woff2` | क्याप्सन, कविता, फुटनोट |
| **Regular** | `400` | `fonts/ttf/Saurabh-Regular.ttf` | `fonts/webfonts/Saurabh-Regular.woff2` | मुख्य पाठ, निवेदन, किताब, गीता/शास्त्र |
| **Medium** | `500` | `fonts/ttf/Saurabh-Medium.ttf` | `fonts/webfonts/Saurabh-Medium.woff2` | उपशीर्षक, बुलेट, परिचय अनुच्छेद |
| **SemiBold** | `600` | `fonts/ttf/Saurabh-SemiBold.ttf` | `fonts/webfonts/Saurabh-SemiBold.woff2` | सेक्सन हेडिङ, हाइलाइट |
| **Bold** | `700` | `fonts/ttf/Saurabh-Bold.ttf` | `fonts/webfonts/Saurabh-Bold.woff2` | मुख्य शीर्षक, औपचारिक लेटरहेड, कभर |

---

## डाउनलोड र इन्स्टल / Download & Installation

👉 **[⬇️ Saurabh-Font-v2.0.0.zip (सबै ५ वेट — TTF + WOFF2 + CSS + OFL) डाउनलोड गर्नुहोस्](https://github.com/santurskt/saurabh-font/raw/main/releases/Saurabh-Font-v2.0.0.zip)**  
*(वा माथिको `fonts/ttf/` फोल्डरबाट छुट्टाछुट्टै `.ttf` फाइलहरू डाउनलोड गर्न सक्नुहुन्छ।)*

### Windows
1. ZIP अनजिप गरी `fonts/ttf/` भित्रका सबै ५ वटा `.ttf` फाइल छान्नुहोस्।
2. Right-click → **Install** (वा **Install for all users**) थिच्नुहोस्।
3. MS Word, PowerPoint, Photoshop, LibreOffice मा **Saurabh** नामले तुरुन्तै प्रयोग गर्न सकिन्छ।

### macOS
1. सबै `.ttf` फाइलहरूमा Double-click गर्नुहोस् र **Font Book** मा **Install Font** क्लिक गर्नुहोस्।

### Linux
```bash
mkdir -p ~/.local/share/fonts/saurabh
cp fonts/ttf/*.ttf ~/.local/share/fonts/saurabh/
fc-cache -fv
```

### Website / CSS (`@font-face`)
`fonts/webfonts/saurabh.css` फाइल र `.woff2` फाइलहरू आफ्नो साइटमा राख्नुहोस्:
```html
<link rel="stylesheet" href="./fonts/webfonts/saurabh.css" />
<style>
  body {
    font-family: 'Saurabh', serif;
    font-weight: 400;
    line-height: 1.5;
  }
  h1, h2 {
    font-weight: 700;
  }
</style>
```

---

## सोर्सबाट पुन: निर्माण / Building from Source

```bash
sudo apt-get install python3-fonttools python3-numpy python3-brotli fonts-sil-annapurna
python3 build_saurabh.py
```

---

## लाइसेन्स / License

**Saurabh** is licensed under the **SIL Open Font License, Version 1.1** — see [OFL.txt](OFL.txt) for full terms.
Free for personal, academic, government, commercial publishing, PDF embedding, and web use.

*Portions derived from SIL Open Font License 1.1 outlines: Copyright (c) 2007-2023 SIL International; Copyright 2022 The Noto Project Authors (https://github.com/notofonts/devanagari); Copyright (c) 2014, Eduardo Rodriguez Tunni. Copyright (c) 2000, Modular Infotech, Pune, INDIA. All rights reserved. Copyright (c) 2011 by Brian J. Bonislawsky DBA Astigmatic (AOETI).*
