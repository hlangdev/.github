# H Programming Language

Home of the **H** (`.hln`) programming language, compiler, official libraries, and ecosystem tooling.

Website: [h-lang.dev](https://h-lang.dev)

## Overview

H is a statically typed, ahead-of-time compiled programming language with Ruby-inspired syntax, compile-time `nil` safety, and selectable memory management.

- **Compilation backends:** Native LLVM codegen (`-O0` through `-O3`) and C emission (`--backend c`), plus native `Simd[T, N]` support and C, C++, and V interop (`--emit-c-header`, `--symbol-prefix`, `hl-bindgen-cpp`, `hl-bindgen-v`).
- **Memory tiers:** Default stop-the-world mark-and-sweep garbage collector for application code, with opt-in `@[nogc]` functions, scoped arenas (`with_arena`), `--no-gc` binaries/libraries, and `--freestanding` builds for kernels, bootloaders, and embedded targets.
- **Included toolchain:** Self-hosted compiler (`hlc`), formatter (`hlfmt`), language server (`hl-lsp`), package manager (`hlpkg`), project scaffold (`hlproj`), static checker (`hlcheck`), and script runner (`hlrun`).
- **Target platforms:** Linux (`x86_64`, `aarch64`), Windows (`x86_64` MSVC), macOS (`arm64`), and FreeBSD (`x86_64`).

## Repositories

| Repository | License | Description |
| :--- | :--- | :--- |
| [h-lang](https://github.com/hlangdev/h-lang) | Apache-2.0 | Self-hosted H compiler (`hlc`), runtime, standard library, specification, and CLI toolchain |
| [hllibs](https://github.com/hlangdev/hllibs) | Apache-2.0 | Official library collection for graphics, desktop UI, windowing, audio, networking, cryptography, compression, data formats, concurrency, and tensor math |
| [hlgpu](https://github.com/hlangdev/hlgpu) | BSD-3-Clause | Vulkan GPU compute runtime and pure-H SPIR-V kernel builder for Linux, FreeBSD, and Windows |
| [hl-zip](https://github.com/hlangdev/hl-zip) | MIT | Lossless parallel compression library and CLI (`hlz`) in H using reversible pre-filters, multi-level LZ77, and 4-way interleaved tANS |
| [hl-zbench](https://github.com/hlangdev/hl-zbench) | MIT-CMU | Compression and tensor benchmark library and CLI in H for `hl-zip` round-trips, quantization/matmul sweeps, and external compressor comparisons |
| [hbench](https://github.com/hlangdev/hbench) | BSD-3-Clause | Cross-language synthetic benchmark suite comparing H against C, Zig, Rust, D, V, Go, C#, and Alien with deterministic parity checks, steady-state timing, and a native Levenshtein distance GUI |
| [hlinfer](https://github.com/hlangdev/hlinfer) | BSD-3-Clause | Standalone local LLM runner and Hugging Face `.safetensors` CPU inference tool written in H (Linux `x86_64`) |
| [doom-h](https://github.com/hlangdev/doom-h) | PolyForm Noncommercial 1.0.0 | Clean-room 2.5D WAD/BSP first-person engine written in H |
| [homebrew-hlang](https://github.com/hlangdev/homebrew-hlang) | Apache-2.0 | Homebrew tap for installing H and companion tools on Linux and macOS |

## Installing H

### Homebrew (Linux & macOS)

```sh
brew install hlangdev/hlang/h-lang
```

### Shell installer (Linux, macOS, FreeBSD)

```sh
curl -fsSL https://h-lang.dev/install.sh | sh
```

### PowerShell installer (Windows `x86_64`)

```powershell
irm https://h-lang.dev/install.ps1 | iex
```

Prebuilt release archives and bootstrap build-from-source instructions are available on [GitHub Releases](https://github.com/hlangdev/h-lang/releases) and in [h-lang](https://github.com/hlangdev/h-lang).

## Documentation & Links

- **Website & Guides:** [h-lang.dev](https://h-lang.dev)
- **Language Specification:** [SPEC.md](https://github.com/hlangdev/h-lang/blob/main/SPEC.md)
- **Language Wiki:** [h-lang/wiki](https://github.com/hlangdev/h-lang/tree/main/wiki)
- **Library Reference:** [h-lang.dev/hllib](https://h-lang.dev/hllib/) and [hllibs/wiki](https://github.com/hlangdev/hllibs/wiki)
- **Security Policy:** [SECURITY.md](https://github.com/hlangdev/h-lang/blob/main/SECURITY.md)
- **Contributing:** [CONTRIBUTING.md](https://github.com/hlangdev/h-lang/blob/main/CONTRIBUTING.md)

## Licensing

The core language, compiler, runtime, standard library (`h-lang`), and official library collection (`hllibs`) are licensed under **Apache License 2.0** (OSI-permissive). Individual ecosystem repositories carry their own `LICENSE` files as listed in the table above.
