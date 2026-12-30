pkgname = "ms-gsl"
# onnxruntime's cmake uses find_package(Microsoft.GSL 4.0), and GSL's
# cmake config version files use SameMajorVersion semantics, so a 5.x
# system GSL can never satisfy it; stay on the 4.x series (ORT's pin)
pkgver = "4.2.1"
pkgrel = 0
build_style = "cmake"
configure_args = [
    # the test suite needs a gtest_main.pc, which Chimera's gtest-devel
    # does not ship; upstream would fall back to cloning googletest
    "-DGSL_TEST=OFF",
]
hostmakedepends = ["cmake", "ninja"]
pkgdesc = "Microsoft Guidelines Support Library"
license = "MIT"
url = "https://github.com/microsoft/GSL"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d959f1cb8bbb9c94f033ae5db60eaf5f416be1baa744493c32585adca066fe1f"
# header-only library, nothing to run
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
