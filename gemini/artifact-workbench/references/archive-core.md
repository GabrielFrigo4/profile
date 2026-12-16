# Módulo — I/O Core de Pacotes Compactados e Anexos Opacos

Especialização modular da `artifact-workbench` para descoberta real no disco, higiene de sandbox, leitura/escrita UTF-8 segura de `.zip` e família `.tar.*`, sondagem empírica (_probe-first_), extração segura, symlinks, fallback MIME, patch cirúrgico e entrega nos 3 Regimes. Para streaming FFI (`ctypes`) de Zstandard (`.zst`/`.tar.zst`) e LZ4 Frame (`.lz4`/`.tar.lz4`), carregue também `references/archive-codecs.md`.

## 1. Camadas de Entrada (Disco Real > Prévia Inline) e _Batching_

- **Prévia inline no chat:** representação reduzida gerada pela plataforma (em `.zip`, `Collection Metadata` truncado; em `.tar.*`, bytes ilegíveis).
- **Disco local:** o arquivo original completo, byte a byte, gravado em `.` e `/mnt/data` (ou no caminho anunciado de upload na VM).

Nunca trate a prévia inline como verdade — inclusive em turnos de análise/planejamento ou após espera. Liste o disco lendo apenas os primeiros 16 _magic bytes_, ordenando do mais recente para o mais antigo, e combine descoberta + leitura seletiva na mesma chamada Python (_batching_):

```python
from pathlib import Path


def list_disk_attachments() -> list[tuple[str, int, float, bytes]]:
    """List files in local execution directories ordered from newest to oldest."""
    discovered: dict[str, tuple[int, float, bytes]] = {}
    for directory in (Path("."), Path("/mnt/data")):
        if not directory.exists():
            continue
        for candidate in directory.iterdir():
            if not candidate.is_file():
                continue
            file_stat = candidate.stat()
            existing = discovered.get(candidate.name)
            if existing is not None and existing[1] >= file_stat.st_mtime:
                continue
            with candidate.open("rb") as handle:
                header = handle.read(16)
            discovered[candidate.name] = (file_stat.st_size, file_stat.st_mtime, header)
    ordered = sorted(discovered.items(), key=lambda item: (-item[1][1], item[0]))
    return [(name, size, mtime, header) for name, (size, mtime, header) in ordered]
```

### Higiene de Sandbox (Anti-_Fence Breakout_, `stdout` e Imports)

No Regime 2, a UI envolve código e `stdout` em três crases: nunca escreva crases triplas literais (use `FENCE = chr(96) * 3`), imprima apenas contagens/hashes/recortes curtos sanitizando crases com `.replace(chr(96), "'")`, e proteja todo `import` não-stdlib com `importlib.util.find_spec` ou `try/except ImportError`.

## 2. Formatos Prioritários Validados (Ida e Volta)

