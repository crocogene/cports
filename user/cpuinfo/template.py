pkgname = "cpuinfo"
# no tagged releases upstream; tracks the latest master commit (the same
# Linux fixes onnxruntime applies to its own pin are carried as patches and
# have been validated against this revision)
pkgver = "0.0.1_git20261204"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCPUINFO_LIBRARY_TYPE=shared",
    "-DCPUINFO_BUILD_TOOLS=OFF",
    "-DCPUINFO_BUILD_UNIT_TESTS=ON",
    "-DCPUINFO_BUILD_MOCK_TESTS=OFF",
    "-DCPUINFO_BUILD_BENCHMARKS=OFF",
    # the tests link bare gtest/gtest_main, resolved from the system
    "-DUSE_SYSTEM_GOOGLETEST=ON",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["gtest-devel"]
pkgdesc = "CPU feature and topology detection library"
license = "BSD-3-Clause"
url = "https://github.com/pytorch/cpuinfo"
source = "https://github.com/pytorch/cpuinfo/archive/0d9e8c783663a96e299a6d9ee5ae5bb5ed96e07a.tar.gz"
sha256 = "5df2d76b52acb005e5b8df27fccbf7e4848a45f14bb21d1f85c2f77e4684038c"


@split("devel")
def _(self):
    # the cmake config installs to the nonstandard usr/share/cpuinfo
    def extra():
        self.take("usr/share/cpuinfo")

    return self.default_devel(extra=extra)


def post_install(self):
    self.install_license("LICENSE")
