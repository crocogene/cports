pkgname = "python-pywhispercpp"
pkgver = "1.5.1"
pkgrel = 1
build_style = "python_pep517"
# the manylinux wheels get the bundled libraries' NEEDED entries
# rewritten to $ORIGIN by auditwheel, which a plain source build does
# not go through; make the linker embed the rpath directly instead so
# the extension resolves libwhisper/ggml next to itself in site-packages
make_build_env = {
    "CMAKE_ARGS": "-DCMAKE_BUILD_WITH_INSTALL_RPATH=ON -DCMAKE_INSTALL_RPATH=$ORIGIN",
}
hostmakedepends = [
    "cmake",
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
depends = [
    "python-numpy",
    "python-platformdirs",
    "python-requests",
    "python-tqdm",
]
pkgdesc = "Python bindings for whisper.cpp"
license = "MIT"
url = "https://github.com/absadiki/pywhispercpp"
source = f"$(PYPI_SITE)/p/pywhispercpp/pywhispercpp-{pkgver}.tar.gz"
sha256 = "5df897e5dd9d9f16804fc937bd85b9f5880a0b29a55f8843585e0e03d76195e5"
# the suites download ggml models from the network
options = ["!check"]


def prepare(self):
    # setup() never passes a version; upstream releases get theirs from
    # setuptools_scm, and the stale scm egg-info carried by the sdist
    # makes setuptools fall back to 0.0.0. Pin the version instead and
    # drop the egg-info so it is regenerated cleanly.
    (self.cwd / "setup.cfg").write_text(f"[metadata]\nversion = {pkgver}\n")
    self.do("rm", "-rf", "pywhispercpp.egg-info")

    # the [build-system] entry pins helpers we do not use: setup.py falls
    # back to make when the ninja module is missing, repairwheel only
    # touches Windows wheels and setuptools_scm is never imported
    pyproject = self.cwd / "pyproject.toml"
    pyproject.write_text(
        pyproject.read_text()
        .replace('    "ninja",\n', "")
        .replace('    "cmake>=3.12",\n', "")
        .replace('    "repairwheel",\n', "")
        .replace('    "wheel",\n', "")
        .replace('"setuptools-scm>=8"', '"wheel"')
    )

    # cmake 4.x removed compatibility with cmake_minimum_required < 3.5;
    # the vendored whisper.cpp, ggml and pybind11 all ask for >= 3.5
    cmakelists = self.cwd / "CMakeLists.txt"
    cmakelists.write_text(
        cmakelists.read_text().replace(
            "cmake_minimum_required(VERSION 3.4...3.18)",
            "cmake_minimum_required(VERSION 3.18)",
        )
    )

    # ggml uses errno without including <cerrno>, which musl does not
    # provide transitively
    gguf = self.cwd / "whisper.cpp/ggml/src/gguf.cpp"
    gguf.write_text("#include <cerrno>\n\n" + gguf.read_text())


def post_install(self):
    self.install_license("LICENSE")

    # cmake installs the ggml/whisper libraries as byte-copies of one
    # another (libfoo.so, libfoo.so.N, libfoo.so.N.M.K), so the package
    # would provide every SONAME three times over and conflict with
    # itself in apk; restore the usual real-file-plus-symlinks layout
    for d in (self.destdir / "usr/lib").glob("python3.*/site-packages"):
        for lib in ["libggml-base", "libggml-cpu", "libggml", "libwhisper"]:
            files = sorted(d.glob(f"{lib}.so*"))
            if len(files) < 2:
                continue
            # the fully versioned copy is the real file
            real = files[-1]
            for f in files[:-1]:
                f.unlink()
                f.symlink_to(real.name)
