<p align="center">
  <a href="https://h-lang.dev">
    <img src="./banner.png" alt="The H Project — H and HV (H Vigil)" width="100%">
  </a>
</p>

<p align="center">
  <strong>H</strong> (<code>.hln</code>) is a statically typed, ahead-of-time compiled language for application and systems work. <strong>HV ("H Vigil")</strong> (<code>.hlv</code>) is its security-hardened systems dialect.
</p>

<p align="center">
  <a href="https://github.com/hlangdev/h-lang/blob/main/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/License-Apache_2.0-blue.svg"></a>
  <a href="https://h-lang.dev"><img alt="Website: h-lang.dev" src="https://img.shields.io/badge/Website-h--lang.dev-ea4335.svg"></a>
  <img alt="Repo views" src="https://raw.githubusercontent.com/hlangdev/.github/main/badges/views-hlangdev.svg">
</p>

<p align="center">
  <img alt="OS: Linux" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-linux.svg">
  <img alt="OS: Windows" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-windows.svg">
  <img alt="OS: macOS" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-macos.svg">
  <img alt="OS: FreeBSD" src="https://raw.githubusercontent.com/hlangdev/h-lang/main/assets/badges/os-freebsd.svg">
</p>

<p align="center">
  Serious contributors and contributions are welcome — see each repository's <code>CONTRIBUTING.md</code> or reach out at <a href="mailto:hlnproject@proton.me">hlnproject@proton.me</a>.
</p>

## What H is

H uses Ruby-style block syntax and compiles to native code through LLVM or C (`--backend c`). You can stick with the default garbage collector, or opt out per function or per target when you want manual memory control.

- **Case rules:** Types start with `[A-Z]`. Functions, variables, constants, and fields start with `[a-z_]`.
- **Compile-time `nil` safety:** Values cannot be `nil` unless typed with `?`. The compiler checks narrowing before use.
- **Flexible memory:** Default stop-the-world GC (`runtime/hl_gc.hln`), opt-in `@[nogc]` functions, lexical `with_arena` regions, `--no-gc` builds, and zero-libc `--freestanding` targets.
- **Native interop:** Direct `extern "C"` calls, `Simd[T, N]` vectors on LLVM, C11 header output (`--emit-c-header`), and binding generators for C++ and V.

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

Run `hlc run sample.hln` to print `origin: (4, 3) dot=25 buf0=15`.

## What HV ("H Vigil") is

