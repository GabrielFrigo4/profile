# Cartucho — I/O de Pacotes Compactados e Anexos Opacos

Especialização modular da `artifact-workbench` para descoberta real no disco, sondagem empírica (_probe-first_), inspeção silenciosa em lote (_batching_), extração segura e reempacotamento fiel de pacotes compactados e anexos opacos. Assume os princípios universais do `SKILL.md` já ativos.

## 1. Física das Duas Camadas (Disco Real > Prévia Inline) e _Batching_

Quando o usuário envia um anexo neste ambiente, o conteúdo chega por duas camadas independentes:

- **Camada de prévia inline no chat:** representação reduzida gerada pela plataforma para proteger a janela de contexto. Em `.zip`, aparece apenas um índice `Collection Metadata` (truncado em pacotes grandes); em `.tar.gz`, `.tar.xz`, `.tar.bz2`, `.tar.lzma`, `.tar.br`, `.tar.zst` ou `.tar.lz4`, aparecem bytes brutos ilegíveis.
- **Camada de disco local no ambiente de execução:** o arquivo original completo, byte a byte, gravado no diretório de trabalho (`.` e `/mnt/data`) desde o momento do upload.

Nunca trate a prévia inline como verdade sobre o que chegou — **inclusive em turnos de análise ou planejamento sem edição, ou quando a skill foi ativada turnos antes durante uma espera**. O primeiro gesto obrigatório diante de qualquer anexo compactado, truncado ou binário é listar o disco local lendo apenas os primeiros 16 _magic bytes_ (sem carregar o arquivo inteiro em RAM) e ordenando do mais recente (`modified_time`) para o mais antigo — combinando essa descoberta com a leitura seletiva dos arquivos-alvo na mesma chamada Python (_batching_) para não desperdiçar orçamento de ferramentas em chamadas picotadas.

```python
from pathlib import Path


def list_disk_attachments() -> list[tuple[str, int, float, bytes]]:
    """List files in the local execution directories ordered from newest to oldest."""
    discovered_files: dict[str, tuple[int, float, bytes]] = {}
    for search_directory in (Path("."), Path("/mnt/data")):
        if not search_directory.exists():
            continue
        for candidate_path in search_directory.iterdir():
            if not candidate_path.is_file():
                continue
            file_stat = candidate_path.stat()
            existing_entry = discovered_files.get(candidate_path.name)
            if existing_entry is not None and existing_entry[1] >= file_stat.st_mtime:
                continue
            with candidate_path.open("rb") as file_handle:
                header_bytes = file_handle.read(16)
            discovered_files[candidate_path.name] = (
                file_stat.st_size,
                file_stat.st_mtime,
                header_bytes,
            )
    ordered_entries = sorted(
        discovered_files.items(),
        key=lambda entry: (-entry[1][1], entry[0]),
    )
    return [
        (file_name, byte_size, modified_time, header_bytes)
        for file_name, (byte_size, modified_time, header_bytes) in ordered_entries
    ]
```

### Higiene de Sandbox (Anti-_Fence Breakout_, `stdout` Compacto e Imports Protegidos)

A interface envolve tanto o código Python enviado quanto o `stdout` retornado em blocos de três crases. Qualquer sequência literal de três crases no código Python (ex.: regex buscando blocos cercados ou strings gerando Markdown) ou no `stdout` (imprimir arquivos `.md` brutos) quebra a cerca da UI e despeja código e saída no chat:

- **Código Python:** nunca escreva três crases literais — monte cercas dinamicamente com `FENCE = chr(96) * 3`.
- **`stdout` enxuto e sanitizado:** imprima apenas inventário, contagens, hashes ou recortes curtos, sanitizando crases com `.replace(chr(96), "'")`.
- **Imports não-stdlib protegidos:** nunca execute `import` seco de biblioteca não-stdlib (`yaml`, `fitz`, `pypdf`, `brotli`, `lxml`, etc.) no topo de scripts — use sempre `importlib.util.find_spec(...)` ou `try...except ImportError` para jamais derrubar o turno com `ModuleNotFoundError`.

## 2. Formatos de Primeira Classe Validados (Ida e Volta)

Estes formatos são suportados para leitura e escrita determinística com preservação de estrutura e metadados:

