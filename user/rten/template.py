pkgname = "rten"
pkgver = "0.28.0"
pkgrel = 0
build_style = "cargo"
# build only the CLI crate; the workspace has many members we do not ship
make_build_args = ["-p", "rten-cli"]
make_check_args = ["-p", "rten", "-p", "rten-cli"]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["rust-std"]
pkgdesc = "CLI for inspecting and running ONNX models with RTen"
license = "MIT OR Apache-2.0"
url = "https://github.com/robertknight/rten"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "46a3076542707a4ac4c90209c326c58a1b7336014be2329ef8f77bb3a9839aa0"


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "rten"))
    self.install_license("LICENSE-MIT.txt")
    self.install_license("LICENSE-APACHE.txt")