| Família / Extensões                                                         | Motor nativo ou de sistema                                  | Observações técnicas                                                             |
| :-------------------------------------------------------------------------- | :---------------------------------------------------------- | :------------------------------------------------------------------------------- |
| `.zip` (`.epub`, `.docx`, `.xlsx`, `.pptx`, `.odt`, `.whl`, `.jar`, `.apk`) | `zipfile` → `bsdtar -a` → `7z -mcu=on` (CLI `zip` só ASCII) | `zipfile` ativa UTF-8 (`0x800`) em nomes não-ASCII; Info-ZIP `zip` grava `0x0`.  |
| `.tar`                                                                      | `tarfile` (`r:`/`w:`) e CLI `tar`                           | Se o exportador rejeitar MIME `.tar`, reempacote em `.tar.gz` e apague o `.tar`. |
| `.tar.gz` / `.tgz` / `.gz`                                                  | `tarfile` + `gzip`                                          | Fallback universal padrão para entrega TAR comprimida.                           |
| `.tar.bz2` / `.tbz2` / `.bz2`                                               | `tarfile` + `bz2`                                           | Suporte nativo na biblioteca padrão Python.                                      |
| `.tar.xz` / `.txz` / `.xz`                                                  | `tarfile` + `lzma` (`FORMAT_XZ`)                            | Melhor taxa de compressão nativa na biblioteca padrão.                           |
| `.tar.lzma` / `.tlz` / `.lzma`                                              | `tarfile` + `lzma` (`FORMAT_AUTO`)                          | Abrir stream `lzma` explicitamente e envolver em `tarfile.open(fileobj=...)`.    |
| `.tar.br` / `.br`                                                           | Pacote Python `brotli`                                      | Comprimir/descomprimir payload e envolver em `tarfile`.                          |
| `.tar.zst` / `.tzst` / `.zst`                                               | `compression.zstd`/`zstandard` → `zstd` → `libzstd.so.1`    | Em `ctypes`, usar `ZSTD_decompressStream` drenando até retorno `0` sem truncar.  |
| `.tar.lz4` / `.lz4`                                                         | `lz4.frame` → `lz4` → `liblz4.so.1`                         | Em `ctypes`, usar `LZ4F_decompress` drenando todos os frames até retorno `0`.    |
| `.a` / `.ar` / `.deb`                                                       | CLI `ar` e `dpkg-deb`                                       | Inspeção e extração direta em workspace isolado.                                 |

### Escrita UTF-8 Segura em ZIP (`0x800`, Diretórios, Modos e Symlinks)

Prefira `zipfile` em Python (ou `bsdtar -a` / `7z -mcu=on`) para ligar a flag UTF-8 (`0x800`) em nomes não-ASCII, preservando diretórios vazios (barra `/` final, bit DOS `0x10`, `ZIP_STORED`), modos Unix (`external_attr`) e symlinks (`S_IFLNK`, sem desreferenciar):

```python
import os
import stat
import time
import zipfile
from pathlib import Path


def write_utf8_zip(source_root: Path, relative_paths: list[str], output_zip_path: Path) -> None:
    """Create a ZIP preserving UTF-8 filenames, Unix modes, directories, and symlinks."""
    with zipfile.ZipFile(output_zip_path, "w", compression=zipfile.ZIP_DEFLATED, allowZip64=True) as archive:
        for relative_path in relative_paths:
            cleaned = relative_path.replace("\\", "/").strip("/")
            if not cleaned or cleaned == ".":
                continue
            full_path = source_root / cleaned
            file_stat = os.lstat(full_path)
            is_directory = stat.S_ISDIR(file_stat.st_mode)
            entry_name = f"{cleaned}/" if is_directory else cleaned
            modified_tuple = time.localtime(max(file_stat.st_mtime, 315532800))[:6]
            info = zipfile.ZipInfo(filename=entry_name, date_time=modified_tuple)
            info.create_system = 3
            info.external_attr = (file_stat.st_mode & 0xFFFF) << 16
            if is_directory:
                info.external_attr |= 0x10
                info.compress_type = zipfile.ZIP_STORED
                archive.writestr(info, b"")
            elif stat.S_ISLNK(file_stat.st_mode):
                info.compress_type = zipfile.ZIP_STORED
                archive.writestr(info, os.readlink(full_path).encode("utf-8"))
            else:
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, full_path.read_bytes())
```

_(Rotinas de streaming Zstandard e LZ4 Frame residem em `references/archive-codecs.md`.)_

### Descompressão Unificada de Streams e Família TAR

`decompress_stream_bytes()` detecta a compressão pelos _magic bytes_ reais (recorrendo à extensão apenas para `.lzma` legado e `.br`), servindo a arquivos únicos e a `open_tar_any()`:

