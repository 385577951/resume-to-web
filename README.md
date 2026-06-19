# Doc2Web 📄 $\rightarrow$ 🌐

Doc2Web is an intelligent pipeline that transforms unstructured documents (PDF, Word, etc.) into structured, interactive, and downloadable single-page websites using Large Language Models (LLMs).

Doc2Web 是一个智能流水线，利用大语言模型 (LLM) 将非结构化文档（PDF, Word 等）转换为结构化、可交互且可下载的单页网页。

---

## 🚀 Features | 核心特性

- **Automated Structuring**: Decomposes complex documents into a standardized JSON schema based on a predefined UI specification.
  **自动化结构化**：基于预定义的 UI 规范，将复杂文档拆解为标准化的 JSON 结构。
- **Component-Based Rendering**: Maps structured data to a professional component library for consistent and high-quality visual output.
  **组件化渲染**：将结构化数据映射至专业组件库，确保输出的一致性与高质量视觉效果。
- **Single-File Delivery**: Exports result as a self-contained HTML file using Tailwind CSS and Alpine.js for full interactivity without external dependencies.
  **单文件交付**：将结果导出为单个独立 HTML 文件，集成 Tailwind CSS 和 Alpine.js，在无外部依赖的情况下保持完整交互性。
- **Model Agnostic**: Pluggable adapter supporting multiple LLM providers (DeepSeek, GPT, Claude).
  **模型无关性**：采用可插拔适配器，支持多种 LLM 供应商 (DeepSeek, GPT, Claude)。

---

## 🛠 Tech Stack | 技术栈

### Backend
- **API Framework**: FastAPI (Python)
- **Data Processing**: PyMuPDF, python-docx
- **Export Engine**: Jinja2 + Tailwind CSS CDN
- **LLM Integration**: OpenAI-compatible API structure

### Frontend
- **Interface**: React + Vite
- **Styling**: Tailwind CSS
- **Client Runtime**: Alpine.js (for exported HTML)

---

## 📐 Architecture | 系统架构

The system follows a linear transformation pipeline:

1. **Extraction**: `Document` $\rightarrow$ `Normalized Text`
2. **Structuring**: `Normalized Text` $\rightarrow$ `UI Schema JSON` (via LLM)
3. **Visualization**: `UI Schema JSON` $\rightarrow$ `Interactive Preview`
4. **Bundling**: `UI Schema JSON` $\rightarrow$ `Standalone HTML`

---

## 📂 Project Structure | 项目结构

```text
doc2web/
├── backend/                # Core processing engine (FastAPI)
│   ├── app/
│   │   ├── api/            # API Endpoints
│   │   ├── core/           # LLM Adapters & Text Parsers
│   │   ├── models/         # Pydantic Data Models
│   │   └── services/       # HTML Export logic
│   └── requirements.txt    # Python dependencies
├── frontend/               # Management interface (React)
│   ├── src/
│   │   ├── components/     # UI components
│   │   └── registry/       # Mapping logic
│   └── package.json        # Node dependencies
├── templates/              # HTML fragments for the export engine
├── docs/                   # Technical specifications
│   └── ui_specification.md # UI Component definitions
└── LICENSE                 # MIT License
```

---

## 🏁 Getting Started | 快速开始

### Backend Setup
1. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. Configure environment variables:
   Create a `.env` file in the `backend` directory and add your `LLM_API_KEY`.
3. Run the server:
   ```bash
   python app/main.py
   ```

### Frontend Setup
1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```
2. Start development server:
   ```bash
   npm run dev
   ```

---

## 📝 License
This project is licensed under the MIT License.