| Família / Extensões                                                                           | Motor nativo ou de sistema                                                                                                                                     | Observações técnicas                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.zip` e contêineres ZIP (`.epub`, `.docx`, `.xlsx`, `.pptx`, `.odt`, `.whl`, `.jar`, `.apk`) | Escrita preferencial: `zipfile` → `bsdtar -a` → `7z`/`7zz -mcu=on` (CLI `zip` Info-ZIP apenas para ASCII puro ou último recurso); leitura: `zipfile` / `unzip` | Info-ZIP `zip` grava `flag_bits = 0x0` em nomes não-ASCII mesmo sob `LC_ALL=C.UTF-8`, corrompendo acentos entre plataformas; `zipfile` grava automaticamente a flag UTF-8 (`0x800`) em nomes não-ASCII.                          |
| `.tar`                                                                                        | `tarfile` (`r:` / `w:`) e CLI `tar`                                                                                                                            | Em exportação, se o exportador rejeitar `.tar` cru, aplicar fallback automático para `.tar.gz` e remover o `.tar` rejeitado.                                                                                                     |
| `.tar.gz` / `.tgz` / `.gz`                                                                    | `tarfile` + `gzip` e CLI `gzip`/`gunzip`                                                                                                                       | Fallback universal padrão para entrega TAR comprimida.                                                                                                                                                                           |
| `.tar.bz2` / `.tbz2` / `.bz2`                                                                 | `tarfile` + `bz2`                                                                                                                                              | Suporte nativo na biblioteca padrão Python.                                                                                                                                                                                      |
| `.tar.xz` / `.txz` / `.xz`                                                                    | `tarfile` + `lzma` (`FORMAT_XZ`)                                                                                                                               | Melhor taxa de compressão nativa na biblioteca padrão.                                                                                                                                                                           |
| `.tar.lzma` / `.tlz` / `.lzma`                                                                | `tarfile` + `lzma` (`FORMAT_ALONE` / `FORMAT_AUTO`)                                                                                                            | Abrir o stream `lzma` explicitamente e envolver em `tarfile.open(fileobj=...)`.                                                                                                                                                  |
| `.tar.br` / `.br`                                                                             | Pacote Python `brotli`                                                                                                                                         | Comprimir/descomprimir payload e envolver em `tarfile`.                                                                                                                                                                          |
| `.tar.zst` / `.tzst` / `.zst`                                                                 | Módulo Python (`compression.zstd` / `zstandard`) → CLI `zstd` → `libzstd.so.1` via `ctypes`                                                                    | Na via `ctypes`, usar sempre streaming (`ZSTD_decompressStream`) drenando toda a saída até `input_buffer.position == input_buffer.size and stream_result == 0` e abortando em frames truncados/estagnados.                       |
| `.tar.lz4` / `.lz4`                                                                           | Módulo Python (`lz4.frame`) → CLI `lz4` → `liblz4.so.1` via `ctypes`                                                                                           | Na via `ctypes`, usar a API de frame (`LZ4F_decompress` / `LZ4F_compressFrame`) drenando todos os frames concatenados até `read_offset == len(compressed_data) and status_code == 0` e abortando em frames truncados/estagnados. |
| `.a` / `.ar` / `.deb`                                                                         | CLI `ar` e `dpkg-deb`                                                                                                                                          | Inspeção e extração direta em workspace isolado.                                                                                                                                                                                 |

### Escrita UTF-8 Segura em ZIP (Preservando Flag `0x800`, Diretórios, Modos Unix e Symlinks)

Ao empacotar ou reempacotar arquivos `.zip` contendo caminhos acentuados ou Unicode, prefira `zipfile` em Python (ou `bsdtar -a` / `7z -mcu=on` no shell) em vez do binário `zip` (Info-ZIP), que pode gravar `flag_bits = 0x0` mesmo em locale UTF-8. A biblioteca padrão `zipfile` liga automaticamente o bit `0x800` para qualquer nome não-ASCII enquanto preserva diretórios (incluindo pastas vazias, com barra `/` final, bit DOS `0x10`, `ZIP_STORED` e payload vazio), modos Unix (`external_attr`) e symlinks (`S_IFLNK`, inclusive links para diretórios, sem desreferenciar).

```python
import os
import stat
import time
import zipfile
from pathlib import Path


