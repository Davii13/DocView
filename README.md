# 📄 DocView: Premium Document Viewer

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![UI](https://img.shields.io/badge/UI-ttkbootstrap-orange.svg)](https://ttkbootstrap.readthedocs.io/)

O **DocView** é um visualizador de documentos moderno e elegante, projetado para oferecer uma experiência de leitura superior. Com foco na simplicidade e eficiência, ele transforma seu fluxo de trabalho de visualização de arquivos em algo prazeroso e produtivo.

## ✨ Destaques & Funcionalidades

### 📖 Modo Kindle (Leitura Imersiva)
*   **Interface Distraction-Free**: Oculta elementos da interface para foco total no conteúdo.
*   **Temas Personalizados**: Escolha entre **Sépia**, **Dark** e **Paper** para reduzir a fadiga ocular.
*   **Navegação Fluida**: Controle total via teclado (setas, Page Up/Down) e cliques rápidos.
*   **Renderização de Alta Fidelidade**: PDFs nítidos com suporte a zoom dinâmico e cache inteligente.

### 📂 Gerenciamento Inteligente
*   **Seleção Flexível**: Escolha arquivos individuais ou pastas inteiras instantaneamente.
*   **Categorização Automática**: Seus arquivos são organizados por tipo (PDF, Word, Imagens, Excel, etc.) automaticamente.
*   **Busca Rápida**: Encontre qualquer documento na sua lista em segundos.

### 🚀 Performance Sênior
*   **Cache de Documentos**: Troca de páginas instantânea sem recarregamento constante do disco.
*   **Baixo Consumo de Memória**: Gerenciamento eficiente de recursos, mesmo com arquivos grandes.

---

## 🛠️ Tecnologias Utilizadas

*   **Linguagem**: Python 3.x
*   **Interface Gráfica**: `ttkbootstrap` (Modern Tkinter)
*   **Processamento de PDF**: `PyMuPDF` (Fitz) - O motor mais rápido do mercado.
*   **Processamento de Imagens**: `Pillow`
*   **Documentos Office**: `python-docx`, `pandas`, `openpyxl`

---

## 📥 Instalação

1.  **Clone o repositório**:
    ```bash
    git clone https://github.com/Davii13/DocView.git
    cd DocView
    ```

2.  **Instale as dependências**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Execute a aplicação**:
    ```bash
    python app.py
    ```

---

## 🎹 Atalhos de Teclado (Modo Leitura)

| Tecla | Ação |
| :--- | :--- |
| `→` / `Page Down` | Próxima Página |
| `←` / `Page Up` | Página Anterior |
| `Ctrl` + `+` | Aumentar Zoom |
| `Ctrl` + `-` | Diminuir Zoom |
| `Ctrl` + `0` | Resetar Zoom |

---

## 📐 Arquitetura

O projeto segue princípios de **Clean Architecture** e **Modularidade**:

*   `core/`: Configurações globais e logs.
*   `models/`: Entidades de dados (FileItem).
*   `services/`: Lógica de negócio (Scanner, Preview Manager).
*   `ui/`: Componentes visuais e janelas principais.
*   `utils/`: Funções utilitárias auxiliares.

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---
<p align="center">
  Desenvolvido com ❤️ por Davii13
</p>
