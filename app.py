# app.py
# Gerador de Prompt Cinematográfico - Padrão definitivo com DETALHES VISUAIS unificados

import gradio as gr

# ------------------ Opções ------------------
cenarios = ["Casa abandonada", "Hospital em ruínas", "Parque esquecido", "Shopping vazio",
            "Estação de trem abandonada", "Base militar/deserto", "Biblioteca antiga",
            "Fábrica abandonada", "Floresta escura", "Deserto árido"]

personagens_predefinidos = ["Bob Esponja", "Mestre Splinter", "Homem-Aranha",
                             "Batman", "Coringa", "Superman", "Mulher-Maravilha",
                             "Lobo Mau", "Harry Potter", "Chapeuzinho Vermelho"]

detalhes_visuais = [
    # Elementos do local
    "Escombros", "Paredes grafitadas", "Móveis destruídos",
    "Equipamentos quebrados", "Papéis espalhados", "Trilhos enferrujados",
    "Vegetação crescendo dentro", "Janelas quebradas", "Portas quebradas",
    "Relógios parados",
    # Posições dos personagens
    "Em pé", "Deitado", "Parcialmente escondido", "Cabeça baixa", "Flutuando", "Sentado encostado na parede",
    # Detalhes de desgaste
    "Coberto de poeira", "Rasgado, velho e quebrado", "Roupas esfarrapadas",
    "Partes metálicas enferrujadas", "Pele envelhecida ou ressecada", "Olhar vazio ou triste",
    # Efeitos visuais
    "Poeira flutuando", "Partículas brilhantes", "Reflexos no vidro", "Teias de aranha",
    "Bokeh em fundo", "Lens flare sutil", "Desfoque suave", "Film grain cinematográfico"
]

climas = ["Nublado", "Chuva leve", "Chuva forte", "Neve", "Poeira", "Fumaça", "Vapor", "Névoa densa"]
horas_dia = ["Madrugada", "Amanhecer", "Manhã nublada", "Entardecer", "Crepúsculo", "Noite profunda"]

iluminacoes = ["Lanterna padrão", "Velas / luz ambiente fraca", "Luz fluorescente antiga",
               "Zero Blackout (somente o feixe ilumina)"]

detalhe_chao = ["Piso rachado", "Madeira apodrecida", "Concreto quebrado",
                "Azulejos sujos", "Poeira espessa", "Lixo espalhado",
                "Vidro quebrado", "Folhas secas espalhadas"]

# ------------------ Função de geração de prompt ------------------
def gerar_prompt(cenario, detalhes_visuais_selecionados, personagens_selecionados,
                 personagens_adicionais_texto, clima, hora, iluminacao):

    adicionais = [p.strip() for p in personagens_adicionais_texto.split(",") if p.strip()]
    personagens = personagens_selecionados + adicionais
    
    # separa posições/desgastes/effects automaticamente
    # aqui apenas listamos todos os detalhes visuais como texto contínuo
    detalhes_str = ", ".join(detalhes_visuais_selecionados)

    textos_personagens = []
    for p in personagens:
        textos_personagens.append(f"{p}, portrayed as aged, old, covered in thick dust, lifeless pose, static, immobile")
    tp = "\n".join(textos_personagens)
    
    prompt = f"""🖼️ Prompt de Imagem (Estático)

Vertical 9:16 format,
ultra realistic cinematic realism,
POV-style urban exploration inside {cenario},
first-person perspective representing the eyes of an unseen observer,
handheld flashlight visible in lower frame, beam scanning {detalhes_str},
black total absolute darkness outside the cone of light, everything beyond beam completely invisible, pure black void,
beam edges soft, circular illuminated spot projected on {detalhe_chao[0]},
cinematic film grain texture applied consistently,
soft volumetric light rays interacting with drifting dust particles inside cone,
low saturation muted nostalgic color palette (browns, grays, sepia tones, faded yellows),
nostalgic, quiet, melancholic, emotionally heavy mood, forgotten-by-time, cinematic silence,
flashlight beam gradually reveals:
{tp},
climate: {clima}, time: {hora},
effects: {detalhes_str},
lighting: {iluminacao},
no aggression, no horror,
no text, no watermark, no logo, no split screen

---

🎬 Prompt de Movimento (Cinematográfico)

Vertical 9:16 format,
ultra realistic cinematic realism,
POV-style urban exploration inside {cenario},
slow cinematic camera push forward into scene,
external handheld flashlight beam originates off-camera and slowly scans interior space,
black total absolute darkness outside cone of light, everything beyond beam completely invisible, pure black void,
beam edges soft, circular illuminated spot projected on {detalhe_chao[0]},
floating dust particles drifting naturally, illuminated with volumetric scattering,
cinematic film grain texture applied consistently,
low saturation muted nostalgic color palette (sepia, faded browns, grays),
nostalgic, melancholic, emotionally heavy mood, forgotten-by-time, cinematic silence,
flashlight beam gradually reveals:
{tp},
subtle handheld camera sway from unseen observer adds realism,
all motion comes exclusively from camera push forward, flashlight beam scanning, drifting dust particles, and handheld sway,
climate: {clima}, time: {hora},
effects: {detalhes_str},
lighting: {iluminacao},
no fast movement, no aggression, no horror,
no text, no watermark, no logo, no split screen
"""
    return prompt

