from jinja2 import Template

class HTMLExporter:
    BASE_TEMPLATE = """
    <!DOCTYPE html>
    <html lang="en" class="scroll-smooth">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{{ page_config.title }}</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap" rel="stylesheet">
        <style>
            body { font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
            .apple-gradient {
                background: linear-gradient(180deg, #ffffff 0%, #f5f5f7 100%);
            }
            .glass {
                background: rgba(255, 255, 255, 0.7);
                backdrop-filter: blur(20px);
                -webkit-backdrop-filter: blur(20px);
            }
            .text-gradient {
                background: linear-gradient(to right, #000 20%, #666 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            .reveal { opacity: 0; transform: translateY(30px); transition: all 0.8s cubic-bezier(0.2, 0.8, 0.2, 1); }
            .reveal.active { opacity: 1; transform: translateY(0); }
        </style>
        <script>
            document.addEventListener('alpine:init', () => {
                window.addEventListener('scroll', () => {
                    document.querySelectorAll('.reveal').forEach(el => {
                        if (el.getBoundingClientRect().top < window.innerHeight * 0.8) {
                            el.classList.add('active');
                        }
                    });
                });
                // Trigger once on load
                window.dispatchEvent(new Event('scroll'));
            });
        </script>
    </head>
    <body class="bg-white text-slate-900 antialiased">
        {% for section in sections %}
            {{ render_component(section) }}
        {% endfor %}
    </body>
    </html>
    """

    COMPONENTS = {
        "hero_section": """
        <section class="relative h-screen flex items-center justify-center overflow-hidden bg-white px-6">
            <div class="max-w-5xl mx-auto text-center z-10 reveal">
                <h1 class="text-6xl md:text-8xl font-extrabold tracking-tight text-gradient mb-8 leading-tight">
                    {{ props.title }}
                </h1>
                <p class="text-xl md:text-2xl text-slate-500 max-w-3xl mx-auto mb-12 leading-relaxed font-light">
                    {{ props.subtitle }}
                </p>
                <div class="flex justify-center gap-4">
                    <a href="{{ props.cta_link }}" class="bg-black text-white px-8 py-4 rounded-full font-semibold hover:bg-slate-800 transition-all duration-300 transform hover:scale-105">
                        {{ props.cta_text }}
                    </a>
                </div>
            </div>
            <div class="absolute top-0 left-0 w-full h-full opacity-30 pointer-events-none">
                <div class="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] rounded-full bg-blue-100 blur-[120px]"></div>
                <div class="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] rounded-full bg-purple-100 blur-[120px]"></div>
            </div>
        </section>
        """,
        "feature_grid": """
        <section class="py-32 px-6 bg-[#f5f5f7]">
            <div class="max-w-6xl mx-auto">
                <div class="text-center mb-20 reveal">
                    <h2 class="text-4xl md:text-5xl font-bold tracking-tight mb-4">{{ props.title }}</h2>
                    <p class="text-xl text-slate-500 font-light">{{ props.subtitle or '' }}</p>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                    {% for item in props['items'] %}
                    <div class="p-10 bg-white rounded-[32px] shadow-sm border border-slate-100 hover:shadow-xl transition-all duration-500 reveal group">
                        <div class="text-5xl mb-6 group-hover:scale-110 transition-transform duration-300">{{ item.icon }}</div>
                        <h3 class="text-2xl font-semibold mb-3">{{ item.title }}</h3>
                        <p class="text-slate-500 leading-relaxed font-light">{{ item.description }}</p>
                    </div>
                    {% endfor %}
                </div>
            </div>
        </section>
        """,
        "content_split": """
        <section class="py-32 px-6 bg-white">
            <div class="max-w-6xl mx-auto flex flex-col {% if props.layout == 'right' %}md:flex-row{% else %}md:flex-row-reverse{% endif %} items-center gap-16">
                <div class="w-full md:w-1/2 reveal">
                    <div class="relative rounded-[40px] overflow-hidden shadow-2xl transition-transform duration-500 hover:scale-[1.02]">
                        <img src="{{ props.image_url }}" alt="{{ props.title }}" class="w-full h-full object-cover">
                    </div>
                </div>
                <div class="w-full md:w-1/2 reveal">
                    <h2 class="text-4xl font-bold tracking-tight mb-6 leading-tight">{{ props.title }}</h2>
                    <p class="text-xl text-slate-500 leading-relaxed font-light mb-8">
                        {{ props.content }}
                    </p>
                </div>
            </div>
        </section>
        """,
        "faq_section": """
        <section class="py-32 px-6 bg-[#f5f5f7]">
            <div class="max-w-3xl mx-auto">
                <div class="text-center mb-16 reveal">
                    <h2 class="text-4xl font-bold tracking-tight">{{ props.title }}</h2>
                </div>
                <div class="space-y-4">
                    {% for faq in props.faqs %}
                    <div x-data="{ open: false }" class="bg-white rounded-3xl border border-slate-100 overflow-hidden reveal">
                        <button @click="open = !open" class="w-full p-6 text-left flex justify-between items-center group">
                            <span class="text-lg font-semibold group-hover:text-blue-600 transition">{{ faq.question }}</span>
                            <span class="text-2xl transition-transform" :class="open ? 'rotate-180' : ''">▾</span>
                        </button>
                        <div x-show="open" x-collapse class="p-6 pt-0 text-slate-500 font-light leading-relaxed">
                            {{ faq.answer }}
                        </div>
                    </div>
                    {% endfor %}
                </div>
            </div>
        </section>
        """,
        "cta_banner": """
        <section class="py-32 px-6 bg-white text-center overflow-hidden relative">
            <div class="max-w-4xl mx-auto reveal">
                <h2 class="text-5xl md:text-7xl font-extrabold tracking-tight mb-8 leading-tight">
                    {{ props.title }}
                </h2>
                <p class="text-xl md:text-2xl text-slate-500 mb-12 font-light">
                    {{ props.subtitle }}
                </p>
                <a href="{{ props.cta_link }}" class="bg-black text-white px-10 py-5 rounded-full font-semibold hover:bg-slate-800 transition-all duration-300 transform hover:scale-105 inline-block">
                    {{ props.cta_text }}
                </a>
            </div>
        </section>
        """,
        "footer": """
        <footer class="py-20 px-6 bg-white border-t border-slate-100 text-center">
            <div class="max-w-6xl mx-auto">
                <div class="text-slate-900 font-semibold mb-6">{{ props.company_name }}</div>
                <div class="flex justify-center space-x-8 mb-8">
                    {% for link in props.links %}
                    <a href="{{ link.url }}" class="text-slate-400 hover:text-black transition-colors text-sm font-medium">{{ link.label }}</a>
                    {% endfor %}
                </div>
                <p class="text-xs text-slate-400 font-light uppercase tracking-widest">{{ props.copyright }}</p>
            </div>
        </footer>
        """
    }

    def export(self, page_data: dict) -> str:
        def render_component(section):
            s_type = section.get('type') if isinstance(section, dict) else getattr(section, 'type', None)
            s_props = section.get('props') if isinstance(section, dict) else getattr(section, 'props', {})
            tpl_str = self.COMPONENTS.get(s_type, "<!-- Component not found -->")
            return Template(tpl_str).render(props=s_props)

        template = Template(self.BASE_TEMPLATE)
        return template.render(
            page_config=page_data.get('page_config', {}),
            sections=page_data.get('sections', []),
            render_component=render_component
        )
