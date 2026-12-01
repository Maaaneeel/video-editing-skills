# Skills de edição de vídeo

Coleção de skills para Codex. O fluxo principal vai da transcrição e dos cortes à revisão do MP4. Cada skill tem um `SKILL.md` e mantém seus recursos no próprio diretório.

## Edição e motion graphics

| Skill | Use para |
| --- | --- |
| [edicao-video-falado-remotion](skills/edicao-video-falado-remotion/SKILL.md) | Transcrever, cortar, legendar, reenquadrar, sincronizar efeitos e conferir a exportação de vídeos falados e Reels. |
| [motion-graphics-remotion](skills/motion-graphics-remotion/SKILL.md) | Animar títulos, cartelas, ilustrações, objetos articulados e sobreposições sincronizadas à fala. |
| [motion-narrado](skills/motion-narrado/SKILL.md) | Dirigir explicativos narrados, organizar cenas e movimentos a partir da voz e revisar a fluidez do vídeo. |
| [remotion-depth-rebuild](skills/remotion-depth-rebuild/SKILL.md) | Analisar referências quadro a quadro e reconstruir o movimento com arte independente, máscaras, foco e paralaxe. |

## Produção especializada

| Skill | Use para |
| --- | --- |
| [criacao-de-video-ia](skills/criacao-de-video-ia/SKILL.md) | Produzir clipes narrativos com continuidade, locução, áudio e montagem. |
| [gospelzim-wan-video](skills/gospelzim-wan-video/SKILL.md) | Aplicar o fluxo de criação por cenas ao formato infantil Gospelzim. |
| [stickman](skills/stickman/SKILL.md) | Montar Shorts narrativos em 2,5D no Blender com câmera, atuação e profundidade. |
| [topfiveology](skills/topfiveology/SKILL.md) | Selecionar, montar, renderizar e medir Shorts Top 5 sem locução. |

A criação por cenas e a extensão Gospelzim vieram do [repositório público original](https://github.com/Maaaneeel/criacao-de-video-ia), na revisão `15031ddf44696705c9d44223f4a677db976c1281`. O pacote especializado [motion-lancamento](https://github.com/Maaaneeel/motion-lancamento-skill) reúne os recursos para lançamentos musicais.

## Instalação

No Codex, peça ao `$skill-installer` para instalar o diretório da skill deste repositório. Por exemplo, use `https://github.com/Maaaneeel/video-editing-skills/tree/main/skills/edicao-video-falado-remotion`. Também é possível instalar pelo CLI de Agent Skills:

```bash
npx skills add Maaaneeel/video-editing-skills --all
```

Depois de instalada, invoque a skill pelo nome. Instale o motor de vídeo e as ferramentas indicadas no fluxo que você escolher.

## Ferramentas e skills externas

- [Remotion](https://github.com/remotion-dev/remotion) para compor e renderizar em React.
- [HyperFrames](https://github.com/heygen-com/hyperframes) para composição em HTML, animação, áudio, CLI e reconstrução de referências.
- [HyperFrames Student Kit](https://github.com/nateherkai/hyperframes-student-kit) para `edit-video`, `cut-silences`, `cut-mistakes`, `short-form-edit`, `video-storytelling`, `hyperframes-video-beats` e `style-library`. O kit contém os scripts e as referências usados por essas skills.
- [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) e [Lemo Opuscar](https://github.com/lemomo-ai/lemo-opuscar) como repertório de câmera, transições, composição e acabamento.
- [FFmpeg e FFprobe](https://ffmpeg.org/) para corte, conversão e verificação, [Whisper](https://github.com/openai/whisper) para transcrição e [Blender](https://www.blender.org/) para as animações 2,5D.
- [ElevenLabs](https://elevenlabs.io/) para narração e efeitos sonoros quando o projeto pedir.

As referências a projetos locais dentro das skills descrevem os estudos de caso originais. Para reproduzir uma edição, forneça seus próprios arquivos de projeto, mídia e configuração.
