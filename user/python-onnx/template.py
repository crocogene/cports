pkgname = "python-onnx"
pkgver = "1.23.2"
pkgrel = 0
build_style = "python_pep517"
# only the python bindings are packaged; the C++ core is built statically
# into the wheel (ONNX_BUILD_PYTHON=ON, ONNX_INSTALL=OFF) with system
# protobuf and nanobind instead of the FetchContent defaults
make_build_args = [
    # upstream pins protobuf==6.31.1 in build-system requires, which we
    # do not satisfy (the build itself uses protoc, not python-protobuf)
    "--skip-dependency-check",
    "--config-setting",
    "cmake.define.nanobind_DIR=/usr/share/nanobind/cmake",
    "--config-setting",
    "cmake.define.ONNX_USE_PROTOBUF_SHARED_LIBS=ON",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "protobuf-protoc",
    "python-build",
    "python-installer",
    "python-scikit_build_core",
]
makedepends = [
    "abseil-cpp-devel",
    "protobuf-devel",
    "python-devel",
    "python-nanobind-devel",
]
depends = [
    "python",
    "python-ml_dtypes",
    "python-numpy",
    "python-protobuf",
    "python-typing_extensions",
]
checkdepends = [*depends]
pkgdesc = "Python library for the Open Neural Network Exchange (ONNX) format"
license = "Apache-2.0"
url = "https://onnx.ai"
source = f"https://github.com/onnx/onnx/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "2f23784e27d210a23b059a847c305e305034fb4a842fface3ff37283f85a2b40"
# python_pep517 doesn't pass a CMake toolchain to scikit-build-core
options = ["!cross"]


def check(self):
    from cbuild.util import python

    envpy = python.setup_wheel_venv(self, ".cbuild-checkenv")

    self.do(
        envpy,
        "-c",
        """\
import numpy as np
import onnx
from onnx import TensorProto, helper

node = helper.make_node("Add", ["a", "b"], ["c"])
graph = helper.make_graph(
    [node],
    "smoke-test",
    [
        helper.make_tensor_value_info(n, TensorProto.FLOAT, (2, 2))
        for n in ("a", "b")
    ],
    [helper.make_tensor_value_info("c", TensorProto.FLOAT, (2, 2))],
)
model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 18)])
onnx.checker.check_model(model)

a = np.ones((2, 2), np.float32)
b = np.full((2, 2), 2, np.float32)
res = onnx.reference.ReferenceEvaluator(model).run(None, {"a": a, "b": b})
assert np.array_equal(res[0], a + b)

print("onnx", onnx.__version__, "OK")
""",
        path=[envpy.parent],
    )
