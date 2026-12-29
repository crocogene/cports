pkgname = "eigen"
pkgver = "5.0.1"
pkgrel = 1
build_style = "cmake"
# eigen 5 defaults these to ON for standalone builds; the package is
# header-only and should not carry blas/lapack static archives or docs
configure_args = [
    "-DEIGEN_BUILD_BLAS=OFF",
    "-DEIGEN_BUILD_LAPACK=OFF",
    "-DEIGEN_BUILD_DEMOS=OFF",
    "-DEIGEN_BUILD_DOC=OFF",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
pkgdesc = "C++ template library for linear algebra"
license = "MPL-2.0 AND BSD-3-Clause AND Minpack AND Apache-2.0"
url = "https://gitlab.com/libeigen/eigen"
source = f"{url}/-/archive/{pkgver}/eigen-{pkgver}.tar.gz"
sha256 = "e9c326dc8c05cd1e044c71f30f1b2e34a6161a3b6ecf445d56b53ff1669e3dec"
# tests require autodiff
options = ["!check"]


def post_install(self):
    self.install_license("COPYING.BSD")
