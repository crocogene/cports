pkgname = "levmar"
pkgver = "2.6.1"
pkgrel = 0
build_style = "cmake"
configure_args = [
    # meshlab's vendored build uses the self-contained solver as well
    "-DHAVE_LAPACK=OFF",
    "-DBUILD_DEMO=OFF",
]
hostmakedepends = [
    "cmake",
    "ninja",
]
pkgdesc = "Levenberg-Marquardt least squares minimization library"
license = "GPL-2.0-only"
url = "https://github.com/alemuntoni/levmar"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "6942d62cac8a05e0c576bc1ed82ab008a6314c3cdde31bcf64dd61812618d5cb"
# no test targets upstream
options = ["!check"]