# ------------------ Interface Gradio ------------------
with gr.Blocks() as demo:

    # --- CSS personalizado ---
    gr.HTML("""
    <style>
    body {
        background-color: #000000;
        color: #000000;
        font-family: Arial, sans-serif;
    }
    .gr-button {
        background-color: #C9A200;
        color: #000000;
        border: 2px solid #FFFFFF;
        border-radius: 10px;
        padding: 12px 25px;
        font-weight: bold;
        text-transform: uppercase;
        font-size: 16px;
        transition: all 0.2s ease;
    }
    .gr-button:hover {
        background-color: #B59100;
        border-color: #FFFFFF;
    }
    .gr-dropdown, .gr-checkbox-group, .gr-textbox {
        background-color: #111111;
        color: #000000;
        border: 2px solid #FFFFFF;
        border-radius: 5px;
        font-weight: bold;
        text-transform: uppercase;
    }
    </style>
    """)

    gr.Markdown("## Gerador de Prompt Cinematográfico - Padrão definitivo")

    saida = gr.Textbox(label="Prompt Final", lines=30)

    # Tópico 1: Cenário
    cenario = gr.Dropdown(cenarios, label="1️⃣ Cenário", value=cenarios[0])

    # Tópico 2: Detalhes Visuais (Elementos + Posições + Desgaste + Efeitos)
    detalhes_visuais_selecionados = gr.CheckboxGroup(detalhes_visuais, label="2️⃣ DETALHES VISUAIS")

    # Personagens
    personagens_selecionados = gr.CheckboxGroup(personagens_predefinidos, label="3️⃣ Personagens pré-definidos")
    personagens_adicionais = gr.Textbox(label="3️⃣a Personagens adicionais (separados por vírgula)", placeholder="Ex: Gato Félix, Elsa, Pikachu", lines=1)

    # Outras opções
    clima = gr.Dropdown(climas, label="4️⃣ Clima", value=climas[0])
    hora = gr.Dropdown(horas_dia, label="5️⃣ Hora do Dia", value=horas_dia[0])
    iluminacao = gr.Dropdown(iluminacoes, label="6️⃣ Iluminação", value=iluminacoes[0])

    gerar = gr.Button("✅ Gerar Prompt Final")

    gerar.click(fn=gerar_prompt, inputs=[cenario, detalhes_visuais_selecionados, personagens_selecionados,
                                        personagens_adicionais, clima, hora, iluminacao],
                outputs=[saida])

    demo.launch()