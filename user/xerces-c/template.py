pkgname = "xerces-c"
pkgver = "3.3.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_SHARED_LIBS=ON",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
pkgdesc = "Validating XML parser library"
license = "Apache-2.0"
url = "https://xerces.apache.org/xerces-c"
source = f"https://archive.apache.org/dist/xerces/c/3/sources/xerces-c-{pkgver}.tar.gz"
sha256 = "9555f1d06f82987fbb4658862705515740414fd34b4db6ad2ed76a2dc08d3bde"
# xerces relies on signed integer overflow in some internal paths
# (e.g. hashing); the trap-based ubsan integer hardening SIGILLs on it
hardening = ["!int"]


@split("devel")
def _(self):
    return self.default_devel()
