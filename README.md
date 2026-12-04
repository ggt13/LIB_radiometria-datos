# Datos de *Radiometría para ingeniería* (Vol. 4)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24811390.svg)](https://doi.org/10.5281/zenodo.24811390)

Conjuntos de datos que usa el libro *Radiometría para ingeniería: de la fuente al detector* (M. Strojnik y G. García Torales). Se publican en acceso abierto, con DOI de Zenodo, como dice el prólogo del libro.

## Contenido

| Carpeta | Archivo | Qué contiene | Dónde se usa |
|---|---|---|---|
| `cie/` | `V_lambda_5nm.csv` | V(λ) oficial CIE de 360 a 830 nm en pasos de 5 nm (= ȳ del observador CIE 1931 de 2°); V′(λ) oficial de 380 a 780 nm en pasos de 5 nm | Cap. 3 (fig. 3.3), apéndice A.2 (tabla A.1) |
| `cie/` | `CIE_xyz_1931_2deg.csv` | Archivo oficial de la CIE, sin modificar: funciones de igualación de color CIE 1931, 2°, pasos de 1 nm (CIE 018:2019, Tabla 6; DOI [10.25039/CIE.DS.xvudnb9b](https://doi.org/10.25039/CIE.DS.xvudnb9b); md5 17cca777db64b17170f06f67ce9d3ab7). Se cita a la CIE como fuente | Origen de V(λ) |
| `cie/` | `CIE_sle_scotopic.csv` | Archivo oficial de la CIE, sin modificar: eficiencia luminosa escotópica V′(λ), 380–780 nm, pasos de 1 nm (CIE 018:2019, Tabla 2; md5 3e45714a429d02e5d1f2a752226d7698) | Origen de V′(λ) |
| `cie/` | `V_lambda_10nm.csv` | Versión anterior en pasos de 10 nm (380–780 nm), conservada por compatibilidad | — |
| `sinteticos/P01_sol_estenopo/` | `imagen_sintetica_p1mm.csv` | Imagen sintética del Sol tras un estenopo de 1 mm (matriz 628 × 628, píxel de 0.05 mm) | Práctica 1 (cap. 2) |
| `sinteticos/P02_coseno/` | `respuesta_angular_sintetica.csv` | Respuesta angular de un detector con ventana de vidrio, con error de cero de 1° y ruido | Práctica 2 (cap. 3) |
| `sinteticos/P03_disco/` | `irradiancia_eje_sintetica.csv` | Señal en el eje de un disco lambertiano, de 10 a 500 mm | Práctica 3 (cap. 4) |
| `ejemplos/` | `cap04_*.csv` | Tablas que respaldan ejemplos y tablas del cap. 4 | Cap. 4 |
| `medidos/` | (vacía) | Datos de referencia medidos por los autores | Prácticas 1–12 |
| `generadores/` | `generar_datos.py` | Programa que produce todos los archivos anteriores con semillas fijas | — |

## Formato

- Archivos CSV en UTF-8, separados por comas y con punto decimal.
- Las líneas que empiezan con `#` documentan el modelo, los parámetros, la semilla, las unidades de cada columna y la fecha. Se leen con cualquier programa:
  - Octave/MATLAB: `readmatrix('archivo.csv','CommentStyle','#')` o `dlmread` saltando las líneas de comentario.
  - Hoja de cálculo: importar ignorando las líneas con `#`.
  - LabVIEW: *Read Delimited Spreadsheet* después de quitar el encabezado.
- Cada columna lleva su incertidumbre estándar (`u_…`) cuando aplica.
- Los datos medidos usarán el formato común de la serie: `t_s, magnitud, valor, unidad, u`.

## Datos sintéticos y datos medidos

Cada práctica del libro se valida primero con datos sintéticos de parámetros conocidos. Así se comprueba que el procesamiento recupera esos parámetros sin sesgo antes de aplicarlo a una medición. Los archivos de `sinteticos/` son la versión de referencia: todos los lectores trabajan con los mismos números, y los resultados esperados vienen en el encabezado de cada archivo. Los scripts de las prácticas que acompañan al libro (MATLAB/Octave) generan datos estadísticamente equivalentes con otras semillas.

La carpeta `medidos/` recibirá los datos de referencia que midan los autores con el radiómetro del libro, con fecha, condiciones e incertidumbre.

## Reproducibilidad

```
cd generadores
python3 generar_datos.py
```

Requiere Python 3 con numpy y scipy. El resultado es idéntico en cualquier máquina porque las semillas son fijas.

## Licencia y cita

- Datos: Creative Commons Atribución 4.0 Internacional (CC BY 4.0), archivo `LICENSE`.
- Programas (`generadores/`): licencia MIT, archivo `generadores/LICENSE`.
- La tabla CIE se reproduce con fines académicos; en la edición se citará la norma correspondiente.
- Cita: ver `CITATION.cff`. DOI de todas las versiones: [10.5281/zenodo.24811390](https://doi.org/10.5281/zenodo.24811390).
