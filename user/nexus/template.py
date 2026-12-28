pkgname = "nexus"
pkgver = "2025.05_git20261118"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_NXS_BUILD=OFF",
    "-DBUILD_NXS_EDIT=OFF",
    "-DBUILD_NXS_VIEW=OFF",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "corto",
    "eigen",
    "libomp-devel",
    "qt6-qtbase-devel",
    "vcglib",
]
pkgdesc = (
    "Library for creation and visualization of batched multiresolution meshes"
)
license = "GPL-3.0-only"
url = "https://github.com/cnr-isti-vclab/nexus"
source = f"{url}/archive/eff556347f9e79d98130265796d7c1c242824b3c.tar.gz"
sha256 = "e56a65c4372f1b3694647531240618836efd78e26697cc910d0342752c598ad9"
# no upstream test suite
options = ["!check"]