def write_utf8_zip(source_root: Path, relative_paths: list[str], output_zip_path: Path) -> None:
    """Create a ZIP archive preserving UTF-8 filenames, Unix modes, directories, and symlinks."""
    with zipfile.ZipFile(output_zip_path, "w", compression=zipfile.ZIP_DEFLATED, allowZip64=True) as zip_archive:
        for relative_path in relative_paths:
            cleaned_relative = relative_path.replace("\\", "/").strip("/")
            if not cleaned_relative or cleaned_relative == ".":
                continue
            full_path = source_root / cleaned_relative
            file_stat = os.lstat(full_path)
            is_directory = stat.S_ISDIR(file_stat.st_mode)
            entry_name = f"{cleaned_relative}/" if is_directory else cleaned_relative
            modified_tuple = time.localtime(max(file_stat.st_mtime, 315532800))[:6]
            entry_info = zipfile.ZipInfo(filename=entry_name, date_time=modified_tuple)
            entry_info.create_system = 3
            entry_info.external_attr = (file_stat.st_mode & 0xFFFF) << 16
            if is_directory:
                entry_info.external_attr |= 0x10
                entry_info.compress_type = zipfile.ZIP_STORED
                zip_archive.writestr(entry_info, b"")
            elif stat.S_ISLNK(file_stat.st_mode):
                entry_info.compress_type = zipfile.ZIP_STORED
                zip_archive.writestr(entry_info, os.readlink(full_path).encode("utf-8"))
            else:
                entry_info.compress_type = zipfile.ZIP_DEFLATED
                zip_archive.writestr(entry_info, full_path.read_bytes())
```

### Leitura e Escrita de Zstandard (Cascata Python → CLI → `libzstd.so.1`)

Tenta primeiro o módulo Python disponível (`compression.zstd` ou `zstandard`), depois o binário `zstd` no `PATH` e, por fim, faz streaming seguro via `libzstd.so.1` mantendo o buffer de origem vivo em memória, drenando todo o buffer interno em payloads grandes (acima do bloco de 64 KB), suportando múltiplos frames concatenados e abortando em entradas vazias ou frames truncados/estagnados.

```python
import ctypes
import ctypes.util
import io
import shutil
import subprocess


class _ZstdInputBuffer(ctypes.Structure):
    _fields_ = [("source", ctypes.c_void_p), ("size", ctypes.c_size_t), ("position", ctypes.c_size_t)]


class _ZstdOutputBuffer(ctypes.Structure):
    _fields_ = [("destination", ctypes.c_void_p), ("size", ctypes.c_size_t), ("position", ctypes.c_size_t)]


def decompress_zstd_bytes(compressed_data: bytes) -> bytes:
    """Decompress Zstandard bytes via stdlib/zstandard, CLI zstd, or libzstd streaming."""
    if not compressed_data:
        raise RuntimeError("empty ZSTD stream")
    try:
        from compression import zstd as stdlib_zstd

        return stdlib_zstd.decompress(compressed_data)
    except ImportError:
        pass
    try:
        import zstandard

        return zstandard.ZstdDecompressor().stream_reader(io.BytesIO(compressed_data)).read()
    except ImportError:
        pass
    zstd_executable = shutil.which("zstd") or shutil.which("unzstd")
    if zstd_executable:
        return subprocess.run(
            [zstd_executable, "-dc"],
            input=compressed_data,
            capture_output=True,
            check=True,
        ).stdout

    library_name = ctypes.util.find_library("zstd") or "libzstd.so.1"
    zstd_library = ctypes.CDLL(library_name)
    zstd_library.ZSTD_createDStream.restype = ctypes.c_void_p
    zstd_library.ZSTD_initDStream.argtypes = [ctypes.c_void_p]
    zstd_library.ZSTD_initDStream.restype = ctypes.c_size_t
    zstd_library.ZSTD_decompressStream.argtypes = [
        ctypes.c_void_p,
        ctypes.POINTER(_ZstdOutputBuffer),
        ctypes.POINTER(_ZstdInputBuffer),
    ]
    zstd_library.ZSTD_decompressStream.restype = ctypes.c_size_t
    zstd_library.ZSTD_isError.argtypes = [ctypes.c_size_t]
    zstd_library.ZSTD_isError.restype = ctypes.c_uint
    zstd_library.ZSTD_freeDStream.argtypes = [ctypes.c_void_p]

    decompression_stream = zstd_library.ZSTD_createDStream()
    if not decompression_stream:
        raise RuntimeError("ZSTD_createDStream returned NULL")
    try:
        init_result = zstd_library.ZSTD_initDStream(decompression_stream)
        if zstd_library.ZSTD_isError(init_result):
            raise RuntimeError(f"ZSTD_initDStream error: {init_result}")
        source_buffer = ctypes.create_string_buffer(compressed_data, len(compressed_data))
        input_buffer = _ZstdInputBuffer(ctypes.addressof(source_buffer), len(compressed_data), 0)
        output_chunk = ctypes.create_string_buffer(65536)
        output_chunks: list[bytes] = []
        while True:
            previous_position = input_buffer.position
            output_buffer = _ZstdOutputBuffer(ctypes.addressof(output_chunk), len(output_chunk), 0)
            stream_result = zstd_library.ZSTD_decompressStream(
                decompression_stream,
                ctypes.byref(output_buffer),
                ctypes.byref(input_buffer),
            )
            if zstd_library.ZSTD_isError(stream_result):
                raise RuntimeError(f"ZSTD_decompressStream error: {stream_result}")
            if output_buffer.position:
                output_chunks.append(output_chunk.raw[: output_buffer.position])
            if input_buffer.position == input_buffer.size and stream_result == 0:
                break
            if input_buffer.position == previous_position and output_buffer.position == 0:
                raise RuntimeError("ZSTD_decompressStream incomplete or stalled frame")
        return b"".join(output_chunks)
    finally:
        zstd_library.ZSTD_freeDStream(decompression_stream)


