<a id="readme-top"></a>

[![Release][release-shield]][release-url]
[![Platform][platform-shield]][release-url]
[![MIT License][license-shield]][license-url]

<br />
<div align="center">
  <a href="https://github.com/krsticlazar/KrleMD">
    <img src="assets/icon.png" alt="KrleMD logo" width="120" height="120">
  </a>

<h3 align="center">KrleMD</h3>

  <p align="center">
    Convert documents to Markdown on Windows. One portable exe, nothing to install.
    <br />
    <br />
    <a href="https://github.com/krsticlazar/KrleMD/releases/latest"><strong>Download KrleMD.exe »</strong></a>
    <br />
    <br />
    <a href="https://github.com/krsticlazar/KrleMD/issues/new?labels=bug">Report Bug</a>
    &middot;
    <a href="https://github.com/krsticlazar/KrleMD/issues/new?labels=enhancement">Request Feature</a>
  </p>
</div>



<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#system-requirements">System Requirements</a></li>
        <li><a href="#download">Download</a></li>
        <li><a href="#run-from-source">Run From Source</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#supported-formats">Supported Formats</a></li>
    <li><a href="#troubleshooting">Troubleshooting</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>



## About The Project

<img src="assets/screenshot.png" alt="KrleMD screenshot" width="560">

KrleMD turns PDF, Word, PowerPoint, Excel, HTML, CSV, EPUB and other files into clean Markdown. Pick a file, click **Convert to Markdown**, and the `.md` file is saved next to the original.

* Drag and drop, or pick a file with **Browse**
* Saves next to the input file, or in a folder you choose
* Asks before replacing an existing `.md` file
* Light and dark mode, dark by default
* Works fully offline: files never leave your computer

<p align="right">(<a href="#readme-top">back to top</a>)</p>



### Built With

* [![Python][python-shield]][python-url]
* [![CustomTkinter][ctk-shield]][ctk-url]
* [![MarkItDown][markitdown-shield]][markitdown-url]
* [![PyInstaller][pyinstaller-shield]][pyinstaller-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>



## Getting Started

### System Requirements

| | |
|---|---|
| **Operating system** | Windows 10 or Windows 11, 64-bit (x64) |
| **Not supported** | Windows 7 / 8.1, 32-bit Windows, macOS, Linux |
| **Disk space** | about 35 MB for the exe, plus about 60 MB in the temp folder while it runs |
| **Memory** | about 70 MB of RAM |
| **Admin rights** | not needed |
| **Internet** | not needed |
| **Other software** | none: Python and all libraries are packed inside the exe |

Good to know:

* **First launch warning:** the exe is not code-signed, so Windows SmartScreen may show "Windows protected your PC". Click **More info**, then **Run anyway**.
* **Start-up time:** the app unpacks itself every time it starts, so the window takes a few seconds to appear.
* **Antivirus:** some antivirus programs are suspicious of self-unpacking exe files. If yours blocks KrleMD, allow it or run from source.

### Download

1. Download `KrleMD.exe` from the [latest release](https://github.com/krsticlazar/KrleMD/releases/latest).
2. Double-click it. There is no installer; you can keep the exe anywhere, such as on a USB stick.

### Run From Source

Requires Python 3.10 or newer and Git.

1. Clone the repo
   ```bat
   git clone https://github.com/krsticlazar/KrleMD.git
   cd KrleMD
   ```
2. Clone and install MarkItDown into the `markitdown` folder
   ```bat
   git clone https://github.com/microsoft/markitdown.git
   pip install -e "markitdown/packages/markitdown[pdf,docx,pptx]"
   ```
3. Install the app dependencies
   ```bat
   pip install -r requirements.txt tkinterdnd2
   ```
4. Start the app
   ```bat
   python -m app.main
   ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>



## Usage

1. Start `KrleMD.exe`, or run `python -m app.main` from source.
2. Drag a file into the drop area, or click **Browse**.
3. Leave the output folder as **Same as input folder**, or choose another folder with **Browse**.
4. Click **Convert to Markdown**.
5. Click **Open** to show the new `.md` file in Explorer.

The output file keeps the input name with a `.md` extension: `report.pdf` becomes `report.md`. If that file already exists, KrleMD asks before replacing it.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



## Supported Formats

```text
.pdf .docx .pptx .xlsx .xls .html .htm .csv .json .xml .zip .epub
```

Images are not supported: extracting text from them needs OCR, which KrleMD does not include. Scanned PDFs without a text layer give no text for the same reason.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



## Troubleshooting

**"No text could be extracted from this file."**
The file has no readable text, for example a scanned PDF or an empty sheet.

**"MarkItDown is missing" (from source only)**
Repeat step 2 of [Run From Source](#run-from-source).

**Drag and drop does nothing**
Run KrleMD as a normal user. Windows blocks dragging files from Explorer into a program that runs as administrator. From source, also check that `tkinterdnd2` is installed.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



## License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for more information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



## Contact

Lazar Krstic (Krle) - [@krsticlazar](https://github.com/krsticlazar)

Project Link: [https://github.com/krsticlazar/KrleMD](https://github.com/krsticlazar/KrleMD)

<p align="right">(<a href="#readme-top">back to top</a>)</p>



## Acknowledgments

* [Microsoft MarkItDown](https://github.com/microsoft/markitdown), the conversion engine
* [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter), the modern Tkinter widgets
* [tkinterdnd2](https://github.com/Eliav2/tkinterdnd2), drag and drop
* [Best-README-Template](https://github.com/othneildrew/Best-README-Template)

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- MARKDOWN LINKS & IMAGES -->
[release-shield]: https://img.shields.io/github/v/release/krsticlazar/KrleMD?style=for-the-badge
[release-url]: https://github.com/krsticlazar/KrleMD/releases/latest
[platform-shield]: https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white
[license-shield]: https://img.shields.io/github/license/krsticlazar/KrleMD?style=for-the-badge
[license-url]: https://github.com/krsticlazar/KrleMD/blob/main/LICENSE
[python-shield]: https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white
[python-url]: https://www.python.org/
[ctk-shield]: https://img.shields.io/badge/CustomTkinter-1F6AA5?style=for-the-badge
[ctk-url]: https://github.com/TomSchimansky/CustomTkinter
[markitdown-shield]: https://img.shields.io/badge/MarkItDown-5E5E5E?style=for-the-badge&logo=microsoft&logoColor=white
[markitdown-url]: https://github.com/microsoft/markitdown
[pyinstaller-shield]: https://img.shields.io/badge/PyInstaller-2B5B84?style=for-the-badge
[pyinstaller-url]: https://pyinstaller.org/
