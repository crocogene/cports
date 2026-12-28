# must be synchronized with main/python
pkgname = "python-tkinter"
pkgver = "3.14.6"
_majver = pkgver[: pkgver.rfind(".")]
pkgrel = 1
build_style = "gnu_configure"
configure_args = [
    "--disable-shared",
    "--without-static-libpython",
    "--with-build-python=python" + _majver,
]
configure_gen = []
make_dir = "."
make_build_target = "sharedmods"
# avoid building Python as a make prerequisite
make_build_args = ["PYTHON_FOR_BUILD_DEPS="]
hostmakedepends = ["pkgconf"]
makedepends = [
    "libx11-devel",
    "python",
    "tk",
    "tk-devel",
]
depends = ["python", "tk"]
pkgdesc = "Tkinter GUI toolkit for Python 3"
license = "Python-2.0"
url = "https://python.org"
source = f"https://python.org/ftp/python/{pkgver}/Python-{pkgver}.tar.xz"
sha256 = "143b1dddefaec3bd2e21e3b839b34a2b7fb9842272883c576420d605e9f30c63"
# must be synchronized with main/python/template.py
tool_flags = {"LDFLAGS": ["-Wl,-z,stack-size=0x200000"]}
# FIXME must be synchronized with main/python/template.py
hardening = ["vis", "!cfi", "!int"]

if self.profile.cross:
    hostmakedepends += ["python"]


def init_configure(self):
    bigend = "yes" if (self.profile.endian == "big") else "no"
    self.configure_args.append("ax_cv_c_float_words_bigendian=" + bigend)
    self.env["CFLAGS_NODIST"] = self.get_cflags(shell=True)
    self.env["LDFLAGS_NODIST"] = self.get_ldflags(shell=True)


def post_patch(self):
    # disable installed Python extensions so sharedmods builds only _tkinter.
    dyldir = self.bldroot_path / f"usr/lib/python{_majver}/lib-dynload"
    mods = sorted({p.name.split(".")[0] for p in dyldir.glob("*.so")})
    (self.cwd / "Modules/Setup.local").write_text(
        "*disabled*\n" + "\n".join(mods) + "\n"
    )


def check(self):
    # run headless tests against the just-built _tkinter; use text-only ttk tests to avoid needing a display
    self.do(
        "python3",
        "-m",
        "test",
        "test_tcl",
        "test_ttk_textonly",
        env={"PYTHONPATH": f"{self.chroot_cwd}/Lib:{self.chroot_cwd}/Modules"},
    )


def install(self):
    lbase = f"usr/lib/python{_majver}"

    self.install_files("Lib/tkinter", lbase)
    self.install_file("Modules/_tkinter*.so", f"{lbase}/lib-dynload", glob=True)
    self.install_license("LICENSE")


def post_install(self):
    from cbuild.util import python

    python.precompile(self, f"usr/lib/python{_majver}")