```python
import bz2
import gzip
import io
import lzma
import tarfile
from pathlib import Path


def decompress_stream_bytes(file_path: Path) -> bytes:
    """Decompress a single-file stream detected by magic bytes or legacy suffix."""
    raw_bytes = file_path.read_bytes()
    lower_name = file_path.name.lower()
    if raw_bytes.startswith(b"\x1f\x8b"):
        return gzip.decompress(raw_bytes)
    if raw_bytes.startswith(b"BZh"):
        return bz2.decompress(raw_bytes)
    if raw_bytes.startswith(b"\xfd7zXZ\x00"):
        return lzma.decompress(raw_bytes, format=lzma.FORMAT_XZ)
    if raw_bytes.startswith(b"\x28\xb5\x2f\xfd"):
        return decompress_zstd_bytes(raw_bytes)
    if raw_bytes.startswith(b"\x04\x22\x4d\x18"):
        return decompress_lz4_bytes(raw_bytes)
    if lower_name.endswith((".tar.lzma", ".tlz", ".lzma")):
        return lzma.decompress(raw_bytes, format=lzma.FORMAT_AUTO)
    if lower_name.endswith((".tar.br", ".br")):
        import brotli

        return brotli.decompress(raw_bytes)
    return raw_bytes


def open_tar_any(file_path: Path) -> tarfile.TarFile:
    """Open any supported plain or compressed TAR archive as read-only."""
    return tarfile.open(fileobj=io.BytesIO(decompress_stream_bytes(file_path)), mode="r:")
```

## 3. Protocolo _Probe-First_ para Formatos Não-Stdlib

Nunca grave listas negativas permanentes. Diante de um formato não listado, sonde em três camadas (Python, CLI no `PATH` e bibliotecas `.so`) antes de declarar indisponibilidade na sessão atual e sugerir reenvio (`.tar.xz`, `.tar.gz`, `.zip`):

```python
import ctypes.util
import importlib.util
import shutil


def probe_format_support(
    python_modules: list[str],
    cli_executables: list[str],
    shared_libraries: list[str],
) -> dict[str, list[str]]:
    """Probe available Python modules, CLI tools, and shared libraries in the sandbox."""
    return {
        "python": [name for name in python_modules if importlib.util.find_spec(name) is not None],
        "cli": [name for name in cli_executables if shutil.which(name) is not None],
        "shared_libraries": [name for name in shared_libraries if ctypes.util.find_library(name) is not None],
    }
```

## 4. Inspeção Limpa, Extração Segura, Symlinks e Fallback MIME

Ao explorar repositórios empacotados, filtre diretórios de VCS, cache e dependências por padrão (salvo pedido explícito de histórico Git ou dependências):

```python
from pathlib import PurePosixPath

NOISE_DIRECTORY_NAMES = {
    ".git", "node_modules", "__pycache__", ".venv", "venv",
    ".tox", ".mypy_cache", ".pytest_cache",
}


def is_noise_member(member_name: str) -> bool:
    """Return True when an archive member lies under a VCS, cache, or dependency folder."""
    segments = PurePosixPath(member_name.replace("\\", "/")).parts
    return any(segment in NOISE_DIRECTORY_NAMES for segment in segments)
```

- **Inspeção em memória (preferencial):** para ler ou buscar, use `zip_archive.read` / `tar_archive.extractfile` sem extrair tudo ao disco.
- **Extração segura e symlinks:** valide cada caminho contra _path traversal_ (`../` ou raiz absoluta) e use `extractall(destination, filter="data")` no TAR. Como `filter="data"` bloqueia symlinks externos (comuns em _dotfiles_), ao editar pacotes com links legítimos reconstrua o TAR preservando `TarInfo` em memória.
- **Preservação pontual:** mantenha ordem, permissões (`mode`), finais de linha (`LF`/`CRLF`), symlinks e integridade byte a byte dos intocados, validando com `references/package-audit.md`.
- **Fallback `.tar` → `.tar.gz`:** se o exportador rejeitar `.tar` sem compressão (`application/octet-stream`), reempacote em `.tar.gz`, remova o `.tar` rejeitado e informe a troca.

## 5. Bundles Textuais Multi-Arquivo Concatenados

