pkgname = "onnx"
pkgver = "1.24.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_SHARED_LIBS=ON",
    "-DONNX_USE_PROTOBUF_SHARED_LIBS=ON",
    "-DONNX_GEN_PB_TYPE_STUBS=OFF",
    "-DONNX_HARDENING=ON",
    "-DONNX_BUILD_TESTS=ON",
    "-DONNX_CUSTOM_PROTOC_EXECUTABLE=/usr/bin/protoc",
]
hostmakedepends = ["cmake", "ninja", "protobuf-protoc", "python"]
makedepends = ["abseil-cpp-devel", "gtest-devel", "protobuf-devel"]
pkgdesc = "Open Neural Network Exchange C++ library"
license = "Apache-2.0"
url = "https://onnx.ai"
source = f"https://github.com/onnx/onnx/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d3ff16e69f07de9ee1447a219cf13a8a7bc20037dacf96426c22f62d2bd2eb7f"
# NDEBUG disables onnx's debug-only schema registry assertion, which fires
# spuriously when onnxruntime lazily triggers schema registration
# (cbuild configures with CMAKE_BUILD_TYPE=None, so NDEBUG is not set
# otherwise); standard release-build behavior
tool_flags = {"CXXFLAGS": ["-DNDEBUG"]}
# protobuf's exported cmake config does not work in cross builds (see
# main/protobuf); build natively for each architecture
options = ["!cross"]


def pre_configure(self):
    # seed the system protobuf cmake config targets before onnx's own logic
    # runs; without them onnx falls back to a protobuf module lookup that
    # hardcodes paths relative to the protoc prefix
    (self.cwd / "protobuf_preload.cmake").write_text(
        "find_package(Protobuf CONFIG REQUIRED)\n"
    )
    # the project include hook runs as the last step of project(), after
    # languages are enabled, so protobuf's config (which pulls in absl and
    # Threads) resolves fine; the top-level includes hook would run before
    # that
    self.configure_args.append(
        f"-DCMAKE_PROJECT_INCLUDE={self.chroot_cwd / 'protobuf_preload.cmake'}"
    )


@split("devel")
def _(self):
    return self.default_devel()
