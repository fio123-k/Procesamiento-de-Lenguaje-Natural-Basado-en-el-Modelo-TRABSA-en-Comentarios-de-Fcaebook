#!/bin/sh
set -eu
sha256sum -c evidencias/B3_hashes_crudos.txt
python -I evidencias/B5_preparar_analizar.py
python -I evidencias/B4_extraer_colab.py
python -I evidencias/B6_generar_figuras.py
python -I manifest.py evidencias
sha256sum -c MANIFEST.sha256
