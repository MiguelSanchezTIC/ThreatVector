# Laboratóriu offline analiza telemetria

[Índise](README.md) · [Kotuk](12-incident-response.md) · [Oin](14-templates.md)

[English](../en/13-offline-lab.md) · [Deutsch](../de/13-offline-lab.md) · [Tetun](../tet/13-offline-lab.md)

Ezersísiu ida-ne’e **la kria tráfiku rede**. Analiza série sintétika iha [examples/telemetry.csv](../../examples/telemetry.csv). Ezemplu reprezenta servisu fiktísiu ho ligasaun 1 Gbit/s. Valor inventadu, la’ós asinatura atake ka dadus medisaun reál.

## Ezekuta
Iha diretóriu prinsipál repositóriu, ho Python 3.10 ka foun liu:

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
```

Ferramenta valida timestamp, unidade, valor la negativu no limite persentajen. Kalkula utilizasaun ligasaun no marka sintoma independente. Klasifikasaun presaun rede ka aplikasaun la prova atake.

## Investiga
1. Kompara liña inisiál ho baseline: sinal saida mak muda uluk?
2. Buka intervalu throughput besik kapasidade ho perda aumenta. Tanbasá firewall host tarde ona?
3. Buka presaun aplikasaun ho ligasaun relativamente normál. Métrika orijen saida mak presiza?
4. Identifika rekuperasaun. Evidénsia saida mak presiza antes taka insidente?

## Interpretasaun esperada
Série fiktísia inklui normal, presaun rede, presaun aplikasaun no rekuperasaun. Sintoma hanesan bele akontese durante eventu lejítimu ka falla. Uza ferramenta ba triagem umana, la halo blokeiu automátiku. Troka limiar ezemplu ho valor autorizadu lokal antes uza telemetria reál; hasai dadus pesoál antes fahe.

---

[Índise](README.md) · [Kotuk](12-incident-response.md) · [Oin](14-templates.md)
