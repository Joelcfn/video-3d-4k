# Vídeo 3D em 4K

Skill para Codex que conduz a criação de animações originais em Blender. Cada vídeo tem o seu próprio plano, estado, ficheiros editáveis e revisões. Podes começar sem escrever um pedido técnico.

## Experimentar

Abre a pasta deste repositório no Codex. Também podes copiar apenas [video-3d-4k](.agents/skills/video-3d-4k) para a pasta `.agents/skills/` de outro projeto. Para a disponibilizar em todos os projetos do teu computador, coloca a pasta da skill dentro de `~/.codex/skills/`. Inicia uma nova conversa após a instalação.

Escolhe uma forma de começar.

- **Por perguntas** — «Usa $video-3d-4k. Faz-me uma pergunta de cada vez para criarmos um vídeo novo.»
- **Por fotografia** — anexa uma imagem e escreve «Usa $video-3d-4k. Faz uma proposta de movimento a partir desta imagem.»
- **Por referência** — envia o link do Adobe Stock junto de «Usa $video-3d-4k. Cria uma animação original inspirada nesta referência.»
- **Projetos diferentes** — «Usa $video-3d-4k. Quero um projeto separado para cada um destes links.»
- **Retoma** — «Usa $video-3d-4k e continua a partir do ESTADO.md desta pasta.»

Se uma página não estiver acessível, uma captura de ecrã ou uma descrição pode bastar. A skill não compra nem descarrega material comercial. Uma imagem fixa permite propor o movimento. Não contém a animação de origem.

## Conteúdo

O repositório contém apenas a skill e os assistentes de preparação e validação. Os programas, vídeos, fotografias e projetos anteriores ficam fora deste repositório. A produção usa Blender, Python, FFmpeg e ffprobe. Os scripts foram testados com Blender 4.5.2 e Python 3.13 em Windows. A escolha de dispositivo e o tempo de renderização dependem da máquina.

A configuração sugerida para loops horizontais é 3840 × 2160, 60 fps, 15 segundos e sem áudio. Podes mudar a duração, a orientação, o som e o ritmo. O agente cria o conteúdo específico de cada cena e verifica o vídeo. Os scripts auxiliares, por si sós, não convertem um link num vídeo.
