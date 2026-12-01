# Cartucho — Codecs Avançados via Cascata e FFI (`Zstd` e `LZ4`)

Especialização modular da `artifact-workbench` para leitura e escrita determinística de Zstandard (`.zst`, `.tar.zst`/`.tzst`) e LZ4 Frame (`.lz4`, `.tar.lz4`) usando cascata módulo Python → CLI → biblioteca compartilhada do sistema (`libzstd.so.1` / `liblz4.so.1` via `ctypes`). Complementa `references/archive-core.md` (onde vive `decompress_stream_bytes()` e `open_tar_any()`).

## 1. Streaming Determinístico via Cascata (Python → CLI → `ctypes`)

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

## 2. Gotchas Específicos de Codecs

- **Encerrar streaming Zstd/LZ4 cedo demais ou aceitar frame truncado:** Parar o loop só porque toda a entrada foi lida pode truncar saída ainda retida no buffer interno (acima de 64 KB) ou deixar passar frames incompletos sem erro; drene até atingir fim da entrada com retorno `0` e aborte se não houver progresso.