Além de pacotes binários/estruturados de primeira classe, o usuário pode enviar ou pedir **bundles textuais concatenados** (`.txt`, `.md`, `.xml`) agregando arquivos por cabeçalhos ou tags. Na leitura, detecte o delimitador real e parseie silenciosamente sem exibir o conteúdo integral no chat; na entrega, mantenha `.zip` e `.tar.*` como padrão fiel (preservando permissões, binários, symlinks e `LF`/`CRLF`), gerando bundle textual apenas sob pedido explícito.

## 6. Patch Cirúrgico de `.zip` Existente (Preservação Bit a Bit)

Ao atualizar arquivos específicos em um `.zip` existente, nunca recrie o pacote inteiro a partir de uma pasta extraída:

1. Itere sobre `zin.infolist()` do arquivo original.
2. Para diretórios e arquivos **intocados**, copie exatamente o objeto `ZipInfo` e os bytes originais (`LF`/`CRLF`, `external_attr` e timestamps preservados).
3. Para arquivos **editados**, grave novo `ZipInfo` preservando `compress_type` e `external_attr`, com `flag_bits |= 0x800` (UTF-8) e `date_time` atualizado.
4. Valide após a escrita: bloqueio de _path traversal_, `zcheck.testzip() is None`, `0` arquivos vazios novos e asserção automática de **SHA-256 idêntico** para 100% das entradas intocadas.

## 7. Entrega de Repositórios nos 3 Regimes (`.zip`, Pareamento 1:1 e Degradação Graciosa)

- **Regime 1 (ou após queda do Python no Regime 2):** declare ausência de runtime objetivamente, evite loops e entregue arquivos/trechos completos inline (ou indique VM quando houver build binário).
- **Regimes 2 e 3 — zero scripts de patch locais e pareamento 1:1:** nunca emita scripts de patch para editar arquivos de projeto diretamente no host (o que dessincroniza sandbox e host). Aplique e valide tudo na sandbox, gere `.zip` atualizado com timestamp (`Nome-YYYYMMDD-HHMM.zip`) e `SHA-256` — inclusive após microajustes — pareado ao bloco de sincronização. Comandos diretos no host limitam-se a configuração pura do SO fora do projeto.
- **Metadados reais e zero bytecode:** preencha `ZipInfo.date_time` com timestamp local real (ex.: `ZoneInfo` do usuário ou `time.localtime(st.st_mtime)[:6]`, nunca 1980), execute staging com `PYTHONDONTWRITEBYTECODE=1 python3 -B`, exclua `.git`, `__pycache__` e `*.py[cod]`, e asserte `0` entradas de bytecode no `.zip`.
- **Bloco único de overlay, testes e logs (`zsh`/POSIX):** envolva em `sh -eu <<'EOF' ... EOF` (sem `set -eu` solto em shell interativo) validando `SHA-256`, aplicando via `rsync -ac` apenas nos caminhos modificados (preservando `.git` e formatação Prettier de repos intocados), limpando `__pycache__`/`*.py[cod]`, checando submódulos com `[ -e "${repo_dir}/.git" ]`, sincronizando clones instalados com `git pull --ff-only`, removendo `~/.zcompdump*` quando aplicável, rodando validação/CI e salvando logs de falha em `~/Downloads`.

## 8. Gotchas Específicos

- **Ler arquivo gigante em RAM só para checar cabeçalho:** use `file_handle.read(16)` em vez de `read_bytes()[:16]`.
- **Acreditar no `Collection Metadata` sem checar o disco:** valide `.` e `/mnt/data` mesmo em turnos de análise ou após espera.
- **Fragmentar inspeções e esgotar chamadas:** consolide sondagem + leituras seletivas em 1–2 chamadas no Regime 2.
- **Gravar ZIP não-ASCII via Info-ZIP (`zip`):** prefira `zipfile`, `bsdtar -a` ou `7z -mcu=on` para manter `flag_bits = 0x800`.
- **Esquecer `.tar` rejeitado no diretório de saída:** apague-o após converter `.tar` → `.tar.gz`.
- **Alterar permissões, symlinks ou `CRLF ↔ LF` de intocados:** preserve bit a bit e valide com `references/package-audit.md`.