def compress_zstd_bytes(raw_data: bytes, compression_level: int = 3) -> bytes:
    """Compress raw bytes to Zstandard via stdlib/zstandard, CLI zstd, or libzstd."""
    try:
        from compression import zstd as stdlib_zstd

        return stdlib_zstd.compress(raw_data, level=compression_level)
    except ImportError:
        pass
    try:
        import zstandard

        return zstandard.ZstdCompressor(level=compression_level).compress(raw_data)
    except ImportError:
        pass
    zstd_executable = shutil.which("zstd")
    if zstd_executable:
        return subprocess.run(
            [zstd_executable, f"-{compression_level}", "-c"],
            input=raw_data,
            capture_output=True,
            check=True,
        ).stdout

    library_name = ctypes.util.find_library("zstd") or "libzstd.so.1"
    zstd_library = ctypes.CDLL(library_name)
    zstd_library.ZSTD_compressBound.argtypes = [ctypes.c_size_t]
    zstd_library.ZSTD_compressBound.restype = ctypes.c_size_t
    zstd_library.ZSTD_compress.argtypes = [
        ctypes.c_void_p,
        ctypes.c_size_t,
        ctypes.c_void_p,
        ctypes.c_size_t,
        ctypes.c_int,
    ]
    zstd_library.ZSTD_compress.restype = ctypes.c_size_t
    zstd_library.ZSTD_isError.argtypes = [ctypes.c_size_t]
    zstd_library.ZSTD_isError.restype = ctypes.c_uint

    source_buffer = ctypes.create_string_buffer(raw_data, len(raw_data))
    bound_size = zstd_library.ZSTD_compressBound(len(raw_data))
    destination_buffer = ctypes.create_string_buffer(bound_size)
    compressed_size = zstd_library.ZSTD_compress(
        destination_buffer,
        bound_size,
        source_buffer,
        len(raw_data),
        compression_level,
    )
    if zstd_library.ZSTD_isError(compressed_size):
        raise RuntimeError(f"ZSTD_compress error: {compressed_size}")
    return destination_buffer.raw[:compressed_size]
```

### Leitura e Escrita de LZ4 Frame (Cascata Python → CLI → `liblz4.so.1`)

Segue a mesma cascata (`lz4.frame` → CLI `lz4` → `liblz4.so.1`), drenando toda a saída pendente e todos os frames concatenados até atingir `read_offset == len(compressed_data) and status_code == 0` e abortando em entradas vazias ou frames truncados/estagnados.

```python
import ctypes
import ctypes.util
import shutil
import subprocess


