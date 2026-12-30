pkgname = "tinygltf"
pkgver = "2.9.7"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_TESTING=ON",
    "-DTINYGLTF_BUILD_LOADER_EXAMPLE=OFF",
    "-DTINYGLTF_HEADER_ONLY=ON",
]
hostmakedepends = [
    "cmake",
    "ninja",
]
pkgdesc = "Header-only C++ glTF 2.0 loader library"
license = "MIT"
url = "https://github.com/syoyo/tinygltf"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "bf92fe53b86302f9415e77504ecd81a58659292ed04dffec873f5c71665046a0"


def post_install(self):
    self.install_license("LICENSE")
