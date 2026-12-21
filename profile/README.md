<p align="center">
  <img src="https://raw.githubusercontent.com/hlangdev/h-lang/main/logo.png" alt="H logo" width="96">
</p>

<h1 align="center">H Programming Language</h1>

<p align="center">
  A statically typed, ahead-of-time compiled language (<code>.hln</code>) for application and systems work.
</p>

<p align="center">
  <a href="https://github.com/hlangdev/h-lang/releases/tag/v0.5.1"><img alt="Latest release: v0.5.1" src="https://img.shields.io/badge/Release-v0.5.1-c91843.svg"></a>
  <a href="https://github.com/hlangdev/h-lang/blob/main/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/License-Apache_2.0-blue.svg"></a>
  <a href="https://h-lang.dev"><img alt="Website: h-lang.dev" src="https://img.shields.io/badge/Website-h--lang.dev-c91843.svg"></a>
  <a href="https://github.com/hlangdev/h-lang/blob/main/SPEC.md"><img alt="Spec: frozen at 0.5.0" src="https://img.shields.io/badge/Spec-Frozen_at_0.5.0-555555.svg"></a>
</p>

<p align="center">
  <img alt="OS: Linux" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-linux.svg">
  <img alt="OS: Windows" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-windows.svg">
  <img alt="OS: macOS" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-macos.svg">
  <img alt="OS: FreeBSD" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-freebsd.svg">
</p>

## What H is

H uses Ruby-style block syntax and compiles ahead of time to native code through LLVM or C (`--backend c`). Programs can stay on the default garbage collector or drop down per function or per target when manual memory control is needed.

- **Unambiguous casing:** Type names start with `[A-Z]`, and functions, variables, constants, and fields start with `[a-z_]`.
- **Compile-time `nil` safety:** Types are non-nullable unless written with `?`. Flow narrowing verifies checks before use.
- **Selectable memory tiers:** Default stop-the-world collector (`runtime/hl_gc.hln`), opt-in `@[nogc]` functions, lexical `with_arena` regions, `--no-gc` targets, and zero-libc `--freestanding` builds.
- **Native interop:** Direct `extern "C"` calls, `Simd[T, N]` vectors on LLVM, C11 header emission (`--emit-c-header`), and binding generators for C++ and V.

```ruby
struct Vec2
  x: F64
  y: F64

  @[nogc]
  def +(other: Vec2) -> Vec2
    Vec2.new(@x + other.x, @y + other.y)
  end

  @[nogc]
  def dot(other: Vec2) -> F64
    @x * other.x + @y * other.y
  end
end

def find_name(id: I32) -> String?
  if id == 1
    return "origin"
  end
  nil
end

def main() -> I32
  p = Vec2.new(3.0, 4.0) + Vec2.new(1.0, -1.0)
  name = find_name(1) ?? "unnamed"

  sum = 0
  for i in 1..=5
    sum += i
  end

  with_arena(256) do |arena|
    buf = arena.alloc_slice[I64](4)
    buf[0] = sum
    puts("#{name}: (#{p.x}, #{p.y}) dot=#{p.dot(p)} buf0=#{buf[0]}")
  end
  0
end
```

Run with `hlc run sample.hln` to print `origin: (4, 3) dot=25 buf0=15`.

## Toolchain & Core Repositories

Installing `h-lang` provides nine binaries: `hlc` (compiler, test runner, MCP server, and certificate tool), `hlfmt` (formatter), `hl-lsp` (language server), `hlproj` (projectional AST editor), `hlpkg` (package manager), `hl-bindgen-cpp`, `hl-bindgen-v`, `hlcheck` (file hygiene checker), and `hlrun` (directory and `tasks.json` runner).