def decompress_lz4_bytes(compressed_data: bytes) -> bytes:
    """Decompress LZ4 frame bytes via lz4.frame, CLI lz4, or liblz4 streaming."""
    if not compressed_data:
        raise RuntimeError("empty LZ4 stream")
    try:
        import lz4.frame

        return lz4.frame.decompress(compressed_data)
    except ImportError:
        pass
    lz4_executable = shutil.which("lz4") or shutil.which("unlz4")
    if lz4_executable:
        return subprocess.run(
            [lz4_executable, "-dc"],
            input=compressed_data,
            capture_output=True,
            check=True,
        ).stdout

    library_name = ctypes.util.find_library("lz4") or "liblz4.so.1"
    lz4_library = ctypes.CDLL(library_name)
    lz4_library.LZ4F_createDecompressionContext.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_uint]
    lz4_library.LZ4F_createDecompressionContext.restype = ctypes.c_size_t
    lz4_library.LZ4F_freeDecompressionContext.argtypes = [ctypes.c_void_p]
    lz4_library.LZ4F_freeDecompressionContext.restype = ctypes.c_size_t
    lz4_library.LZ4F_decompress.argtypes = [
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_size_t),
        ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_size_t),
        ctypes.c_void_p,
    ]
    lz4_library.LZ4F_decompress.restype = ctypes.c_size_t
    lz4_library.LZ4F_isError.argtypes = [ctypes.c_size_t]
    lz4_library.LZ4F_isError.restype = ctypes.c_uint

    decompression_context = ctypes.c_void_p()
    status_code = lz4_library.LZ4F_createDecompressionContext(ctypes.byref(decompression_context), 100)
    if lz4_library.LZ4F_isError(status_code):
        raise RuntimeError(f"LZ4F_createDecompressionContext error: {status_code}")
    try:
        source_buffer = ctypes.create_string_buffer(compressed_data, len(compressed_data))
        output_chunk = ctypes.create_string_buffer(65536)
        read_offset = 0
        output_chunks: list[bytes] = []
        while True:
            remaining_input_size = ctypes.c_size_t(len(compressed_data) - read_offset)
            output_capacity = ctypes.c_size_t(len(output_chunk))
            status_code = lz4_library.LZ4F_decompress(
                decompression_context,
                output_chunk,
                ctypes.byref(output_capacity),
                ctypes.byref(source_buffer, read_offset),
                ctypes.byref(remaining_input_size),
                None,
            )
            if lz4_library.LZ4F_isError(status_code):
                raise RuntimeError(f"LZ4F_decompress error: {status_code}")
            if output_capacity.value:
                output_chunks.append(output_chunk.raw[: output_capacity.value])
            read_offset += remaining_input_size.value
            if read_offset == len(compressed_data) and status_code == 0:
                break
            if remaining_input_size.value == 0 and output_capacity.value == 0:
                raise RuntimeError("LZ4F_decompress incomplete or stalled frame")
        return b"".join(output_chunks)
    finally:
        lz4_library.LZ4F_freeDecompressionContext(decompression_context)


def compress_lz4_bytes(raw_data: bytes) -> bytes:
    """Compress raw bytes to an LZ4 frame via lz4.frame, CLI lz4, or liblz4."""
    try:
        import lz4.frame

        return lz4.frame.compress(raw_data)
    except ImportError:
        pass
    lz4_executable = shutil.which("lz4")
    if lz4_executable:
        return subprocess.run(
            [lz4_executable, "-c"],
            input=raw_data,
            capture_output=True,
            check=True,
        ).stdout

    library_name = ctypes.util.find_library("lz4") or "liblz4.so.1"
    lz4_library = ctypes.CDLL(library_name)
    lz4_library.LZ4F_compressFrameBound.argtypes = [ctypes.c_size_t, ctypes.c_void_p]
    lz4_library.LZ4F_compressFrameBound.restype = ctypes.c_size_t
    lz4_library.LZ4F_compressFrame.argtypes = [
        ctypes.c_void_p,
        ctypes.c_size_t,
        ctypes.c_void_p,
        ctypes.c_size_t,
        ctypes.c_void_p,
    ]
    lz4_library.LZ4F_compressFrame.restype = ctypes.c_size_t
    lz4_library.LZ4F_isError.argtypes = [ctypes.c_size_t]
    lz4_library.LZ4F_isError.restype = ctypes.c_uint

    source_buffer = ctypes.create_string_buffer(raw_data, len(raw_data))
    bound_size = lz4_library.LZ4F_compressFrameBound(len(raw_data), None)
    destination_buffer = ctypes.create_string_buffer(bound_size)
    compressed_size = lz4_library.LZ4F_compressFrame(
        destination_buffer,
        bound_size,
        source_buffer,
        len(raw_data),
        None,
    )
    if lz4_library.LZ4F_isError(compressed_size):
        raise RuntimeError(f"LZ4F_compressFrame error: {compressed_size}")
    return destination_buffer.raw[:compressed_size]