[HV ("H Vigil")](https://github.com/hlangdev/hv-lang) (`.hlv`) is a security-focused systems dialect of H. Its self-hosted compiler (`hvc`, written in H) splits each program into a supervising Broker and a sandboxed Target process.

- **OS sandboxing:** App code and C FFI run in a restricted Target process (`seccomp-bpf` + Landlock on Linux, Capsicum on FreeBSD, Seatbelt on macOS, Restricted Token + Job Object + Win32k lockdown on Windows). An `@[nogc]` Broker handles privileged work over IPC and shared memory.
- **Provenance tracking:** `hvc` tracks input trust levels and branch leakage (`pc_bits`, `res_bits`), and rejects unannotated `extern "C"` calls unless marked `@[opaque]` or explicitly opted in.
- **Scoped intents:** `with_intent` blocks limit allowed paths and hosts, stage filesystem writes copy-on-write with entropy-delta checks, and record events in a 64-byte Causal Ledger.
- **Verified policy bytecode:** `meta` handlers compile to loop-free 32-bit bytecode (`.rodata.hv_bc`) checked in linear time at startup, alongside `.note.hv` build metadata.

## Toolchain & Repositories

Installing `h-lang` gives you nine tools: `hlc` (compiler, test runner, MCP server, and cert tool), `hlfmt`, `hl-lsp`, `hlproj`, `hlpkg`, `hl-bindgen-cpp`, `hl-bindgen-v`, `hlcheck`, and `hlrun`. Installing `hv-lang` adds `hvc` for `.hlv` files.

| Repository | License | Description |
| :--- | :--- | :--- |
| [h-lang](https://github.com/hlangdev/h-lang) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/h-lang/blob/main/LICENSE) | Self-hosted H compiler (`hlc`), GC runtime, `std/`, spec, and CLI tools |
| [hv-lang](https://github.com/hlangdev/hv-lang) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/hv-lang/blob/main/LICENSE) | Security-focused systems dialect (`.hlv`) with `hvc`, Broker/Target sandboxing, and policy bytecode |
| [hllibs](https://github.com/hlangdev/hllibs) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/hllibs/blob/main/LICENSE) | Standard companion packages for windowing, graphics, GPU compute, GUI, audio, crypto, compression, SQLite, web, and tensor inference (`hlgpu` is BSD-3-Clause) |
| [hlgpu](https://github.com/hlangdev/hlgpu) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hlgpu/blob/main/LICENSE) | Dynamic Vulkan 1.1+ compute runtime and SPIR-V 1.3 kernel builder |
| [hl_zip](https://github.com/hlangdev/hllibs/tree/main/hl_zip) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/hllibs/blob/main/LICENSE) | Lossless compression library and `hlz` CLI (parallel `HLZ1`, plus `LZ4` and `Zstd`) inside `hllibs` |
| [hl-zbench](https://github.com/hlangdev/hl-zbench) | [![MIT](https://img.shields.io/badge/MIT-yellow.svg)](https://github.com/hlangdev/hl-zbench/blob/main/LICENSE) | Compression and tensor benchmark suite for `hl_zip` and `hltensor` |
| [hlav](https://github.com/hlangdev/hlav) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/hlav/blob/main/LICENSE) | Audio format (`.hlav`), freestanding codec library (`libhlav`), and native conversion CLI in H |
| [hlnnt](https://github.com/hlangdev/hlnnt) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hlnnt/blob/main/LICENSE) | Neural Network of Transformers (NNT) implementation in H with optional Vulkan compute via `hlgpu` |
| [hbench](https://github.com/hlangdev/hbench) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hbench/blob/main/LICENSE) | Cross-language benchmark suite with parity checks, `hlbench`, and `hlbench-gui` |
| [hlgrep](https://github.com/hlangdev/hlgrep) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/hlgrep/blob/main/LICENSE) | Ripgrep-compatible search tool in pure H (`--no-gc`) with SIMD scanning and an NFA regex engine |
| [shade](https://github.com/hlangdev/shade) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/shade/blob/main/LICENSE) | Fast native terminal emulator written in H for Wayland and X11 on Linux and FreeBSD |
| [hlinfer](https://github.com/hlangdev/hlinfer) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hlinfer/blob/main/LICENSE) | Local LLM runner, OpenAI/Codex API server, and coding agent for `.safetensors` models (CPU and Vulkan GPU) |
| [hlsand](https://github.com/hlangdev/hlsand) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hlsand/blob/main/LICENSE) | Multi-threaded falling-sand and thermodynamics sandbox (`@[nogc]`, Linux and FreeBSD `x86_64`) |
| [redoubt](https://github.com/hlangdev/redoubt) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/redoubt/blob/main/LICENSE) | 2.5D WAD/BSP first-person engine in H with a 32-bit software renderer and cross-platform windowing/audio |
| [Osmium-Engine](https://github.com/hlangdev/Osmium-Engine) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/Osmium-Engine/blob/main/LICENSE) | 2D/3D game engine in H and HV with Vulkan and D3D11 2D rendering, physics, audio, and a scene editor |
| [Verglas](https://github.com/hlangdev/Verglas) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/Verglas/blob/main/LICENSE) | Temporal upscaling, frame generation, and hybrid ray tracing in H, V, HV, and Corbel IR (`.cbir`) |
| [corbel](https://github.com/hlangdev/corbel) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/corbel/blob/main/LICENSE) | Graphics and compute API in `@[nogc]` H with a verified shader IR, software rasterizer, and Linux `amdgpu` backend |
| [hylos](https://github.com/hlangdev/hylos) | [![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-green.svg)](https://github.com/hlangdev/hylos/blob/main/LICENSE) | Fast-install FreeBSD 15.2 desktop OS with freestanding H kernel modules, UEFI boot manager, OpenZFS installer, and XFCE |
| [homebrew-hlang](https://github.com/hlangdev/homebrew-hlang) | [![Apache-2.0](https://img.shields.io/badge/Apache--2.0-blue.svg)](https://github.com/hlangdev/homebrew-hlang/blob/main/LICENSE) | Homebrew tap for H and companion tools on Linux and macOS |

`hlgpu` and `hl-zbench` exist both as standalone repos and as packages inside `hllibs` (`hllibs/hlgpu` is BSD-3-Clause; `hllibs/hl_zbench` is Apache-2.0, while standalone `hl-zbench` is MIT). The standalone `hlgpu` and `hl-zbench` repos lag behind the `hllibs` packages.

## Quick Install

**Linux (`x86_64`, `aarch64`), macOS (`arm64`), FreeBSD (`x86_64`):**

```sh
curl -fsSL https://h-lang.dev/install.sh | sh
```

**Windows (`x86_64`) via WinGet:**

```powershell
winget install buntatoes.h-lang
```

Linking on Windows needs Visual Studio Build Tools or MinGW-w64 (`--linker gnu`).

**Ubuntu PPA (`x86_64`):**

```sh
sudo add-apt-repository ppa:hlanguage/ppa
sudo apt update
sudo apt install h-lang
```

**Homebrew (Linux and macOS):**

```sh
brew install hlangdev/hlang/h-lang
```

**Build from source** (needs GCC or Clang, and optionally LLVM 15+; pass `NO_LLVM=1 ./scripts/bootstrap.sh` for the C backend only):

```sh
git clone https://github.com/hlangdev/h-lang.git
cd h-lang
make bootstrap
./scripts/install.sh
```

Release archives and `SHA256SUMS.txt` are on [GitHub Releases](https://github.com/hlangdev/h-lang/releases). For **HV ("H Vigil")** (`hvc`), see [hv-lang](https://github.com/hlangdev/hv-lang#install).

## Status

- **Frozen syntax:** H's syntax and grammar are frozen. Compiler releases focus on bug fixes, runtime stability, and tooling.
- **Self-hosted:** `hlc`, the GC runtime (`runtime/hl_gc.hln`), `std/`, and the bundled tools are written in H. Cold builds bootstrap from compressed C11 seeds (`bootstrap/hlc_seed.c.gz`, `bootstrap/hlc_seed_nollvm.c.gz`).
- **Backends:** LLVM (`15+`, developed on 22–23) is the default when enabled. `--backend c` covers the C11 bootstrap subset and reports unsupported constructs directly.
- **Targets:** Prebuilt archives ship for Linux (`x86_64`, `aarch64`), Windows (`x86_64` MSVC), macOS (`arm64`), and FreeBSD (`x86_64`). Cross-target output also covers freestanding WebAssembly (`wasm32-unknown-unknown`, linked via `wasm-ld`) plus `armv7a-linux-gnueabihf`, `arm-none-eabi`, `i686-linux-gnu`, `i686-pc-windows-msvc`, and `aarch64-pc-windows-msvc` (native ARM32 and Windows ARM64 runtimes are not CI-tested).
- **MCP and certificates:** `hlc --mcp` serves diagnostics, layout queries, IR/header output, and builds over stdio JSON-RPC (`--mcp-root` restricts file access; `--mcp-allow-exec` gates running tests). `--emit-cert` and `hlc verify-cert` cover frontend checks, `@[nogc]` freedom, `with_arena` non-escape, and C-ABI layouts (not backend codegen).
- **HV:** `hvc` is self-hosted in H (LLVM default, `--backend=c11` supported) on Linux, FreeBSD, macOS, and Windows. See [hv-lang Releases](https://github.com/hlangdev/hv-lang/releases) and [CHANGELOG.md](https://github.com/hlangdev/hv-lang/blob/main/CHANGELOG.md).

## Links

- **Website:** [h-lang.dev](https://h-lang.dev)
- **Docs & Wiki:** [h-lang.dev/wiki](https://h-lang.dev/wiki/) · [h-lang/wiki](https://github.com/hlangdev/h-lang/tree/main/wiki)
- **Specs:** [H SPEC.md](https://github.com/hlangdev/h-lang/blob/main/SPEC.md) · [HV SPEC.md](https://github.com/hlangdev/hv-lang/blob/main/SPEC.md)
- **HV:** [hlangdev/hv-lang](https://github.com/hlangdev/hv-lang) · [CHANGELOG.md](https://github.com/hlangdev/hv-lang/blob/main/CHANGELOG.md)
- **Packages:** [h-lang.dev/hllib](https://h-lang.dev/hllib/) · [hllibs/wiki](https://github.com/hlangdev/hllibs/tree/main/wiki)
- **Releases:** [GitHub Releases](https://github.com/hlangdev/h-lang/releases) · [CHANGELOG.md](https://github.com/hlangdev/h-lang/blob/main/CHANGELOG.md)
- **Benchmarks:** [BENCHMARKS.md](https://github.com/hlangdev/h-lang/blob/main/BENCHMARKS.md) · [hlangdev/hbench](https://github.com/hlangdev/hbench)
- **Contributing:** [CONTRIBUTING.md](https://github.com/hlangdev/h-lang/blob/main/CONTRIBUTING.md) · [SECURITY.md](https://github.com/hlangdev/h-lang/blob/main/SECURITY.md) · [TRADEMARKS.md](https://github.com/hlangdev/h-lang/blob/main/TRADEMARKS.md) · [CODE_OF_CONDUCT.md](https://github.com/hlangdev/h-lang/blob/main/CODE_OF_CONDUCT.md)
- **Guides for agents:** [agent-quickstart.md](https://h-lang.dev/agent-quickstart.md) · [H AGENTS.md](https://github.com/hlangdev/h-lang/blob/main/AGENTS.md) · [HV AGENTS.md](https://github.com/hlangdev/hv-lang/blob/main/AGENTS.md) · [hbench AGENTS.md](https://github.com/hlangdev/hbench/blob/main/AGENTS.md)

## License

`h-lang`, `hv-lang`, and `hllibs` are **Apache-2.0** (contributions follow Section 5). The other repos above carry their own permissive `LICENSE` files.

Platform badges show OS target support. H and HV are independent open-source projects; see [h-lang NOTICE](https://github.com/hlangdev/h-lang/blob/main/NOTICE), [hv-lang NOTICE](https://github.com/hlangdev/hv-lang/blob/main/NOTICE), and [THIRD_PARTY_NOTICES.txt](https://github.com/hlangdev/h-lang/blob/main/THIRD_PARTY_NOTICES.txt).
