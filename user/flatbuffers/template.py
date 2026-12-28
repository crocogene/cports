pkgname = "flatbuffers"
# github's "latest" release: a post-release snapshot of v25.12.19 (03fffb2)
# tag: v25.12.19-2026-02-06-03fffb2 (dashes in the tag, underscores here;
# the version suffix grammar requires a dictionary word after each '_')
pkgver = "25.12.19_git20260206~03fffb2"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DFLATBUFFERS_BUILD_SHAREDLIB=ON",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
pkgdesc = "Memory efficient serialization library"
license = "Apache-2.0"
url = "https://flatbuffers.dev"
source = "https://github.com/google/flatbuffers/archive/refs/tags/v25.12.19-2026-02-06-03fffb2.tar.gz"
sha256 = "ccbce58684691de1e7d51f5e87786266b37d06ab66e9dfe2d0ec106fe50aace0"


@split("libs")
def _(self):
    self.subdesc = "runtime library"

    return ["usr/lib/libflatbuffers.so.*"]


@split("devel")
def _(self):
    return self.default_devel()