```

### Descompressão Unificada de Streams e Abertura da Família TAR

`decompress_stream_bytes()` detecta a camada de compressão pelos _magic bytes_ reais (recorrendo à extensão apenas para `.lzma` legado e `.br`, que não possuem assinatura fixa) — servindo tanto para arquivos únicos comprimidos (`.gz`, `.bz2`, `.xz`, `.lzma`, `.br`, `.zst`, `.lz4`) quanto como entrada para `open_tar_any()` abrir qualquer pacote `.tar` / `.tar.*`.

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
    lowercase_name = file_path.name.lower()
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
    if lowercase_name.endswith((".tar.lzma", ".tlz", ".lzma")):
        return lzma.decompress(raw_bytes, format=lzma.FORMAT_AUTO)
    if lowercase_name.endswith((".tar.br", ".br")):
        import brotli

        return brotli.decompress(raw_bytes)
    return raw_bytes


def open_tar_any(file_path: Path) -> tarfile.TarFile:
    """Open any supported TAR archive (plain or compressed) as a read-only TarFile."""
    tar_bytes = decompress_stream_bytes(file_path)
    return tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:")
```

## 3. Protocolo _Probe-First_ para Formatos e Bibliotecas Não-Stdlib

Nunca grave nem assuma listas negativas permanentes de formatos incompatíveis — o runtime evolui e pode ganhar pacotes, binários ou bibliotecas novas a qualquer momento. Ao encontrar um formato compactado diferente dos listados acima, execute uma sondagem em três camadas no ambiente vivo antes de concluir indisponibilidade na sessão atual:

1.  **Biblioteca Python:** tente localizar módulos nativos ou de terceiros pertinentes (`importlib.util.find_spec`).
2.  **Binários de sistema no `PATH`:** consulte utilitários CLI (`shutil.which`).
3.  **Bibliotecas compartilhadas (`.so`):** consulte `ctypes.util.find_library` para avaliar decodificação direta via FFI.

```python
import ctypes.util
import importlib.util
import shutil


def probe_format_support(
    python_modules: list[str],
    cli_executables: list[str],
    shared_libraries: list[str],
) -> dict[str, list[str]]:
    """Probe available Python modules, CLI tools, and shared libraries in the live sandbox."""
    return {
        "python": [
            module_name
            for module_name in python_modules
            if importlib.util.find_spec(module_name) is not None
        ],
        "cli": [
            executable_name
            for executable_name in cli_executables
            if shutil.which(executable_name) is not None
        ],
        "shared_libraries": [
            library_name
            for library_name in shared_libraries
            if ctypes.util.find_library(library_name) is not None
        ],
    }
```

Somente se as três camadas voltarem vazias na sessão atual, relate objetivamente o que foi sondado no ambiente e sugira o reenvio em um dos formatos validados (`.tar.xz`, `.tar.gz`, `.zip`, etc.).

## 4. Inspeção Limpa, Extração Segura, Symlinks e Fallback MIME

### Filtro de Ruído em Pacotes de Repositórios

Pacotes de repositórios frequentemente carregam `.git/`, `node_modules/`, `__pycache__/`, `.venv/` ou diretórios de build com centenas de objetos binários. Ao inspecionar, indexar ou buscar texto dentro de um pacote, filtre esses diretórios por padrão (salvo quando o usuário pedir explicitamente inspeção de histórico Git ou dependências).

```python
from pathlib import PurePosixPath

NOISE_DIRECTORY_NAMES = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    ".tox",
    ".mypy_cache",
    ".pytest_cache",
}


def is_noise_member(member_name: str) -> bool:
    """Return True if an archive member path lies under a common VCS, cache, or dependency folder."""
    path_segments = PurePosixPath(member_name.replace("\\", "/")).parts
    return any(segment in NOISE_DIRECTORY_NAMES for segment in path_segments)
```

### Extração Segura, Symlinks e Edição Cirúrgica

