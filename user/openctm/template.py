pkgname = "openctm"
pkgver = "1.0.3_git20250430"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
pkgdesc = (
    "File format, library and tool set for compression of 3D triangle meshes"
)
license = "Zlib"
url = "https://github.com/Danny02/OpenCTM"
source = f"{url}/archive/9021bc220f47693005699c1a69e7b404c0f39677.tar.gz"
sha256 = "a35b00975cfedefe6deba4fc55936c268c643b3843c2b582f0f527b2a3b11af7"
# no upstream test suite
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
