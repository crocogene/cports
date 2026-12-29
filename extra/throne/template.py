pkgname = "throne"
pkgver = "1.5.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_BUILD_TYPE=Release",
    f"-DINPUT_VERSION={pkgver}",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "qt6-qtbase-devel",
    "qt6-qttools-devel",
]
depends = [f"throne-core~{pkgver}"]
pkgdesc = "Qt based proxy configuration manager"
license = "GPL-3.0-only"
url = "https://github.com/throneproj/Throne"
source = [
    f"https://github.com/throneproj/Throne/archive/refs/tags/{pkgver}.tar.gz",
    # the rule-set is force-pushed daily, so pin to the latest commit at packaging time
    "https://github.com/throneproj/routeprofiles/archive/4e27a6f09de375fd8fdec59889265a9c79c310f8.zip",
]
source_paths = [
    ".",
    "routeprofiles-rule-set",
]
sha256 = [
    "2375876db7230c00ec0638a32fd84662d26b4bc90e422fccbbe1115cf493ab87",
    "7ae2bffe8da59ccae7e1fba64252d197a0ff8129471c9a112345c107a4e2e3e1",
]
# tests require network
options = ["!check"]


def post_extract(self):
    self.cp("routeprofiles-rule-set/srslist.h", "srslist.h")


def install(self):
    self.install_bin("build/Throne")
    self.install_file(
        self.files_path / "Throne.desktop",
        "usr/share/applications",
    )
    self.install_file(
        "res/public/Throne.png",
        "usr/share/icons/hicolor/512x512/apps",
        name="throne.png",
    )
