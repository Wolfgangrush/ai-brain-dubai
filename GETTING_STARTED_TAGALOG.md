# PAGSISIMULA — AI Brain · Dubai-DIFC · v0.1

```
🙏 Mabuhay, abogado — magsisimula ang iyong AI Brain dito.
```

## Ano ito?

Isang libre, local-first na practice OS para sa mga solo advocate sa Dubai. Ini-index nito nang lokal sa iyong computer ang iyong mga case file, research notes, at client communications. Kapag gumamit ka ng cloud AI model (tulad ng Claude o Gemini), ang mga dokumento at totoong pangalan/numero ay ipinapadala sa model — alisin o i-mask ang mga client identifier bago mag-load ng dokumento kung kinakailangan ng kumpidensyalidad (maaaring gamitin nang mano-mano ang `pseudonymisation-gateway` bilang opsyonal na hakbang).

**Isang Lungsod, Dalawang Sistema** — ang natatanging legal na tanawin ng Dubai: DIFC offshore (common-law · English) + Mainland (civil-law · Arabic) — sa isang tool.

## Instalasyon

```bash
cd ~/ai-law-firm-dubai-difc
pip install -e .
```

## Mabilis na Pagsisimula

```bash
aibrain-dubai init ~/matters --system both
aibrain-dubai mine ~/matters
aibrain-dubai search "iyong paghahanap"
```

## Mga Suportadong Hukuman (7 hukuman)

**DIFC Courts:** CFI · CA · SCT
**Mainland Courts:** Dubai CFI · CA · Cassation · RDC (Rental Disputes Center)

## Pagsunod (Compliance)

Ang compliance_agent ay nagbabala: goAML (anti-money laundering) · DPL (data protection) · CLPD (lisensya) · mga paghihigpit sa publisidad.

## Lisensya

MIT. Itinayo sa MemPalace. Inilathala ni wolfgang_rush.

---

*Ang gabay na ito ay ginawa sa tulong ng AI. Ang Tagalog ay para sa Filipino legal-support workforce sa Dubai.*
