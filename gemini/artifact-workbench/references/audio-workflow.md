# Módulo — Ingestão, Inventário e Processamento de Áudio (3 Regimes)

Especialização modular da `artifact-workbench` para inspecionar, ordenar, converter, fatiar e registrar decisões extraídas de áudios soltos ou lotes compactados (`.mp3`, `.opus`, `.ogg`, `.wav`, `.m4a`, `.amr`, `.zip` de áudios) nos 3 Regimes de Capacidade. Assume os invariantes de `SKILL.md` já ativos.

## 1. Protocolo Dual-Mode por Regime

| Regime                                 | Capacidade real                                                                           | Fluxo obrigatório                                                                                                                                                                                                                                                                                                                           |
| :------------------------------------- | :---------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Regime 1 (Chat sem execução)**       | Leitura multimodal direta apenas de anexos soltos                                         | Ouça áudios anexados diretamente; se o usuário enviar `.zip` de áudios, declare a limitação de extração logo na primeira ocorrência e peça os áudios soltos ou sessão com VM/Python.                                                                                                                                                        |
| **Regime 2 (Sandbox Python restrito)** | Extração de `.zip` e inspeção em `/mnt/data`, sem leitor multimodal de arquivos extraídos | Descompacte o `.zip`, ordene os arquivos, valide 16 _magic bytes_, meça duração básica com biblioteca padrão (`wave`) ou pacotes presentes via `importlib.util.find_spec` (`pydub`, `mutagen`), e declare explicitamente que escuta multimodal de arquivos internos e ASR local não estão disponíveis salvo se um pacote ASR for detectado. |
| **Regime 3 (Work / VM completa)**      | `bash`, `ffprobe`, `ffmpeg`, disco persistente e leitura multimodal via `view_file`       | Extraia o `.zip` com `unzip -DD`/`touch`, rode inventário via `ffprobe`, escute via leitor multimodal em lotes ordenados, persista notas estruturadas em `audio-notes.md` e use `ffmpeg` de forma cirúrgica apenas quando necessário.                                                                                                       |

## 2. Fluxo Canônico no Regime 3 (VM Completa)

1. **Extração e inventário ordenado (`ffprobe`):** extraia para pasta dedicada no workspace, atualize timestamps e liste nome, formato e duração em segundos em uma única passagem:

```sh
for audio_file in intermediate/audios/*; do
    duration="$(ffprobe -v error -show_entries format=duration,format_name -of default=noprint_wrappers=1:nokey=1 "${audio_file}")"
    printf '%s\t%s\n' "${audio_file}" "$(printf '%s' "${duration}" | tr '\n' ' ')"
done
```

2. **Escuta multimodal ordenada + memória anti-compactação (`audio-notes.md`):**
    - Em lotes numerados (ex.: `Autor01..06`, `Autor07..12`), abra os áudios em ordem cronológica via leitor multimodal (`view_file`) em lotes controlados (4 a 6 arquivos por rodada).
    - Após cada lote, grave imediatamente em `audio-notes.md` no workspace: nome do arquivo, autor/tópico, decisões fechadas, contradições corrigidas pelo próprio usuário em áudios posteriores e restrições explícitas. Esse arquivo protege integralmente os detalhes caso a conversa sofra compactação de contexto antes da entrega final.
    - Deduplique silenciosamente anexos repetidos (ex.: `*_2.mp3` ou mesmo hash SHA-256).

3. **Uso cirúrgico de `ffmpeg` (somente quando o codec ou duração exigir):**
    - **Conversão de codec não aceito diretamente** (`.opus`, `.amr`, `.ogg` de mensageiros → `.mp3` mono 16 kHz):

```sh
ffmpeg -y -i entrada.opus -ac 1 -ar 16000 -b:a 48k saida.mp3
```

    - **Fatiamento obrigatório para áudios longos (`> 15 min` / `900 s`):** segmente antes da escuta multimodal para evitar truncamento ou perda de atenção:

```sh
ffmpeg -y -i longo.mp3 -f segment -segment_time 900 -c copy parte_%02d.mp3
```

    - **Remoção opcional de silêncio prolongado** (apenas em gravações com pausas muito longas):

```sh
ffmpeg -y -i entrada.mp3 -af "silenceremove=stop_periods=-1:stop_duration=1.5:stop_threshold=-35dB" limpo.mp3
```

4. **ASR local estritamente via `probe-first`:** nunca assuma que `whisper`, `faster_whisper`, `librosa` ou `speech_recognition` existem na VM. Sondagem obrigatória antes de importar:

```python
import importlib.util

def probe_audio_runtime() -> dict[str, bool]:
    """Check availability of optional local audio and ASR packages."""
    candidates = ("pydub", "wave", "scipy", "mutagen", "librosa", "whisper", "faster_whisper", "speech_recognition")
    return {name: importlib.util.find_spec(name) is not None for name in candidates}
```

Quando não houver ASR local instalado (cenário padrão), priorize a escuta multimodal nativa em lotes ordenados + `audio-notes.md` sem tentar instalar modelos pesados desnecessariamente.

## 3. Gotchas Específicos

- **Confiar apenas na memória da conversa para lotes de 10+ áudios:** sessões longas sofrem compactação de contexto; sem `audio-notes.md` gravado no disco, decisões sutis dos primeiros áudios se perdem.
- **Processar áudios fora de ordem cronológica:** em gravações sequenciais de brainstorm, áudios posteriores frequentemente revogam ideias dos iniciais; ordene sempre numericamente antes de consolidar decisões.
- **Tentar importar `whisper` sem `find_spec`:** gera erro imediato (`ModuleNotFoundError`) e desperdício de turno quando a VM já oferece leitura multimodal direta.
