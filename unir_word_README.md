<div align="center">

# 📄 UnirWord

**Une todos los archivos .docx de una carpeta en un solo documento Word.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)]()
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()
[![Gratis](https://img.shields.io/badge/precio-gratis-green.svg)]()

[🌐 Web](https://lhamat123.github.io/unirword) · [⬇ Descargar](https://github.com/lhamat123/unirword/releases) · [📋 Ver código](#código)

</div>

---

> 🌍 **Idioma / Language / Langue / Deutsch / Português:**
> [Español](#español) · [English](#english) · [Français](#français) · [Deutsch](#deutsch) · [Português](#português)

---

## Español

### ¿Qué hace?

UnirWord es un script Python de línea de comandos que:

1. **Busca** todos los archivos `.docx` en una carpeta (y opcionalmente sus subcarpetas).
2. Los **ordena** en orden natural (cap2.docx antes que cap10.docx).
3. Los **combina** en un único archivo `.docx`, separados por saltos de página.
4. **Reporta** cualquier archivo que no pudo abrirse y continúa con los demás.

### Requisitos

- Python 3.8 o superior
- Librerías: `python-docx` y `docxcompose`

```bash
pip install python-docx docxcompose
```

### Uso rápido

```bash
# Básico — genera documento_unido.docx dentro de la carpeta
python unir_word.py C:\tmp\word

# Nombre de salida personalizado
python unir_word.py C:\tmp\word -o C:\tmp\resultado.docx

# Incluir subcarpetas
python unir_word.py C:\tmp\word -r

# Sin salto de página entre documentos
python unir_word.py C:\tmp\word --sin-salto-pagina

# Windows: doble clic en unir_docx.bat
```

### Argumentos

| Argumento | Descripción |
|---|---|
| `carpeta` | Ruta de la carpeta con los archivos .docx (obligatorio) |
| `-o / --salida` | Archivo de salida. Por defecto: `documento_unido.docx` dentro de la carpeta |
| `-r / --recursivo` | Busca también en todas las subcarpetas |
| `--sin-salto-pagina` | No inserta salto de página entre documentos |

---

## English

### What does it do?

UnirWord is a Python command-line script that:

1. **Finds** all `.docx` files in a folder (and optionally its subfolders).
2. **Sorts** them in natural order (cap2.docx before cap10.docx).
3. **Merges** them into a single `.docx` file, separated by page breaks.
4. **Reports** any file that could not be opened and continues with the rest.

### Requirements

- Python 3.8 or higher
- Libraries: `python-docx` and `docxcompose`

```bash
pip install python-docx docxcompose
```

### Quick usage

```bash
# Basic — generates documento_unido.docx inside the folder
python unir_word.py C:\tmp\word

# Custom output name
python unir_word.py C:\tmp\word -o C:\tmp\result.docx

# Include subfolders
python unir_word.py C:\tmp\word -r

# No page break between documents
python unir_word.py C:\tmp\word --sin-salto-pagina

# Windows: double-click unir_docx.bat
```

### Arguments

| Argument | Description |
|---|---|
| `carpeta` | Path to the folder containing .docx files (required) |
| `-o / --salida` | Output file. Default: `documento_unido.docx` inside the folder |
| `-r / --recursivo` | Also search in all subfolders |
| `--sin-salto-pagina` | Do not insert page break between documents |

---

## Français

### Qu'est-ce que ça fait ?

UnirWord est un script Python en ligne de commande qui :

1. **Trouve** tous les fichiers `.docx` dans un dossier (et optionnellement ses sous-dossiers).
2. Les **trie** dans l'ordre naturel (cap2.docx avant cap10.docx).
3. Les **fusionne** dans un seul fichier `.docx`, séparés par des sauts de page.
4. **Signale** tout fichier qui n'a pas pu être ouvert et continue avec les autres.

### Prérequis

- Python 3.8 ou supérieur
- Bibliothèques : `python-docx` et `docxcompose`

```bash
pip install python-docx docxcompose
```

### Utilisation rapide

```bash
# De base — génère documento_unido.docx dans le dossier
python unir_word.py C:\tmp\word

# Nom de sortie personnalisé
python unir_word.py C:\tmp\word -o C:\tmp\resultat.docx

# Inclure les sous-dossiers
python unir_word.py C:\tmp\word -r

# Sans saut de page entre les documents
python unir_word.py C:\tmp\word --sin-salto-pagina
```

### Arguments

| Argument | Description |
|---|---|
| `carpeta` | Chemin du dossier contenant les fichiers .docx (obligatoire) |
| `-o / --salida` | Fichier de sortie. Par défaut : `documento_unido.docx` |
| `-r / --recursivo` | Recherche aussi dans les sous-dossiers |
| `--sin-salto-pagina` | Ne pas insérer de saut de page entre les documents |

---

## Deutsch

### Was macht es?

UnirWord ist ein Python-Kommandozeilenskript, das:

1. Alle `.docx`-Dateien in einem Ordner **sucht** (und optional in Unterordnern).
2. Sie in **natürlicher Reihenfolge sortiert** (cap2.docx vor cap10.docx).
3. Sie in einer einzigen `.docx`-Datei **zusammenführt**, getrennt durch Seitenumbrüche.
4. Jede Datei, die nicht geöffnet werden konnte, **meldet** und mit den übrigen fortsetzt.

### Voraussetzungen

- Python 3.8 oder höher
- Bibliotheken: `python-docx` und `docxcompose`

```bash
pip install python-docx docxcompose
```

### Schnellstart

```bash
# Grundlegend — erzeugt documento_unido.docx im Ordner
python unir_word.py C:\tmp\word

# Benutzerdefinierter Ausgabename
python unir_word.py C:\tmp\word -o C:\tmp\ergebnis.docx

# Unterordner einbeziehen
python unir_word.py C:\tmp\word -r
```

### Argumente

| Argument | Beschreibung |
|---|---|
| `carpeta` | Pfad zum Ordner mit den .docx-Dateien (erforderlich) |
| `-o / --salida` | Ausgabedatei. Standard: `documento_unido.docx` |
| `-r / --recursivo` | Auch in allen Unterordnern suchen |
| `--sin-salto-pagina` | Keinen Seitenumbruch zwischen Dokumenten einfügen |

---

## Português

### O que faz?

UnirWord é um script Python de linha de comando que:

1. **Encontra** todos os arquivos `.docx` numa pasta (e opcionalmente suas subpastas).
2. Os **ordena** em ordem natural (cap2.docx antes de cap10.docx).
3. Os **combina** num único arquivo `.docx`, separados por quebras de página.
4. **Reporta** qualquer arquivo que não pôde ser aberto e continua com os demais.

### Requisitos

- Python 3.8 ou superior
- Bibliotecas: `python-docx` e `docxcompose`

```bash
pip install python-docx docxcompose
```

### Uso rápido

```bash
# Básico — gera documento_unido.docx dentro da pasta
python unir_word.py C:\tmp\word

# Nome de saída personalizado
python unir_word.py C:\tmp\word -o C:\tmp\resultado.docx

# Incluir subpastas
python unir_word.py C:\tmp\word -r

# Sem quebra de página entre documentos
python unir_word.py C:\tmp\word --sin-salto-pagina
```

### Argumentos

| Argumento | Descrição |
|---|---|
| `carpeta` | Caminho da pasta com os arquivos .docx (obrigatório) |
| `-o / --salida` | Arquivo de saída. Padrão: `documento_unido.docx` |
| `-r / --recursivo` | Busca também em todas as subpastas |
| `--sin-salto-pagina` | Não insere quebra de página entre documentos |

---

## Archivos del repositorio

| Archivo | Descripción |
|---|---|
| [`unir_word.py`](unir_word.py) | Script principal Python |
| [`unir_docx.bat`](unir_docx.bat) | Lanzador Windows (doble clic) |
| [`index.html`](index.html) | Web de presentación (GitHub Pages) |
| [`README.md`](README.md) | Este archivo (5 idiomas) |

---

## Mejoras futuras

- [ ] Interfaz gráfica (GUI) con selección de carpeta visual.
- [ ] Soporte para `.doc` (formato antiguo) vía conversión previa.
- [ ] Opción para ordenar por fecha de modificación en lugar de nombre.
- [ ] Versión empaquetada como `.exe` para Windows (sin necesitar Python).
- [ ] Entrada en `ads-stock` para aparecer en los banners de otros proyectos.

---

## Licencia

MIT © [lhamat123](https://github.com/lhamat123)

---

<div align="center">
Hecho con ❤️ · <a href="https://github.com/lhamat123/unirword">github.com/lhamat123/unirword</a>
</div>
