pkgname = "store"
pkgver = "2.5.0"
pkgrel = 0
build_style = "go"
make_build_args = ["-ldflags=-X main.version=v1.1.0", "./cmd/store"]
hostmakedepends = ["go"]
pkgdesc = "Dotfiles manager"
license = "MIT"
url = "https://github.com/cushycush/store"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "2cb5b5719194182b66013dd2a33fbd2fb2eaab42e4b821de035ad7b7d9f81b3f"


def post_build(self):
    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"store.{shell}", "w") as outf:
            self.do("build/store", "completion", shell, stdout=outf)


def post_install(self):
    self.install_license("LICENSE")
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"store.{shell}", shell)
