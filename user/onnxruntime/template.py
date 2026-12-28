pkgname = "onnxruntime"
pkgver = "1.32.0"
pkgrel = 1
build_style = "cmake"
configure_args = [
    "-Donnxruntime_BUILD_SHARED_LIB=ON",
    "-Donnxruntime_BUILD_UNIT_TESTS=ON",
    "-Donnxruntime_USE_FULL_PROTOBUF=ON",
    # use the host protoc so that cross builds do not need a target
    # protoc binary
    "-DONNX_CUSTOM_PROTOC_EXECUTABLE=/usr/bin/protoc",
    # mp11 headers come from boost-devel; the FetchContent override is
    # only consulted for the interface include directory
    "-DFETCHCONTENT_SOURCE_DIR_MP11=/usr",
]
# the optional-provider/plugin-EP tests and the LayerNorm axis test needed
# patches (musl + onnx 1.23 shape-inference behavior); keep the full check
# enabled to catch regressions
cmake_dir = "cmake"
hostmakedepends = [
    "cmake",
    "cpuinfo",
    "ninja",
    "onnx",
    "pkgconf",
    "protobuf-protoc",
]
makedepends = [
    "abseil-cpp-devel",
    "boost-devel",
    "cpuinfo-devel",
    "date-devel",
    "eigen",
    "flatbuffers",
    "flatbuffers-devel",
    "flatbuffers-devel-static",
    "flatbuffers-libs",
    "gtest",
    "gtest-devel",
    "ms-gsl",
    "nlohmann-json",
    "onnx-devel",
    "protobuf-devel",
    "re2-devel",
    "safeint",
]
pkgdesc = (
    "Cross-platform, high performance ML inferencing and training accelerator"
)
license = "MIT"
url = "https://github.com/microsoft/onnxruntime"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "8bb6dde72d89509b8c014a440bf113505d86af99e8f143da3de1a3feb8132561"
# NDEBUG must match the onnx package build: onnx's schema-debug tracker
# symbols (DbgOperatorSetTracker) only exist when built without NDEBUG,
# and onnxruntime's own schema statics reference them
tool_flags = {"CXXFLAGS": ["-DNDEBUG"]}
# onnxruntime pins third-party dependencies in cmake/deps.txt and normally
# fetches them at configure time. Builds run without network access, and the
# cmake build style configures FetchContent with
# FETCHCONTENT_FULLY_DISCONNECTED=ON and
# FETCHCONTENT_TRY_FIND_PACKAGE_MODE=ALWAYS, so every dependency must come
# from the system (or boost-devel for the mp11 headers).
# protobuf's exported cmake config does not work in cross builds (see
# main/protobuf); build natively for each architecture
options = ["!cross"]


@split("devel")
def _(self):
    return self.default_devel()


def post_install(self):
    self.install_license("LICENSE")
    self.install_file("ThirdPartyNotices.txt", "usr/share/licenses/onnxruntime")