| Repository | License | Latest | Description |
| :--- | :--- | :--- | :--- |
| [h-lang](https://github.com/hlangdev/h-lang) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/h-lang/blob/main/LICENSE) | [`v0.5.1`](https://github.com/hlangdev/h-lang/releases/tag/v0.5.1) | Self-hosted H compiler (`hlc`), GC runtime, 45-module `std/`, specification, and CLI toolchain |
| [hllibs](https://github.com/hlangdev/hllibs) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/hllibs/blob/main/LICENSE) | [`v0.5.1`](https://github.com/hlangdev/hllibs/releases/tag/v0.5.1) | 31 official packages covering windowing, graphics, GPU compute, GUI, TUI, math, physics, ECS, audio, input, event loop, web, WebSockets, Redis, SQLite, `@[nogc]` I/O, crypto (including ML-KEM and ML-DSA), compression, wire and text formats, concurrency, CLI, dates, and tensor inference (`hlgpu` is BSD-3-Clause) |
| [hlgpu](https://github.com/hlangdev/hlgpu) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hlgpu/blob/main/LICENSE) | [`v0.1.0`](https://github.com/hlangdev/hlgpu/releases/tag/v0.1.0) | Dynamic Vulkan 1.1+ compute runtime and SPIR-V 1.3 kernel builder (`libvulkan`, MoltenVK, `vulkan-1.dll`) |
| [hl-zip](https://github.com/hlangdev/hl-zip) | [![MIT](https://img.shields.io/badge/MIT-yellow.svg)](https://github.com/hlangdev/hl-zip/blob/main/LICENSE) | [`v0.1.0`](https://github.com/hlangdev/hl-zip/releases/tag/v0.1.0) | Parallel lossless compression library and `hlz` CLI (`HLZ1` container, pre-filters, LZ77, 4-way tANS) |
| [hl-zbench](https://github.com/hlangdev/hl-zbench) | [![MIT](https://img.shields.io/badge/MIT-yellow.svg)](https://github.com/hlangdev/hl-zbench/blob/main/LICENSE) | [`v0.1.0`](https://github.com/hlangdev/hl-zbench/releases/tag/v0.1.0) | Compression and tensor benchmark library and CLI for `hl-zip` and `hltensor` |
| [hbench](https://github.com/hlangdev/hbench) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hbench/blob/main/LICENSE) | [`v0.4.0`](https://github.com/hlangdev/hbench/releases/tag/v0.4.0) | 20-workload cross-language benchmark suite with parity checks, `hlbench` CLI, and `hlbench-gui` |
| [hlinfer](https://github.com/hlangdev/hlinfer) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hlinfer/blob/main/LICENSE) | [`v0.1.0`](https://github.com/hlangdev/hlinfer/releases/tag/v0.1.0) | Standalone CPU LLM runner and Hugging Face `.safetensors` inference CLI (Linux `x86_64`) |
| [hlsand](https://github.com/hlangdev/hlsand) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hlsand/blob/main/LICENSE) | [`v0.1.0`](https://github.com/hlangdev/hlsand/releases/tag/v0.1.0) | Multi-threaded falling-sand and thermodynamics sandbox with `@[nogc]` simulation loops (Linux and FreeBSD `x86_64`) |
| [homebrew-hlang](https://github.com/hlangdev/homebrew-hlang) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/homebrew-hlang/blob/main/LICENSE) | - | Homebrew tap for installing H and companion tools on Linux and macOS |

`hlgpu`, `hl-zip`, and `hl-zbench` are published both as standalone repositories and as packages inside `hllibs`.

## Quick Install

**Linux (`x86_64`, `aarch64`), macOS (`arm64`), FreeBSD (`x86_64`):**

```sh
curl -fsSL https://h-lang.dev/install.sh | sh
```

**Windows (`x86_64`):**

```powershell
irm https://h-lang.dev/install.ps1 | iex
```

Linking on Windows requires Visual Studio Build Tools or MinGW-w64 (`--linker gnu`).

**Homebrew (Linux and macOS):**

```sh
brew install hlangdev/hlang/h-lang
```

**Build from source** (requires GCC or Clang, and optionally LLVM 19+; pass `NO_LLVM=1 ./scripts/bootstrap.sh` to build with the C backend only):

```sh
git clone https://github.com/hlangdev/h-lang.git
cd h-lang
make bootstrap
./scripts/install.sh
```

Release archives and `SHA256SUMS.txt` are published on [GitHub Releases](https://github.com/hlangdev/h-lang/releases).

## Status & Language Stability

- **Frozen specification:** Features, syntax, and grammar are frozen at `0.5.0`. Ongoing compiler releases focus on bug fixes, runtime stability, and tooling.
- **Self-hosted compiler:** `hlc`, the GC runtime (`runtime/hl_gc.hln`), the 45-module standard library, and the bundled tools are written in H. Cold-start builds bootstrap from C11 snapshots (`bootstrap/hlc_seed.c` and `bootstrap/hlc_seed_nollvm.c`).
- **Backends:** LLVM (`LLVM 19+`, developed on LLVM 23) is the default when enabled. `--backend c` targets the C11 bootstrap subset and rejects unsupported constructs with explicit diagnostics.
- **Supported targets:** Prebuilt archives cover Linux (`x86_64`, `aarch64`), Windows (`x86_64` MSVC), macOS (`arm64`), and FreeBSD (`x86_64`). Cross-target object emission also supports `armv7a-linux-gnueabihf`, `arm-none-eabi`, `i686-linux-gnu`, `i686-pc-windows-msvc`, and `aarch64-pc-windows-msvc` (native ARM32 and Windows ARM64 runtimes are not CI-tested).
- **Tooling integrations:** `hlc --mcp` runs a stdio JSON-RPC server for diagnostics, ABI layout inspection, IR/header emission, and builds (`--mcp-root` confines filesystem access, and `--mcp-allow-exec` gates test execution). `--emit-cert` and `hlc verify-cert` generate and check SHA-256 / Ed25519 certificates for frontend checks, `@[nogc]` freedom, `with_arena` non-escape, and target C-ABI layouts (not backend machine-code generation).

## Links

- **Website:** [h-lang.dev](https://h-lang.dev)
- **Documentation & Wiki:** [h-lang.dev/wiki](https://h-lang.dev/wiki/) · [h-lang/wiki](https://github.com/hlangdev/h-lang/tree/main/wiki)
- **Language Specification:** [SPEC.md](https://github.com/hlangdev/h-lang/blob/main/SPEC.md)
- **Library Catalog & Guides:** [h-lang.dev/hllib](https://h-lang.dev/hllib/) · [hllibs/wiki](https://github.com/hlangdev/hllibs/tree/main/wiki)
- **Releases & Changelog:** [GitHub Releases](https://github.com/hlangdev/h-lang/releases) · [CHANGELOG.md](https://github.com/hlangdev/h-lang/blob/main/CHANGELOG.md)
- **Benchmarks:** [BENCHMARKS.md](https://github.com/hlangdev/h-lang/blob/main/BENCHMARKS.md) · [hlangdev/hbench](https://github.com/hlangdev/hbench)
- **Contributing & Security:** [CONTRIBUTING.md](https://github.com/hlangdev/h-lang/blob/main/CONTRIBUTING.md) · [SECURITY.md](https://github.com/hlangdev/h-lang/blob/main/SECURITY.md) · [CODE_OF_CONDUCT.md](https://github.com/hlangdev/h-lang/blob/main/CODE_OF_CONDUCT.md)

## License

`h-lang` and `hllibs` are licensed under **Apache-2.0** (contributions follow Apache License 2.0 Section 5). The ecosystem repositories listed in the table above carry their own OSI-permissive `LICENSE` files.

Platform badges indicate OS target compatibility. H is an independent open-source project; see [NOTICE](https://github.com/hlangdev/h-lang/blob/main/NOTICE) and [THIRD_PARTY_NOTICES.txt](https://github.com/hlangdev/h-lang/blob/main/THIRD_PARTY_NOTICES.txt) for trademark and third-party notices.
