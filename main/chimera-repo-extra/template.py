pkgname = "chimera-repo-extra"
pkgver = "0.1"
pkgrel = 0
archs = [
    "aarch64",
    "loongarch64",
    "ppc",
    "ppc64",
    "ppc64le",
    "riscv64",
    "x86_64",
]
build_style = "meta"
depends = [
    "chimera-repo-user",
    "chimera-repo-main",
]
pkgdesc = "Chimera extra repository"
license = "custom:meta"
url = "https://chimera-linux.org"
