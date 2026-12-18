# H Programming Language

Home of the **H** (`.hln`) programming language, compiler, libraries, and companion tooling.

Website: [h-lang.dev](https://h-lang.dev)

H is a compiled language with Ruby-inspired syntax, compile-time `nil` safety, and selectable memory management. Programs compile ahead of time through LLVM (or C with `--backend c`) and can mix garbage-collected code with `@[nogc]` functions, scoped arenas, `--no-gc`, and `--freestanding` builds.

## Repositories

| Repository | License | Description |
| --- | --- | --- |
| [h-lang](https://github.com/hlangdev/h-lang) | Apache-2.0 | Self-hosted H compiler (`hlc`), runtime, standard library, and developer tools |
| [hllibs](https://github.com/hlangdev/hllibs) | Apache-2.0 / BSD-3-Clause | Official library collection for graphics, desktop UI, GPU compute, networking, cryptography, compression, data formats, concurrency, and tensor math |
| [hbench](https://github.com/hlangdev/hbench) | BSD-3-Clause | Cross-language synthetic benchmark suite comparing H against other compiled languages with deterministic output checks |
| [hlinfer](https://github.com/hlangdev/hlinfer) | BSD-3-Clause | Standalone local LLM runner and Hugging Face `.safetensors` CPU inference tool written in H (Linux `x86_64`) |
| [homebrew-hlang](https://github.com/hlangdev/homebrew-hlang) | Apache-2.0 | Homebrew tap for installing H and companion tools on Linux and macOS |

## Installing H

Install via Homebrew on Linux or macOS:

```sh
brew install hlangdev/hlang/h-lang
```

Prebuilt release archives and bootstrap build instructions for Linux, macOS, Windows, and FreeBSD are available on [h-lang.dev](https://h-lang.dev) and in the [h-lang](https://github.com/hlangdev/h-lang) repository.