- **Inspeção sem extração desnecessária (preferencial):** para apenas ler, buscar ou auditar arquivos em `.zip` ou `.tar.*`, leia os membros diretamente em memória (`zip_archive.read` / `tar_archive.extractfile`) em vez de descompactar tudo no disco — mais rápido e imune a ruído de permissões e links.
- **Extração segura e cuidado com symlinks:** quando precisar extrair para um workspace temporário isolado, valide cada caminho contra _path traversal_ (`../` ou raiz absoluta) e use `extractall(destination_directory, filter="data")` no TAR; lembre-se de que `filter="data"` bloqueia ou altera symlinks que apontem para fora da árvore (comuns em repositórios de _dotfiles_), então, ao editar pacotes com symlinks legítimos, prefira reconstruir o TAR preservando `TarInfo` em memória ou copiando membros intocados direto do `TarFile` original.
- **Preservação cirúrgica:** ao alterar apenas parte de um pacote, preserve ordem das entradas, permissões (`mode`), finais de linha (`LF` vs. `CRLF`), symlinks e integridade byte a byte de todos os arquivos intocados — validando depois com `references/delivery-audit.md`.
- **Fallback automático para `.tar` cru na exportação:** quando o usuário solicitar entrega em `.tar` sem compressão e o exportador do ambiente rejeitar o tipo MIME (`application/octet-stream`), reempacote a mesma árvore exata em **`.tar.gz`**, **remova o `.tar` cru rejeitado** do diretório de saída para não poluir ou travar o exportador e informe a troca transparentemente no relato final.

## 5. Bundles Textuais Multi-Arquivo Concatenados

Além dos pacotes binários/estruturados de primeira classe, o usuário pode enviar (ou solicitar) **bundles textuais concatenados** — arquivos em texto puro (`.txt`, `.md`, `.xml` ou similares) que agregam múltiplos arquivos de um repositório usando cabeçalhos de caminho, separadores visuais ou tags delimitadoras voltados para leitura direta em janela de contexto.

- **Na leitura:** trate como coleção estruturada normal — detecte o padrão delimitador real no arquivo em disco, parseie silenciosamente os caminhos e conteúdos sem despejá-los no chat e reconstrua uma árvore temporária no workspace se precisar rodar análise ou gerar _diff_.
- **Na entrega:** mantenha `.zip` e a família `.tar.*` como cidadãos de primeira classe para ida e volta fiel (pois preservam permissões, binários, symlinks e finais de linha exatos), gerando bundle textual concatenado apenas quando o usuário pedir explicitamente esse tipo de saída.

## 6. Gotchas Específicos

- **Carregar arquivo gigante em RAM só para checar cabeçalho:** Chamar `read_bytes()[:16]` em pacotes de dezenas ou centenas de MB desperdiça memória; abra em modo binário e leia apenas `file_handle.read(16)`.
- **Acreditar no `Collection Metadata` sem checar o disco (ou após turnos de espera):** Ver a lista truncada de um `.zip` na conversa e assumir que o conteúdo não chegou — mesmo em turnos de análise/planejamento — quando o pacote completo já está gravado em `.` e `/mnt/data`.
- **Picotar inspeções e queimar o orçamento de ferramentas:** Abrir um `.zip` em 5–6 chamadas Python separadas para ler um arquivo por vez costuma esgotar o limite de ferramentas antes da edição e auditoria; consolide sondagem + leituras seletivas em 1–2 chamadas.
- **Gravar ZIP com nomes não-ASCII via Info-ZIP (`zip`):** O binário `zip` do sistema pode gravar `flag_bits = 0x0` em nomes acentuados mesmo sob `LC_ALL=C.UTF-8`, corrompendo nomes na extração multiplataforma; prefira `zipfile`, `bsdtar -a` ou `7z -mcu=on` para escrita.
- **Encerrar streaming Zstd/LZ4 cedo demais ou aceitar frame truncado:** Parar o loop só porque toda a entrada foi lida pode truncar saída ainda retida no buffer interno (acima de 64 KB) ou deixar passar frames incompletos sem erro; drene até atingir fim da entrada com retorno `0` e aborte se não houver progresso.
- **Esquecer o `.tar` rejeitado no diretório de saída:** Após converter `.tar` → `.tar.gz` por bloqueio MIME, apague o `.tar` cru antes de encerrar o turno para não disparar nova falha de exportação.
- **Confiar apenas na extensão do arquivo ou varrer `.git/` sem filtro:** Inspecione _magic bytes_ primeiro e ignore diretórios de ruído (`.git/`, `node_modules/`, `__pycache__`) ao explorar pacotes de repositórios.
- **Alterar permissões, symlinks ou quebras de linha de arquivos intocados:** Reescrever um pacote trocando `CRLF ↔ LF` ou perdendo links gera ruído no `git diff` do usuário; valide sempre o artefato final com `references/delivery-audit.md`.
