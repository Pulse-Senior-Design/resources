# Pulse attribution and license register

Checked: November 9, 2026. This register supports `Ethics_Statement.md`.

Pulse software uses the proprietary course license in `../monorepo/LICENSE`. It does not replace third-party rights.
The separate pitch template uses Jacob Cohen's 2025 MIT license. The landing repository has no project license file.
This register does not grant new rights in either repository.

## Scope and evidence

The table lists every external entry in the Rust and website lockfiles, all Java catalog entries, and direct Bazel modules.
The Java catalog includes unused framework choices. A catalog entry does not prove that the Hub links that library.
The Hub build uses Protobuf and sqlite-jdbc at runtime; it adds Gson and JUnit for tests.
No resolved Maven transitive graph or container package inventory is available in the tracked files.
The Temurin image pins a digest, but its OS package licenses need an image scan before image distribution.
The table includes optional platform packages, even when this host does not build them.
Package metadata states license terms. A release still needs upstream license texts and all bundled notices.

All table expressions use identifiers from the [SPDX list](https://spdx.org/licenses/).
A slash in old Cargo metadata means an OR choice here. Each row retains its evidence in `Ethics/dependencies.json`.

## Dependency table

| Scope | Name | Version | SPDX license | Type | Obligation | Source |
|---|---|---|---|---|---|---|
| Rust lock | aes | 0.8.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/block-ciphers) |
| Rust lock | aho-corasick | 1.1.5 | Unlicense OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/BurntSushi/aho-corasick) |
| Rust lock | anstream | 1.0.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-cli/anstyle) |
| Rust lock | anstyle | 1.0.14 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-cli/anstyle) |
| Rust lock | anstyle-parse | 1.0.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-cli/anstyle) |
| Rust lock | anstyle-query | 1.1.5 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-cli/anstyle) |
| Rust lock | anstyle-wincon | 3.0.11 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/anstyle-wincon/3.0.11) |
| Rust lock | anyhow | 1.0.104 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/anyhow) |
| Rust lock | autocfg | 1.5.1 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/cuviper/autocfg) |
| Rust lock | bitflags | 1.3.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/bitflags/bitflags) |
| Rust lock | bitflags | 2.13.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/bitflags/bitflags) |
| Rust lock | block-buffer | 0.10.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/utils) |
| Rust lock | block-buffer | 0.12.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/utils) |
| Rust lock | block-padding | 0.3.3 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/utils) |
| Rust lock | bumpalo | 3.20.3 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/bumpalo/3.20.3) |
| Rust lock | bytes | 1.12.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/bytes) |
| Rust lock | bzip2 | 0.6.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/trifectatechfoundation/bzip2-rs) |
| Rust lock | cbc | 0.1.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/block-modes) |
| Rust lock | cfg-if | 1.0.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/cfg-if) |
| Rust lock | cfg_aliases | 0.2.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/katharostech/cfg_aliases) |
| Rust lock | cipher | 0.4.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/traits) |
| Rust lock | clap | 4.6.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/clap-rs/clap) |
| Rust lock | clap_builder | 4.6.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/clap-rs/clap) |
| Rust lock | clap_derive | 4.6.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/clap-rs/clap) |
| Rust lock | clap_lex | 1.1.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/clap-rs/clap) |
| Rust lock | colorchoice | 1.0.5 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-cli/anstyle) |
| Rust lock | core-foundation | 0.10.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/servo/core-foundation-rs) |
| Rust lock | core-foundation-sys | 0.8.7 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/servo/core-foundation-rs) |
| Rust lock | cpufeatures | 0.2.17 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/utils) |
| Rust lock | cpufeatures | 0.3.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/utils) |
| Rust lock | crypto-common | 0.1.7 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/traits) |
| Rust lock | crypto-common | 0.2.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/traits) |
| Rust lock | curve25519-dalek | 5.0.0 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/dalek-cryptography/curve25519-dalek/tree/main/curve25519-dalek) |
| Rust lock | curve25519-dalek-derive | 0.1.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/curve25519-dalek-derive/0.1.1) |
| Rust lock | digest | 0.10.7 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/traits) |
| Rust lock | digest | 0.11.3 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/traits) |
| Rust lock | ed25519 | 3.0.0 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/signatures) |
| Rust lock | ed25519-dalek | 3.0.0 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/dalek-cryptography/curve25519-dalek/tree/main/ed25519-dalek) |
| Rust lock | either | 1.18.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rayon-rs/either) |
| Rust lock | embedded-hal | 1.0.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-embedded/embedded-hal) |
| Rust lock | equivalent | 1.0.2 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/indexmap-rs/equivalent) |
| Rust lock | errno | 0.3.14 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/lambda-fairy/rust-errno) |
| Rust lock | fastrand | 2.5.0 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/smol-rs/fastrand) |
| Rust lock | fiat-crypto | 0.3.0 | MIT OR Apache-2.0 OR BSD-1-Clause | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/fiat-crypto/0.3.0) |
| Rust lock | fixedbitset | 0.5.7 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/petgraph/fixedbitset) |
| Rust lock | futures-core | 0.3.34 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/futures-rs) |
| Rust lock | futures-sink | 0.3.34 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/futures-rs) |
| Rust lock | futures-task | 0.3.34 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/futures-task/0.3.34) |
| Rust lock | futures-util | 0.3.34 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/futures-util/0.3.34) |
| Rust lock | generic-array | 0.14.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/fizyk20/generic-array) |
| Rust lock | getrandom | 0.2.17 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-random/getrandom) |
| Rust lock | getrandom | 0.4.3 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-random/getrandom) |
| Rust lock | gpio-cdev | 0.6.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-embedded/gpio-cdev) |
| Rust lock | hashbrown | 0.17.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/hashbrown) |
| Rust lock | heck | 0.5.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/withoutboats/heck) |
| Rust lock | hex | 0.4.3 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/KokaKiwi/rust-hex) |
| Rust lock | hkdf | 0.12.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/KDFs/) |
| Rust lock | hmac | 0.12.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/MACs) |
| Rust lock | hybrid-array | 0.4.15 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/hybrid-array) |
| Rust lock | indexmap | 2.14.2 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/indexmap-rs/indexmap) |
| Rust lock | inout | 0.1.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/utils) |
| Rust lock | io-kit-sys | 0.4.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/jtakakura/io-kit-rs) |
| Rust lock | is_terminal_polyfill | 1.70.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/polyfill-rs/is_terminal_polyfill) |
| Rust lock | itertools | 0.14.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-itertools/itertools) |
| Rust lock | itoa | 1.0.18 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/itoa) |
| Rust lock | js-sys | 0.3.105 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/js-sys/0.3.105) |
| Rust lock | lazy_static | 1.5.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang-nursery/lazy-static.rs) |
| Rust lock | libbz2-rs-sys | 0.2.5 | bzip2-1.0.6 | Permissive | Keep the license and notices; mark altered source. | [upstream](https://github.com/trifectatechfoundation/libbzip2-rs) |
| Rust lock | libc | 0.2.189 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/libc) |
| Rust lock | linux-raw-sys | 0.12.1 | Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/linux-raw-sys/0.12.1) |
| Rust lock | lock_api | 0.4.14 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/Amanieu/parking_lot) |
| Rust lock | log | 0.4.34 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/log) |
| Rust lock | mach2 | 0.4.3 | BSD-2-Clause OR MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/JohnTitor/mach2) |
| Rust lock | matchers | 0.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/hawkw/matchers) |
| Rust lock | memchr | 2.8.3 | Unlicense OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/BurntSushi/memchr) |
| Rust lock | mio | 1.2.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/mio) |
| Rust lock | mio-serial | 5.0.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/berkowski/mio-serial) |
| Rust lock | multimap | 0.10.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/havarnov/multimap) |
| Rust lock | nix | 0.26.4 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/nix-rust/nix) |
| Rust lock | nix | 0.27.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/nix-rust/nix) |
| Rust lock | nix | 0.31.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/nix-rust/nix) |
| Rust lock | nu-ansi-term | 0.50.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/nushell/nu-ansi-term) |
| Rust lock | num-traits | 0.2.19 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-num/num-traits) |
| Rust lock | once_cell | 1.21.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/matklad/once_cell) |
| Rust lock | once_cell_polyfill | 1.70.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/once_cell_polyfill/1.70.2) |
| Rust lock | parking_lot | 0.12.5 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/Amanieu/parking_lot) |
| Rust lock | parking_lot_core | 0.9.12 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/Amanieu/parking_lot) |
| Rust lock | petgraph | 0.7.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/petgraph/petgraph) |
| Rust lock | pin-project-lite | 0.2.17 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/taiki-e/pin-project-lite) |
| Rust lock | portable-atomic | 1.15.0 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/taiki-e/portable-atomic) |
| Rust lock | ppv-lite86 | 0.2.21 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/cryptocorrosion/cryptocorrosion) |
| Rust lock | prettyplease | 0.2.37 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/prettyplease) |
| Rust lock | proc-macro2 | 1.0.107 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/proc-macro2) |
| Rust lock | prost | 0.13.5 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/tokio-rs/prost) |
| Rust lock | prost-build | 0.13.5 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/tokio-rs/prost) |
| Rust lock | prost-derive | 0.13.5 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/tokio-rs/prost) |
| Rust lock | prost-types | 0.13.5 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/tokio-rs/prost) |
| Rust lock | protoc-bin-vendored | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-linux-aarch_64 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-linux-ppcle_64 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-linux-s390_64 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-linux-x86_32 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-linux-x86_64 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-macos-aarch_64 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-macos-x86_64 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | protoc-bin-vendored-win32 | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/stepancheg/rust-protoc-bin-vendored/) |
| Rust lock | quote | 1.0.47 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/quote) |
| Rust lock | r-efi | 6.0.0 | MIT OR Apache-2.0 OR LGPL-2.1-or-later | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/r-efi/6.0.0) |
| Rust lock | rand | 0.8.8 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-random/rand) |
| Rust lock | rand_chacha | 0.3.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-random/rand) |
| Rust lock | rand_core | 0.6.4 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-random/rand) |
| Rust lock | rand_core | 0.10.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-random/rand_core) |
| Rust lock | redox_syscall | 0.5.18 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://crates.io/crates/redox_syscall/0.5.18) |
| Rust lock | regex | 1.13.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/regex) |
| Rust lock | regex-automata | 0.4.18 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/regex) |
| Rust lock | regex-syntax | 0.8.11 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/regex) |
| Rust lock | reticulum-sdk | 2.3.4 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/ReticulaLabs/reticulum-sdk) |
| Rust lock | rmp | 0.8.15 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/3Hren/msgpack-rust) |
| Rust lock | rmpv | 1.3.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/3Hren/msgpack-rust) |
| Rust lock | rustc_version | 0.4.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/djc/rustc-version-rs) |
| Rust lock | rustix | 1.1.4 | Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/bytecodealliance/rustix) |
| Rust lock | rustversion | 1.0.23 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/rustversion/1.0.23) |
| Rust lock | scopeguard | 1.2.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/bluss/scopeguard) |
| Rust lock | semver | 1.0.28 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/semver) |
| Rust lock | serde | 1.0.229 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/serde-rs/serde) |
| Rust lock | serde_core | 1.0.229 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/serde-rs/serde) |
| Rust lock | serde_derive | 1.0.229 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/serde-rs/serde) |
| Rust lock | serde_json | 1.0.151 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/serde-rs/json) |
| Rust lock | serde_spanned | 0.6.9 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/toml-rs/toml) |
| Rust lock | serialport | 4.10.1 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/serialport/serialport-rs) |
| Rust lock | sha2 | 0.10.9 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/hashes) |
| Rust lock | sha2 | 0.11.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/hashes) |
| Rust lock | sharded-slab | 0.1.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/hawkw/sharded-slab) |
| Rust lock | signal-hook-registry | 1.4.8 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/vorner/signal-hook) |
| Rust lock | signature | 3.0.0 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/traits) |
| Rust lock | slab | 0.4.12 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://crates.io/crates/slab/0.4.12) |
| Rust lock | smallvec | 1.16.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/servo/rust-smallvec) |
| Rust lock | socket2 | 0.6.5 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/rust-lang/socket2) |
| Rust lock | strsim | 0.11.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rapidfuzz/strsim-rs) |
| Rust lock | subtle | 2.6.1 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/dalek-cryptography/subtle) |
| Rust lock | syn | 2.0.119 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/syn) |
| Rust lock | syn | 3.0.5 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/syn) |
| Rust lock | tempfile | 3.27.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/Stebalien/tempfile) |
| Rust lock | thiserror | 1.0.69 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/thiserror) |
| Rust lock | thiserror | 2.0.20 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/thiserror/2.0.20) |
| Rust lock | thiserror-impl | 1.0.69 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/dtolnay/thiserror) |
| Rust lock | thiserror-impl | 2.0.20 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/thiserror-impl/2.0.20) |
| Rust lock | thread_local | 1.1.10 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/Amanieu/thread_local-rs) |
| Rust lock | tokio | 1.53.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tokio) |
| Rust lock | tokio-macros | 2.7.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tokio) |
| Rust lock | tokio-serial | 5.5.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/berkowski/tokio-serial) |
| Rust lock | tokio-util | 0.7.19 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tokio) |
| Rust lock | toml | 0.8.23 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/toml-rs/toml) |
| Rust lock | toml_datetime | 0.6.11 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/toml-rs/toml) |
| Rust lock | toml_edit | 0.22.27 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/toml-rs/toml) |
| Rust lock | toml_write | 0.1.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/toml-rs/toml) |
| Rust lock | tracing | 0.1.44 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tracing) |
| Rust lock | tracing-attributes | 0.1.31 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tracing) |
| Rust lock | tracing-core | 0.1.36 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tracing) |
| Rust lock | tracing-log | 0.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tracing) |
| Rust lock | tracing-subscriber | 0.3.23 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tokio-rs/tracing) |
| Rust lock | typenum | 1.20.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/paholg/typenum) |
| Rust lock | unescaper | 0.1.10 | MIT OR GPL-3.0-only | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/unescaper/0.1.10) |
| Rust lock | unicode-ident | 1.0.24 | (MIT OR Apache-2.0) AND Unicode-3.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/dtolnay/unicode-ident) |
| Rust lock | utf8parse | 0.2.2 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/alacritty/vte) |
| Rust lock | uuid | 1.26.0 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/uuid-rs/uuid) |
| Rust lock | valuable | 0.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://crates.io/crates/valuable/0.1.1) |
| Rust lock | version_check | 0.9.5 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/SergioBenitez/version_check) |
| Rust lock | wasi | 0.11.1+wasi-snapshot-preview1 | Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/bytecodealliance/wasi) |
| Rust lock | wasm-bindgen | 0.2.128 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/wasm-bindgen/0.2.128) |
| Rust lock | wasm-bindgen-macro | 0.2.128 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/wasm-bindgen-macro/0.2.128) |
| Rust lock | wasm-bindgen-macro-support | 0.2.128 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/wasm-bindgen-macro-support/0.2.128) |
| Rust lock | wasm-bindgen-shared | 0.2.128 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/wasm-bindgen-shared/0.2.128) |
| Rust lock | windows-link | 0.2.1 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/microsoft/windows-rs) |
| Rust lock | windows-sys | 0.52.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows-sys/0.52.0) |
| Rust lock | windows-sys | 0.61.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows-sys/0.61.2) |
| Rust lock | windows-targets | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows-targets/0.52.6) |
| Rust lock | windows_aarch64_gnullvm | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_aarch64_gnullvm/0.52.6) |
| Rust lock | windows_aarch64_msvc | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_aarch64_msvc/0.52.6) |
| Rust lock | windows_i686_gnu | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_i686_gnu/0.52.6) |
| Rust lock | windows_i686_gnullvm | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_i686_gnullvm/0.52.6) |
| Rust lock | windows_i686_msvc | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_i686_msvc/0.52.6) |
| Rust lock | windows_x86_64_gnu | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_x86_64_gnu/0.52.6) |
| Rust lock | windows_x86_64_gnullvm | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_x86_64_gnullvm/0.52.6) |
| Rust lock | windows_x86_64_msvc | 0.52.6 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/windows_x86_64_msvc/0.52.6) |
| Rust lock | winnow | 0.7.15 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/winnow-rs/winnow) |
| Rust lock | x25519-dalek | 3.0.0 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/dalek-cryptography/curve25519-dalek/tree/main/x25519-dalek) |
| Rust lock | zerocopy | 0.8.57 | BSD-2-Clause OR Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/google/zerocopy) |
| Rust lock | zerocopy-derive | 0.8.57 | BSD-2-Clause OR Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://crates.io/crates/zerocopy-derive/0.8.57) |
| Rust lock | zeroize | 1.9.0 | Apache-2.0 OR MIT | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/RustCrypto/utils) |
| Rust lock | zmij | 1.0.23 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/dtolnay/zmij) |
| landing-page lock | @cloudflare/kv-asset-handler | 0.5.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/cloudflare/workers-sdk) |
| landing-page lock | @cloudflare/unenv-preset | 2.16.2 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/cloudflare/workers-sdk) |
| landing-page lock | @cloudflare/workerd-darwin-64 | 1.20260926.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/cloudflare/workerd) |
| landing-page lock | @cloudflare/workerd-darwin-arm64 | 1.20260926.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/cloudflare/workerd) |
| landing-page lock | @cloudflare/workerd-linux-64 | 1.20260926.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/cloudflare/workerd) |
| landing-page lock | @cloudflare/workerd-linux-arm64 | 1.20260926.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/cloudflare/workerd) |
| landing-page lock | @cloudflare/workerd-windows-64 | 1.20260926.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/cloudflare/workerd) |
| landing-page lock | @cspotcode/source-map-support | 0.8.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/cspotcode/node-source-map-support) |
| landing-page lock | @emnapi/runtime | 1.11.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/toyobayashi/emnapi) |
| landing-page lock | @esbuild/aix-ppc64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/android-arm | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/android-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/android-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/darwin-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/darwin-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/freebsd-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/freebsd-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-arm | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-ia32 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-loong64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-mips64el | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-ppc64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-riscv64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-s390x | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/linux-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/netbsd-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/netbsd-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/openbsd-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/openbsd-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/openharmony-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/sunos-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/win32-arm64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/win32-ia32 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @esbuild/win32-x64 | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | @img/colour | 1.1.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/lovell/colour) |
| landing-page lock | @img/sharp-darwin-arm64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-darwin-x64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-freebsd-wasm32 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-libvips-darwin-arm64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-darwin-x64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linux-arm | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linux-arm64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linux-ppc64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linux-riscv64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linux-s390x | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linux-x64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linuxmusl-arm64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-libvips-linuxmusl-x64 | 1.3.3 | LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp-libvips) |
| landing-page lock | @img/sharp-linux-arm | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-linux-arm64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-linux-ppc64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-linux-riscv64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-linux-s390x | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-linux-x64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-linuxmusl-arm64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-linuxmusl-x64 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-wasm32 | 0.35.4 | Apache-2.0 AND LGPL-3.0-or-later AND MIT | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-webcontainers-wasm32 | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-win32-arm64 | 0.35.4 | Apache-2.0 AND LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-win32-ia32 | 0.35.4 | Apache-2.0 AND LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @img/sharp-win32-x64 | 0.35.4 | Apache-2.0 AND LGPL-3.0-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | @jridgewell/resolve-uri | 3.1.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/resolve-uri) |
| landing-page lock | @jridgewell/sourcemap-codec | 1.6.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/sourcemaps) |
| landing-page lock | @jridgewell/trace-mapping | 0.3.9 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/trace-mapping) |
| landing-page lock | @oxc-project/types | 0.151.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/oxc-project/oxc) |
| landing-page lock | @poppinss/colors | 4.1.6 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/poppinss/colors) |
| landing-page lock | @poppinss/dumper | 0.6.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/poppinss/dumper) |
| landing-page lock | @poppinss/exception | 1.2.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/poppinss/exception) |
| landing-page lock | @rolldown/binding-android-arm-eabi | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-android-arm64 | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-darwin-arm64 | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-darwin-x64 | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-freebsd-x64 | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-linux-arm-gnueabihf | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-linux-arm64-gnu | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-linux-arm64-musl | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-linux-ppc64-gnu | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-linux-s390x-gnu | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-linux-x64-gnu | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-linux-x64-musl | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-openharmony-arm64 | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-win32-arm64-msvc | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/binding-win32-x64-msvc | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | @rolldown/pluginutils | 1.0.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/plugins) |
| landing-page lock | @sindresorhus/is | 7.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/is) |
| landing-page lock | @speed-highlight/core | 1.2.24 | CC0-1.0 | Permissive | No attribution condition; retain provenance. | [upstream](https://github.com/speed-highlight/core) |
| landing-page lock | @vitejs/plugin-react | 6.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/vitejs/vite-plugin-react) |
| landing-page lock | blake3-wasm | 2.1.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/connor4312/blake3) |
| landing-page lock | cookie | 1.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](jshttp/cookie) |
| landing-page lock | detect-libc | 2.1.2 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/detect-libc) |
| landing-page lock | error-stack-parser-es | 1.0.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/antfu/error-stack-parser-es) |
| landing-page lock | esbuild | 0.28.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| landing-page lock | fdir | 6.5.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/thecodrr/fdir) |
| landing-page lock | fsevents | 2.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/fsevents/fsevents) |
| landing-page lock | kleur | 4.1.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](lukeed/kleur) |
| landing-page lock | lightningcss | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-android-arm64 | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-darwin-arm64 | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-darwin-x64 | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-freebsd-x64 | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-linux-arm-gnueabihf | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-linux-arm64-gnu | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-linux-arm64-musl | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-linux-x64-gnu | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-linux-x64-musl | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-win32-arm64-msvc | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | lightningcss-win32-x64-msvc | 1.33.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| landing-page lock | miniflare | 5.20260926.0-alpha | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/cloudflare/workers-sdk) |
| landing-page lock | nanoid | 3.3.19 | MIT | Permissive | Keep the license and copyright notice. | [upstream](ai/nanoid) |
| landing-page lock | path-to-regexp | 6.3.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/pillarjs/path-to-regexp) |
| landing-page lock | pathe | 2.0.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](unjs/pathe) |
| landing-page lock | picocolors | 1.1.1 | ISC | Permissive | Keep the license and copyright notice. | [upstream](alexeyraspopov/picocolors) |
| landing-page lock | picomatch | 4.0.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](micromatch/picomatch) |
| landing-page lock | postcss | 8.5.28 | MIT | Permissive | Keep the license and copyright notice. | [upstream](postcss/postcss) |
| landing-page lock | react | 19.3.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/react/react) |
| landing-page lock | react-dom | 19.3.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/react/react) |
| landing-page lock | rolldown | 1.2.11 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/rolldown) |
| landing-page lock | scheduler | 0.28.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/react/react) |
| landing-page lock | semver | 7.8.5 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/npm/node-semver) |
| landing-page lock | sharp | 0.35.4 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/sharp) |
| landing-page lock | source-map-js | 1.2.1 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](7rulnik/source-map-js) |
| landing-page lock | supports-color | 10.2.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](chalk/supports-color) |
| landing-page lock | tinyglobby | 0.2.17 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/SuperchupuDev/tinyglobby) |
| landing-page lock | tslib | 2.8.1 | 0BSD | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/Microsoft/tslib) |
| landing-page lock | undici | 7.29.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/nodejs/undici) |
| landing-page lock | unenv | 2.0.0-rc.24 | MIT | Permissive | Keep the license and copyright notice. | [upstream](unjs/unenv) |
| landing-page lock | vite | 8.3.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/vitejs/vite) |
| landing-page lock | workerd | 1.20260926.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/cloudflare/workerd) |
| landing-page lock | wrangler | 4.143.0 | MIT OR Apache-2.0 | Permissive option | Permissive choice: MIT. Retain its license and notices. | [upstream](https://github.com/cloudflare/workers-sdk) |
| landing-page lock | ws | 8.21.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/websockets/ws) |
| landing-page lock | youch | 4.1.0-beta.10 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/poppinss/youch) |
| landing-page lock | youch-core | 0.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/poppinss/youch-core) |
| pitch-page-jacob lock | @babel/code-frame | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/compat-data | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/core | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/generator | 7.29.8 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helper-compilation-targets | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helper-globals | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helper-module-imports | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helper-module-transforms | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helper-string-parser | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helper-validator-identifier | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helper-validator-option | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/helpers | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/parser | 7.29.9 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/template | 7.29.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/traverse | 7.29.8 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @babel/types | 7.29.8 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/babel/babel) |
| pitch-page-jacob lock | @cacheable/memory | 2.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/cacheable) |
| pitch-page-jacob lock | @cacheable/utils | 2.5.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/cacheable) |
| pitch-page-jacob lock | @esbuild/aix-ppc64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/aix-ppc64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/android-arm | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/android-arm/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/android-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/android-arm64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/android-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/android-x64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/darwin-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| pitch-page-jacob lock | @esbuild/darwin-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/darwin-x64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/freebsd-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/freebsd-arm64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/freebsd-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/freebsd-x64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-arm | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-arm/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-arm64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-ia32 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-ia32/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-loong64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-loong64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-mips64el | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-mips64el/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-ppc64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-ppc64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-riscv64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-riscv64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-s390x | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-s390x/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/linux-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/linux-x64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/netbsd-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/netbsd-arm64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/netbsd-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/netbsd-x64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/openbsd-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/openbsd-arm64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/openbsd-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/openbsd-x64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/openharmony-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/openharmony-arm64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/sunos-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/sunos-x64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/win32-arm64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/win32-arm64/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/win32-ia32 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/win32-ia32/v/0.28.2) |
| pitch-page-jacob lock | @esbuild/win32-x64 | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@esbuild/win32-x64/v/0.28.2) |
| pitch-page-jacob lock | @eslint-community/eslint-utils | 4.10.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/eslint-community/eslint-utils) |
| pitch-page-jacob lock | eslint-visitor-keys | 3.4.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](eslint/eslint-visitor-keys) |
| pitch-page-jacob lock | @eslint-community/regexpp | 4.12.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/eslint-community/regexpp) |
| pitch-page-jacob lock | @eslint/config-array | 0.23.5 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/eslint/rewrite) |
| pitch-page-jacob lock | @eslint/config-helpers | 0.7.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/eslint/rewrite) |
| pitch-page-jacob lock | @eslint/core | 1.2.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/eslint/rewrite) |
| pitch-page-jacob lock | @eslint/js | 10.0.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/eslint/eslint) |
| pitch-page-jacob lock | @eslint/object-schema | 3.0.5 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/eslint/rewrite) |
| pitch-page-jacob lock | @eslint/plugin-kit | 0.7.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/eslint/rewrite) |
| pitch-page-jacob lock | @humanfs/core | 0.19.2 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/humanwhocodes/humanfs) |
| pitch-page-jacob lock | @humanfs/node | 0.16.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/humanwhocodes/humanfs) |
| pitch-page-jacob lock | @humanfs/types | 0.15.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/humanwhocodes/humanfs) |
| pitch-page-jacob lock | @humanwhocodes/module-importer | 1.0.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/humanwhocodes/module-importer) |
| pitch-page-jacob lock | @humanwhocodes/retry | 0.4.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/humanwhocodes/retry) |
| pitch-page-jacob lock | @jridgewell/gen-mapping | 0.3.13 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/sourcemaps) |
| pitch-page-jacob lock | @jridgewell/remapping | 2.3.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/sourcemaps) |
| pitch-page-jacob lock | @jridgewell/resolve-uri | 3.1.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/resolve-uri) |
| pitch-page-jacob lock | @jridgewell/sourcemap-codec | 1.6.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/sourcemaps) |
| pitch-page-jacob lock | @jridgewell/trace-mapping | 0.3.31 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jridgewell/sourcemaps) |
| pitch-page-jacob lock | @keyv/bigmap | 1.3.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/keyv) |
| pitch-page-jacob lock | @keyv/serialize | 1.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/keyv) |
| pitch-page-jacob lock | @napi-rs/lzma-linux-x64-gnu | 1.5.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@napi-rs/lzma-linux-x64-gnu/v/1.5.1) |
| pitch-page-jacob lock | @radix-ui/react-compose-refs | 1.1.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/radix-ui/primitives) |
| pitch-page-jacob lock | @radix-ui/react-icons | 1.3.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@radix-ui/react-icons/v/1.3.2) |
| pitch-page-jacob lock | @radix-ui/react-slot | 1.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/radix-ui/primitives) |
| pitch-page-jacob lock | @rolldown/pluginutils | 1.0.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rolldown/plugins) |
| pitch-page-jacob lock | @rollup/rollup-android-arm-eabi | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-android-arm-eabi/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-android-arm64 | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-android-arm64/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-darwin-arm64 | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rollup/rollup) |
| pitch-page-jacob lock | @rollup/rollup-darwin-x64 | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-darwin-x64/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-freebsd-arm64 | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-freebsd-arm64/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-freebsd-x64 | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-freebsd-x64/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-arm-gnueabihf | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-arm-gnueabihf/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-arm-musleabihf | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-arm-musleabihf/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-arm64-gnu | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-arm64-gnu/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-arm64-musl | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-arm64-musl/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-loong64-gnu | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-loong64-gnu/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-loong64-musl | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-loong64-musl/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-ppc64-gnu | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-ppc64-gnu/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-ppc64-musl | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-ppc64-musl/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-riscv64-gnu | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-riscv64-gnu/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-riscv64-musl | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-riscv64-musl/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-s390x-gnu | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-s390x-gnu/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-x64-gnu | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-x64-gnu/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-linux-x64-musl | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-linux-x64-musl/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-openbsd-x64 | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-openbsd-x64/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-openharmony-arm64 | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-openharmony-arm64/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-win32-arm64-msvc | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-win32-arm64-msvc/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-win32-ia32-msvc | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-win32-ia32-msvc/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-win32-x64-gnu | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-win32-x64-gnu/v/4.63.5) |
| pitch-page-jacob lock | @rollup/rollup-win32-x64-msvc | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@rollup/rollup-win32-x64-msvc/v/4.63.5) |
| pitch-page-jacob lock | @swc/core | 1.16.2 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/swc-project/swc) |
| pitch-page-jacob lock | @swc/core-darwin-arm64 | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/swc-project/swc) |
| pitch-page-jacob lock | @swc/core-darwin-x64 | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-darwin-x64/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-linux-arm-gnueabihf | 1.16.2 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-linux-arm-gnueabihf/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-linux-arm64-gnu | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-linux-arm64-gnu/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-linux-arm64-musl | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-linux-arm64-musl/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-linux-ppc64-gnu | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-linux-ppc64-gnu/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-linux-s390x-gnu | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-linux-s390x-gnu/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-linux-x64-gnu | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-linux-x64-gnu/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-linux-x64-musl | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-linux-x64-musl/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-win32-arm64-msvc | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-win32-arm64-msvc/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-win32-ia32-msvc | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-win32-ia32-msvc/v/1.16.2) |
| pitch-page-jacob lock | @swc/core-win32-x64-msvc | 1.16.2 | Apache-2.0 AND MIT | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://www.npmjs.com/package/@swc/core-win32-x64-msvc/v/1.16.2) |
| pitch-page-jacob lock | @swc/counter | 0.1.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/swc-project/pkgs) |
| pitch-page-jacob lock | @swc/types | 0.1.28 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/swc-project/swc) |
| pitch-page-jacob lock | @tailwindcss/node | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tailwindlabs/tailwindcss) |
| pitch-page-jacob lock | @tailwindcss/oxide | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tailwindlabs/tailwindcss) |
| pitch-page-jacob lock | @tailwindcss/oxide-android-arm64 | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-android-arm64/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-darwin-arm64 | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tailwindlabs/tailwindcss) |
| pitch-page-jacob lock | @tailwindcss/oxide-darwin-x64 | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-darwin-x64/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-freebsd-x64 | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-freebsd-x64/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-linux-arm-gnueabihf | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-linux-arm-gnueabihf/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-linux-arm64-gnu | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-linux-arm64-gnu/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-linux-arm64-musl | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-linux-arm64-musl/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-linux-x64-gnu | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-linux-x64-gnu/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-linux-x64-musl | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-linux-x64-musl/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-wasm32-wasi | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-wasm32-wasi/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-win32-arm64-msvc | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-win32-arm64-msvc/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/oxide-win32-x64-msvc | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://www.npmjs.com/package/@tailwindcss/oxide-win32-x64-msvc/v/4.3.3) |
| pitch-page-jacob lock | @tailwindcss/vite | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tailwindlabs/tailwindcss) |
| pitch-page-jacob lock | @types/esrecurse | 4.3.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/DefinitelyTyped/DefinitelyTyped) |
| pitch-page-jacob lock | @types/estree | 1.0.9 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/DefinitelyTyped/DefinitelyTyped) |
| pitch-page-jacob lock | @types/json-schema | 7.0.15 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/DefinitelyTyped/DefinitelyTyped) |
| pitch-page-jacob lock | @types/node | 25.9.8 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/DefinitelyTyped/DefinitelyTyped) |
| pitch-page-jacob lock | @types/react | 19.3.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/DefinitelyTyped/DefinitelyTyped) |
| pitch-page-jacob lock | @types/react-dom | 19.3.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/DefinitelyTyped/DefinitelyTyped) |
| pitch-page-jacob lock | @typescript-eslint/eslint-plugin | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | ignore | 7.0.10 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/kaelzhang/node-ignore) |
| pitch-page-jacob lock | @typescript-eslint/parser | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @typescript-eslint/project-service | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @typescript-eslint/scope-manager | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @typescript-eslint/tsconfig-utils | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @typescript-eslint/type-utils | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @typescript-eslint/types | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @typescript-eslint/typescript-estree | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | semver | 7.8.5 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/npm/node-semver) |
| pitch-page-jacob lock | @typescript-eslint/utils | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @typescript-eslint/visitor-keys | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | @vitejs/plugin-react-swc | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/vitejs/vite-plugin-react) |
| pitch-page-jacob lock | acorn | 8.18.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/acornjs/acorn) |
| pitch-page-jacob lock | acorn-jsx | 5.3.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/acornjs/acorn-jsx) |
| pitch-page-jacob lock | ajv | 6.15.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/ajv-validator/ajv) |
| pitch-page-jacob lock | balanced-match | 4.0.4 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/juliangruber/balanced-match) |
| pitch-page-jacob lock | baseline-browser-mapping | 2.11.26 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/web-platform-dx/baseline-browser-mapping) |
| pitch-page-jacob lock | brace-expansion | 5.0.12 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/juliangruber/brace-expansion) |
| pitch-page-jacob lock | browserslist | 4.29.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](browserslist/browserslist) |
| pitch-page-jacob lock | cacheable | 2.5.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/cacheable) |
| pitch-page-jacob lock | caniuse-lite | 1.0.30001812 | CC-BY-4.0 | Attribution data | Credit the source, license, and changes when redistributing the data. | [upstream](browserslist/caniuse-lite) |
| pitch-page-jacob lock | class-variance-authority | 0.7.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/joe-bell/cva) |
| pitch-page-jacob lock | clsx | 2.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](lukeed/clsx) |
| pitch-page-jacob lock | convert-source-map | 2.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/thlorenz/convert-source-map) |
| pitch-page-jacob lock | cookie | 1.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](jshttp/cookie) |
| pitch-page-jacob lock | cross-spawn | 7.0.6 | MIT | Permissive | Keep the license and copyright notice. | [upstream](git@github.com:moxystudio/node-cross-spawn) |
| pitch-page-jacob lock | csstype | 3.2.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/frenic/csstype) |
| pitch-page-jacob lock | debug | 4.4.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/debug-js/debug) |
| pitch-page-jacob lock | deep-is | 0.1.4 | MIT | Permissive | Keep the license and copyright notice. | [upstream](http://github.com/thlorenz/deep-is) |
| pitch-page-jacob lock | detect-libc | 2.1.2 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/lovell/detect-libc) |
| pitch-page-jacob lock | electron-to-chromium | 1.5.439 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/Kilian/electron-to-chromium) |
| pitch-page-jacob lock | enhanced-resolve | 5.25.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/webpack/enhanced-resolve) |
| pitch-page-jacob lock | esbuild | 0.28.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/evanw/esbuild) |
| pitch-page-jacob lock | escalade | 3.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](lukeed/escalade) |
| pitch-page-jacob lock | escape-string-regexp | 4.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/escape-string-regexp) |
| pitch-page-jacob lock | eslint | 10.11.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](eslint/eslint) |
| pitch-page-jacob lock | eslint-plugin-react-hooks | 7.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/facebook/react) |
| pitch-page-jacob lock | eslint-plugin-react-refresh | 0.5.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](github:ArnaudBarre/eslint-plugin-react-refresh) |
| pitch-page-jacob lock | eslint-scope | 9.1.2 | BSD-2-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/eslint/js) |
| pitch-page-jacob lock | eslint-visitor-keys | 5.0.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/eslint/js) |
| pitch-page-jacob lock | espree | 11.2.0 | BSD-2-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/eslint/js) |
| pitch-page-jacob lock | esquery | 1.7.0 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/estools/esquery) |
| pitch-page-jacob lock | esrecurse | 4.3.0 | BSD-2-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/estools/esrecurse) |
| pitch-page-jacob lock | estraverse | 5.3.0 | BSD-2-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](http://github.com/estools/estraverse) |
| pitch-page-jacob lock | esutils | 2.0.3 | BSD-2-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](http://github.com/estools/esutils) |
| pitch-page-jacob lock | fast-deep-equal | 3.1.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/epoberezkin/fast-deep-equal) |
| pitch-page-jacob lock | fast-json-stable-stringify | 2.1.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/epoberezkin/fast-json-stable-stringify) |
| pitch-page-jacob lock | fast-levenshtein | 2.0.6 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/hiddentao/fast-levenshtein) |
| pitch-page-jacob lock | fdir | 6.5.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/thecodrr/fdir) |
| pitch-page-jacob lock | file-entry-cache | 11.1.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/cacheable) |
| pitch-page-jacob lock | find-up | 5.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/find-up) |
| pitch-page-jacob lock | flat-cache | 6.1.23 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/cacheable) |
| pitch-page-jacob lock | flatted | 3.4.4 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/WebReflection/flatted) |
| pitch-page-jacob lock | fsevents | 2.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/fsevents/fsevents) |
| pitch-page-jacob lock | gensync | 1.0.0-beta.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/loganfsmyth/gensync) |
| pitch-page-jacob lock | glob-parent | 6.0.2 | ISC | Permissive | Keep the license and copyright notice. | [upstream](gulpjs/glob-parent) |
| pitch-page-jacob lock | globals | 17.12.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/globals) |
| pitch-page-jacob lock | graceful-fs | 4.2.11 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/isaacs/node-graceful-fs) |
| pitch-page-jacob lock | hashery | 1.5.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/hashery) |
| pitch-page-jacob lock | hermes-estree | 0.25.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](git@github.com:facebook/hermes) |
| pitch-page-jacob lock | hermes-parser | 0.25.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](git@github.com:facebook/hermes) |
| pitch-page-jacob lock | hookified | 1.15.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/hookified) |
| pitch-page-jacob lock | ignore | 5.3.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](git@github.com:kaelzhang/node-ignore) |
| pitch-page-jacob lock | imurmurhash | 0.1.4 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jensyt/imurmurhash-js) |
| pitch-page-jacob lock | is-extglob | 2.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](jonschlinkert/is-extglob) |
| pitch-page-jacob lock | is-glob | 4.0.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](micromatch/is-glob) |
| pitch-page-jacob lock | isexe | 2.0.0 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/isaacs/isexe) |
| pitch-page-jacob lock | jiti | 2.7.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](unjs/jiti) |
| pitch-page-jacob lock | js-tokens | 4.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](lydell/js-tokens) |
| pitch-page-jacob lock | jsesc | 3.1.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/mathiasbynens/jsesc) |
| pitch-page-jacob lock | json-schema-traverse | 0.4.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/epoberezkin/json-schema-traverse) |
| pitch-page-jacob lock | json-stable-stringify-without-jsonify | 1.0.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/samn/json-stable-stringify) |
| pitch-page-jacob lock | json5 | 2.2.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/json5/json5) |
| pitch-page-jacob lock | keyv | 5.6.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/keyv) |
| pitch-page-jacob lock | levn | 0.4.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/gkz/levn) |
| pitch-page-jacob lock | lightningcss | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| pitch-page-jacob lock | lightningcss-android-arm64 | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-android-arm64/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-darwin-arm64 | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://github.com/parcel-bundler/lightningcss) |
| pitch-page-jacob lock | lightningcss-darwin-x64 | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-darwin-x64/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-freebsd-x64 | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-freebsd-x64/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-linux-arm-gnueabihf | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-linux-arm-gnueabihf/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-linux-arm64-gnu | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-linux-arm64-gnu/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-linux-arm64-musl | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-linux-arm64-musl/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-linux-x64-gnu | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-linux-x64-gnu/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-linux-x64-musl | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-linux-x64-musl/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-win32-arm64-msvc | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-win32-arm64-msvc/v/1.32.0) |
| pitch-page-jacob lock | lightningcss-win32-x64-msvc | 1.32.0 | MPL-2.0 | Copyleft | File copyleft. Keep notices; supply covered source and changes when distributing binaries. | [upstream](https://www.npmjs.com/package/lightningcss-win32-x64-msvc/v/1.32.0) |
| pitch-page-jacob lock | locate-path | 6.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/locate-path) |
| pitch-page-jacob lock | lru-cache | 5.1.1 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/isaacs/node-lru-cache) |
| pitch-page-jacob lock | lucide-react | 0.574.0 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/lucide-icons/lucide) |
| pitch-page-jacob lock | magic-string | 0.30.21 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/Rich-Harris/magic-string) |
| pitch-page-jacob lock | minimatch | 10.2.6 | BlueOak-1.0.0 | Permissive | Keep the license and copyright notice. | [upstream](git@github.com:isaacs/minimatch) |
| pitch-page-jacob lock | ms | 2.1.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](vercel/ms) |
| pitch-page-jacob lock | nanoid | 3.3.19 | MIT | Permissive | Keep the license and copyright notice. | [upstream](ai/nanoid) |
| pitch-page-jacob lock | natural-compare | 1.4.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/litejs/natural-compare-lite) |
| pitch-page-jacob lock | node-releases | 2.0.57 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/chicoxyzzy/node-releases) |
| pitch-page-jacob lock | optionator | 0.9.4 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/gkz/optionator) |
| pitch-page-jacob lock | p-limit | 3.1.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/p-limit) |
| pitch-page-jacob lock | p-locate | 5.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/p-locate) |
| pitch-page-jacob lock | path-exists | 4.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/path-exists) |
| pitch-page-jacob lock | path-key | 3.1.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/path-key) |
| pitch-page-jacob lock | picocolors | 1.1.1 | ISC | Permissive | Keep the license and copyright notice. | [upstream](alexeyraspopov/picocolors) |
| pitch-page-jacob lock | picomatch | 4.0.7 | MIT | Permissive | Keep the license and copyright notice. | [upstream](micromatch/picomatch) |
| pitch-page-jacob lock | postcss | 8.5.28 | MIT | Permissive | Keep the license and copyright notice. | [upstream](postcss/postcss) |
| pitch-page-jacob lock | prelude-ls | 1.2.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/gkz/prelude-ls) |
| pitch-page-jacob lock | punycode | 2.3.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/mathiasbynens/punycode.js) |
| pitch-page-jacob lock | qified | 0.10.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/qified) |
| pitch-page-jacob lock | hookified | 2.2.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/jaredwray/hookified) |
| pitch-page-jacob lock | react | 19.3.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/react/react) |
| pitch-page-jacob lock | react-dom | 19.3.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/react/react) |
| pitch-page-jacob lock | react-router | 7.18.4 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/remix-run/react-router) |
| pitch-page-jacob lock | rollup | 4.63.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/rollup/rollup) |
| pitch-page-jacob lock | scheduler | 0.28.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/react/react) |
| pitch-page-jacob lock | semver | 6.3.1 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/npm/node-semver) |
| pitch-page-jacob lock | set-cookie-parser | 2.7.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](nfriedly/set-cookie-parser) |
| pitch-page-jacob lock | shebang-command | 2.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](kevva/shebang-command) |
| pitch-page-jacob lock | shebang-regex | 3.0.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/shebang-regex) |
| pitch-page-jacob lock | source-map-js | 1.2.1 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](7rulnik/source-map-js) |
| pitch-page-jacob lock | tailwind-merge | 3.7.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/dcastil/tailwind-merge) |
| pitch-page-jacob lock | tailwindcss | 4.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/tailwindlabs/tailwindcss) |
| pitch-page-jacob lock | tapable | 2.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](http://github.com/webpack/tapable) |
| pitch-page-jacob lock | tinyglobby | 0.2.17 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/SuperchupuDev/tinyglobby) |
| pitch-page-jacob lock | ts-api-utils | 2.5.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/JoshuaKGoldberg/ts-api-utils) |
| pitch-page-jacob lock | tw-animate-css | 1.4.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](Wombosvideo/tw-animate-css) |
| pitch-page-jacob lock | type-check | 0.4.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/gkz/type-check) |
| pitch-page-jacob lock | typescript | 5.9.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/microsoft/TypeScript) |
| pitch-page-jacob lock | typescript-eslint | 8.70.1 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/typescript-eslint/typescript-eslint) |
| pitch-page-jacob lock | undici-types | 7.24.6 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/nodejs/undici) |
| pitch-page-jacob lock | update-browserslist-db | 1.3.3 | MIT | Permissive | Keep the license and copyright notice. | [upstream](browserslist/update-db) |
| pitch-page-jacob lock | uri-js | 4.4.1 | BSD-2-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](http://github.com/garycourt/uri-js) |
| pitch-page-jacob lock | vite | 7.3.6 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/vitejs/vite) |
| pitch-page-jacob lock | which | 2.0.2 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/isaacs/node-which) |
| pitch-page-jacob lock | word-wrap | 1.2.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](jonschlinkert/word-wrap) |
| pitch-page-jacob lock | yallist | 3.1.1 | ISC | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/isaacs/yallist) |
| pitch-page-jacob lock | yocto-queue | 0.1.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](sindresorhus/yocto-queue) |
| pitch-page-jacob lock | zod | 4.6.5 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/colinhacks/zod) |
| pitch-page-jacob lock | zod-validation-error | 4.0.2 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://github.com/causaly/zod-validation-error) |
| Java catalog | ch.qos.logback:logback-classic | 1.5.18 | EPL-1.0 OR LGPL-2.1-only | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://central.sonatype.com/artifact/ch.qos.logback/logback-classic/1.5.18) |
| Java catalog | com.auth0:java-jwt | 4.5.0 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://central.sonatype.com/artifact/com.auth0/java-jwt/4.5.0) |
| Java catalog | com.github.ben-manes.caffeine:caffeine | 3.2.2 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/com.github.ben-manes.caffeine/caffeine/3.2.2) |
| Java catalog | com.google.code.gson:gson | 2.13.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/com.google.code.gson/gson/2.13.1) |
| Java catalog | com.google.protobuf:protobuf-java | 4.32.1 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://central.sonatype.com/artifact/com.google.protobuf/protobuf-java/4.32.1) |
| Java catalog | org.slf4j:slf4j-api | 2.0.16 | MIT | Permissive | Keep the license and copyright notice. | [upstream](https://central.sonatype.com/artifact/org.slf4j/slf4j-api/2.0.16) |
| Java catalog | com.squareup.okhttp3:okhttp | 5.3.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/com.squareup.okhttp3/okhttp/5.3.0) |
| Java catalog | com.squareup.okhttp3:logging-interceptor | 5.3.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/com.squareup.okhttp3/logging-interceptor/5.3.0) |
| Java catalog | io.grpc:grpc-protobuf | 1.77.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/io.grpc/grpc-protobuf/1.77.0) |
| Java catalog | io.grpc:grpc-services | 1.77.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/io.grpc/grpc-services/1.77.0) |
| Java catalog | jakarta.persistence:jakarta.persistence-api | 3.1.0 | EPL-2.0 OR BSD-3-Clause | Permissive option | Permissive choice: BSD-3-Clause. Retain its license and notices. | [upstream](https://central.sonatype.com/artifact/jakarta.persistence/jakarta.persistence-api/3.1.0) |
| Java catalog | org.hibernate.orm:hibernate-core | 6.6.29.Final | LGPL-2.1-or-later | Copyleft | Library copyleft. Keep notices; supply covered source and permit replacement/relinking when distributing. | [upstream](https://central.sonatype.com/artifact/org.hibernate.orm/hibernate-core/6.6.29.Final) |
| Java catalog | org.liquibase:liquibase-core | 4.33.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.liquibase/liquibase-core/4.33.0) |
| Java catalog | org.postgresql:postgresql | 42.7.4 | BSD-2-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://central.sonatype.com/artifact/org.postgresql/postgresql/42.7.4) |
| Java catalog | org.xerial:sqlite-jdbc | 3.49.1.0 | Apache-2.0 AND BSD-2-Clause | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.xerial/sqlite-jdbc/3.49.1.0) |
| Java catalog | junit:junit | 4.13.2 | EPL-1.0 | Copyleft | Weak copyleft. Keep notices; provide covered source when distributing; keep separate from Pulse terms. | [upstream](https://central.sonatype.com/artifact/junit/junit/4.13.2) |
| Java catalog | org.mapstruct:mapstruct | 1.6.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.mapstruct/mapstruct/1.6.3) |
| Java catalog | org.mapstruct:mapstruct-processor | 1.6.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.mapstruct/mapstruct-processor/1.6.3) |
| Java catalog | org.springframework.boot:spring-boot | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-autoconfigure | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-autoconfigure/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-configuration-processor | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-configuration-processor/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-loader | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-loader/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-loader-tools | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-loader-tools/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-actuator | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-actuator/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-actuator-autoconfigure | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-actuator-autoconfigure/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-actuator | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-actuator/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-cache | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-cache/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-data-jpa | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-data-jpa/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-freemarker | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-freemarker/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-jdbc | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-jdbc/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-jetty | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-jetty/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-logging | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-logging/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-oauth2-client | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-oauth2-client/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-oauth2-resource-server | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-oauth2-resource-server/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-security | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-security/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-test | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-test/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-thymeleaf | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-thymeleaf/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-validation | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-validation/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-starter-web | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-starter-web/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-test | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-test/3.5.8) |
| Java catalog | org.springframework.boot:spring-boot-test-autoconfigure | 3.5.8 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.boot/spring-boot-test-autoconfigure/3.5.8) |
| Java catalog | org.springframework.cloud:spring-cloud-starter-gateway-server-webmvc | 4.3.2 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.cloud/spring-cloud-starter-gateway-server-webmvc/4.3.2) |
| Java catalog | org.springframework.grpc:spring-grpc-spring-boot-starter | 0.12.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.grpc/spring-grpc-spring-boot-starter/0.12.0) |
| Java catalog | org.springframework.statemachine:spring-statemachine-core | 4.0.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework.statemachine/spring-statemachine-core/4.0.1) |
| Java catalog | org.springframework:spring-aop | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-aop/6.1.14) |
| Java catalog | org.springframework:spring-aspects | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-aspects/6.1.14) |
| Java catalog | org.springframework:spring-beans | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-beans/6.1.14) |
| Java catalog | org.springframework:spring-context | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-context/6.1.14) |
| Java catalog | org.springframework:spring-context-support | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-context-support/6.1.14) |
| Java catalog | org.springframework:spring-core | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-core/6.1.14) |
| Java catalog | org.springframework:spring-expression | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-expression/6.1.14) |
| Java catalog | org.springframework:spring-jdbc | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-jdbc/6.1.14) |
| Java catalog | org.springframework:spring-test | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-test/6.1.14) |
| Java catalog | org.springframework:spring-tx | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-tx/6.1.14) |
| Java catalog | org.springframework:spring-web | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-web/6.1.14) |
| Java catalog | org.springframework:spring-webmvc | 6.1.14 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://central.sonatype.com/artifact/org.springframework/spring-webmvc/6.1.14) |
| Bazel direct | rules_spring | 2.6.3 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/salesforce/rules_spring) |
| Bazel direct | rules_jvm_external | 6.10 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/bazel-contrib/rules_jvm_external) |
| Bazel direct | rules_java | 8.16.1 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/bazelbuild/rules_java) |
| Bazel direct | rules_proto_grpc_java | 5.8.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/rules-proto-grpc/rules_proto_grpc) |
| Bazel direct | protobuf | 32.1 | BSD-3-Clause | Permissive | Keep copyright, conditions, and disclaimer; do not imply endorsement. | [upstream](https://github.com/protocolbuffers/protobuf) |
| Bazel direct | rules_oci | 2.2.6 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/bazel-contrib/rules_oci) |
| Bazel direct | rules_pkg | 1.1.0 | Apache-2.0 | Permissive | Keep licenses and applicable NOTICE text; identify changed files. | [upstream](https://github.com/bazelbuild/rules_pkg) |

## Assets, data, and external tools

| Item | Version | Author/source | License | Type | Obligation |
|---|---|---|---|---|---|
| SQLite native engine | 3.49.1 in JDBC 3.49.1.0 | [SQLite authors](https://sqlite.org/copyright.html) | LicenseRef-SQLite-Public-Domain | Public domain | Preserve provenance. This LicenseRef describes the dedication; it is not an SPDX-listed license. |
| Simulated temperature and humidity | Pulse 0.1.0 | `monorepo/packages/edge/src/driver.rs`, Pulse team | LicenseRef-Pulse-Proprietary | Course-only | Deterministic seed from sensor ID and an increasing tick. No real farm dataset. Do not present it as field evidence. |
| Protocol test vectors | Pulse 0.1.0 | `monorepo/packages/common/protocol/test_vectors/vectors.json`, Pulse team | LicenseRef-Pulse-Proprietary | Course-only | Synthetic messages; preserve their source and mark them as test data. |
| Python Reticulum reference daemon | Unpinned | [Mark Qvist and contributors](https://github.com/markqvist/Reticulum) | MIT | Permissive | Keep the license if distributing it. Pin the test version before claiming reproducible interoperation. |
| Temurin build image | 21.0.8_9-jdk; digest in MODULE.bazel | [Eclipse Adoptium](https://adoptium.net/docs/faq/) | GPL-2.0-only WITH Classpath-exception-2.0; other bundled terms | Copyleft and bundled terms | Preserve JDK notices and source duties. Scan the OS packages before image distribution. |
| IBM Plex Sans | Google Fonts URL; unpinned | [IBM Corp.](https://github.com/IBM/plex/blob/master/LICENSE.txt) | OFL-1.1 | Font copyleft | Keep the font license and reserved-name notice with redistributed font files. Both sites request this font. |
| JetBrains Mono | Google Fonts URL; unpinned | [JetBrains](https://github.com/JetBrains/JetBrainsMono) | OFL-1.1 | Font copyleft | Keep the font license with redistributed font files. The pitch page requests this font. |
| Space Grotesk | Google Fonts URL; unpinned | [Florian Karsten and project authors](https://github.com/floriankarsten/space-grotesk) | OFL-1.1 | Font copyleft | Keep the font license and reserved-name notices. The pitch page requests this font. |
| Lucide icons | 0.574.0 | [Lucide contributors](https://github.com/lucide-icons/lucide) | ISC | Permissive | Keep the copyright and license notice. The pitch page imports these icons. |
| Radix icons | 1.3.2 | [WorkOS/Radix contributors](https://github.com/radix-ui/icons) | MIT | Permissive | Keep the copyright and license notice. The pitch manifest declares this package. |
| Pulse logo and inline site diagrams | Repository revisions in audit | Pulse project files; individual author not recorded | NOASSERTION | Ownership check | The files are present, but the records do not prove individual authorship or outside source history. Confirm before outside reuse. |
| Course diagrams and approval screenshot | Repository revisions in audit | Pulse team documents; advisor message screenshot | Course record; no third-party reuse grant | Restricted record | Keep names and message content within authorized course review. No new image enters this PDF. |
| Pandoc / pdfTeX | 3.9 / TeX Live 2025 | [Pandoc](https://pandoc.org), [TeX Live](https://www.tug.org/texlive/) | GPL-2.0-or-later / component-specific | Authoring tools | Tool use does not impose their licenses on the statement. Do not redistribute tool binaries as part of Pulse. |

Older diagram builders import reportlab, pypdf, pypdfium2, and svglib without version pins. They are document tools, not Pulse runtime libraries.
Their project sources are [ReportLab](https://github.com/MrBitBucket/reportlab-mirror), [pypdf](https://github.com/py-pdf/pypdf), [pypdfium2](https://github.com/pypdfium2-team/pypdfium2), and [svglib](https://github.com/deeplook/svglib).
Their terms include BSD-3-Clause, BSD-3-Clause, Apache-2.0 OR BSD-3-Clause with PDFium notices, and LGPL-3.0-only, respectively.
Exact tool versions and their transitive packages need an environment lock before distributing a document-build environment.

## Copyleft decisions

Retain the current direct dependency declarations. Choose a permissive license where an OR expression allows it.
Keep serialport under MPL-2.0; preserve covered files and supply their source with any distributed binary that includes them.
Lightning CSS uses MPL-2.0. Sharp native packages include LGPL-3.0-or-later components. Treat these as website build tools unless a distributed artifact includes them.
Hibernate and Logback introduce LGPL/EPL choices in the Java catalog. They do not appear in the current Hub target.
JUnit uses EPL-1.0 for tests. Keep its license and covered-source duties if distributing the test tool.
No copyleft term in this register grants a right to relicense covered files under the Pulse proprietary license.
Compatibility is conditional on these duties. Do not distribute a full toolchain, container, or package bundle until its complete notices and source duties pass review.

## Adapted code and datasets

The reviewed sources contain no named tutorial adaptation or outside farm dataset. This finding does not prove that no copying occurs.
Each member must identify any unrecorded snippet, tutorial, image, or dataset before final submission.
The pitch repository calls itself a React TypeScript template and names `yakovliam` as author. Its LICENSE names Jacob Cohen.
Retain that MIT license. Do not invent a separate template author or claim that the source has no prior history.

## Website privacy boundary

The websites are presentation material, not a farm dashboard. Their source imports fonts from Google Fonts.
A font request exposes network metadata to Google even though Pulse does not collect a form entry.
The landing page uses mailto links. Email leaves Pulse through the user's mail service; the source shows no contact-form backend.
Hosting, access-log retention, and any analytics configuration require a live service check. The local source cannot prove those settings.
