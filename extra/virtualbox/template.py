pkgname = "virtualbox"
pkgver = "7.2.24"
pkgrel = 2
archs = ["x86_64"]
hostmakedepends = [
    "acpica",
    # GNU as: clang's integrated assembler cannot assemble the GAS-isms in
    # the iPXE firmware sources (.struct, duplicate same-address labels);
    # iPXE's template passes -no-integrated-as and needs /usr/bin/as
    "binutils",
    # ships the glslangValidator binary
    "glslang-progs",
    # xmllint, used to validate the XIDL
    "libxml2-progs",
    # xsltproc, used to strip the XIDL documentation
    "libxslt-progs",
    "nasm",
    "perl",
    "pkgconf",
    "qt6-qttools",
    # provides the musl kmk/kmk_sed used to drive the build
    "virtualbox-kbuild",
    "yasm",
]
makedepends = [
    "curl-devel",
    "dbus-devel",
    # needed for the dinit service to validate
    "dinit-chimera",
    "docbook-xsl",
    "libcap-devel",
    "libglvnd-devel",
    "libpng-devel",
    "libslirp-devel",
    "libtpms-devel",
    "libvncserver-devel",
    "libvpx-devel",
    "libx11-devel",
    "libxcomposite-devel",
    "libxcursor-devel",
    "libxinerama-devel",
    "libxml2-devel",
    "libxmu-devel",
    "libxslt-devel",
    "libxt-devel",
    "linux-pam-devel",
    "lvm2-devel",
    "openssl4-devel",
    "opus-devel",
    "python-devel",
    "qt6-qtbase-devel",
    "qt6-qtscxml-devel",
    "qt6-qttools-devel",
    "sdl12-compat-devel",
    "sdl2-compat-devel",
    "sdl2_gfx-devel",
    "sdl2_image-devel",
    "sdl2_mixer-devel",
    "sdl2_net-devel",
    "sdl2_ttf-devel",
    "wayland-devel",
    "zlib-ng-compat-devel",
]
depends = [
    "hicolor-icon-theme",
]
pkgdesc = "General-purpose full virtualizer for x86 hardware"
license = "GPL-2.0-only AND CDDL-1.0"
url = "https://www.virtualbox.org"
source = f"https://download.virtualbox.org/virtualbox/{pkgver}/VirtualBox-{pkgver}.tar.bz2"
sha256 = "5edaf2571f419052470d2884ec38896867300b6314b2acf752591854c07c82d8"
file_modes = {
    "usr/lib/virtualbox/VirtualBoxVM": 0o4755,
    "usr/lib/virtualbox/VBoxHeadless": 0o4755,
    "usr/lib/virtualbox/VBoxNetDHCP": 0o4755,
    "usr/lib/virtualbox/VBoxNetAdpCtl": 0o4755,
    "usr/lib/virtualbox/VBoxNetNAT": 0o4755,
}
# some binaries do not build as PIE
hardening = ["!pie"]
# the build is host-only (kbuild); vbox.cfg and the pixmap are intentional
options = ["etcfiles", "!cross", "!lintpixmaps"]
# the ring-0 modules (VMMR0.r0, VBoxDTraceR0.r0) are relocated by the SUPR0
# loader at runtime, which implies text relocations and an executable stack
options += ["textrels", "execstack"]

# kbuild platform arch for x86_64; we only ever build natively
_vbox_arch = "amd64"
_vbox_binpath = f"out/linux.{_vbox_arch}/release/bin"
_vbox_username = "builder@chimera"


def configure(self):
    self.cp(self.files_path / "LocalConfig.kmk", ".")
    self.do(
        "./configure",
        "--disable-docs",
        "--enable-vnc",
        "--with-gcc=clang",
        "--with-g++=clang++",
        # force the system kBuild (branch 2 of check_kbuild): the in-tree
        # prebuilt kmk/kmk_sed are glibc binaries, and branch 1 only tests
        # executability, so it would "succeed" and then every kmk_sed
        # invocation would die at build time. /usr/bin/linux.amd64/kmk does
        # not exist (virtualbox-kbuild installs /usr/bin/kmk), so branch 1
        # fails and kmk/kmk_sed are taken from PATH; kmk then self-locates
        # its framework at /usr/share/kBuild (same r3692 build).
        "--with-kbuild=/usr",
        "--with-makeself=/bin/echo",
        "--disable-kmods",
        # no openjdk: without this, configure's auto-detection notices the
        # missing javac too late (after it would have disabled VBOX_WITH_JXPCOM)
        "--disable-java",
        "--nofatal",
    )


def build(self):
    env = {"USERNAME": _vbox_username}
    self.do(
        "sh",
        "-c",
        f". ./env.sh && kmk -j{self.make_jobs} all",
        env=env,
    )
    # the VNC extension pack is fully built and staged by the main
    # `kmk all` invocation; an extra `kmk -C src/VBox/ExtPacks/VNC`
    # would be redundant, and worse, it mis-resolves the top-relative
    # paths in the ccache-generated dependency files when invoked from
    # the subdirectory (No rule to make target 'src/VBox/ExtPacks/VNC/...')


def install(self):
    with self.pushd(_vbox_binpath):
        self.install_dir("usr/lib/virtualbox")
        self.install_dir("usr/share/virtualbox")

        # main launcher
        self.install_bin("VBox.sh", name="VBox")
        for f in (
            "VirtualBox",
            "VBoxManage",
            "VBoxHeadless",
            "VBoxBalloonCtrl",
        ):
            self.install_link(f"usr/bin/{f}", "VBox")

        # components
        for f in ("components", "dtrace", "ExtensionPacks", "tools"):
            self.install_files(f, "usr/lib/virtualbox")

        # libs
        self.install_file("*.so", "usr/lib/virtualbox", mode=0o755, glob=True)
        self.install_file("*.r0", "usr/lib/virtualbox", mode=0o644, glob=True)
        self.install_file("*.fd", "usr/lib/virtualbox", mode=0o644, glob=True)

        # setuid binaries
        for f in (
            "VirtualBoxVM",
            "VBoxHeadless",
            "VBoxNetDHCP",
            "VBoxNetAdpCtl",
            "VBoxNetNAT",
        ):
            self.install_file(f, "usr/lib/virtualbox", mode=0o4755)

        # regular binaries
        for f in (
            "VirtualBox",
            "VBoxManage",
            "VBoxSVC",
            "VBoxExtPackHelperApp",
            "VBoxBugReport",
            "VBoxCpuReport",
            "VBoxDTrace",
            "vboximg-mount",
            "VBoxVolInfo",
            "xpidl",
            "VBoxBalloonCtrl",
        ):
            self.install_file(f, "usr/lib/virtualbox", mode=0o755)

        # locales
        self.install_files("nls", "usr/share/virtualbox")

        # scripts
        for f in ("VBoxCreateUSBNode.sh", "VBoxSysInfo.sh"):
            self.install_file(f, "usr/share/virtualbox", mode=0o755)

        # icons and desktop
        dfp = self.cwd / "virtualbox.desktop"
        dfp.write_text(dfp.read_text().replace("Icon=VBox", "Icon=virtualbox"))
        self.install_file("virtualbox.desktop", "usr/share/applications")
        self.install_file("virtualbox.xml", "usr/share/mime/packages")
        # application icons in the hicolor theme, for every size the build
        # provides them at (used via the themed name in the desktop entry)
        for sz in (16, 20, 32, 40, 48, 64, 128):
            self.install_file(
                f"icons/{sz}x{sz}/virtualbox.png",
                f"usr/share/icons/hicolor/{sz}x{sz}/apps",
            )
        self.install_file(
            "icons/scalable/virtualbox.svg",
            "usr/share/icons/hicolor/scalable/apps",
        )
        # mime icons, for every size the build provides them at; the names
        # correspond to the icon attributes declared in virtualbox.xml
        for sz in (16, 20, 24, 32, 48, 64, 72, 96, 128, 256):
            for m in (
                "vbox",
                "vbox-extpack",
                "ova",
                "ovf",
                "vdi",
                "vmdk",
                "vhd",
                "hdd",
            ):
                self.install_file(
                    f"icons/{sz}x{sz}/virtualbox-{m}.png",
                    f"usr/share/icons/hicolor/{sz}x{sz}/mimetypes",
                )

        # configuration file
        self.install_dir("etc/vbox")
        (self.destdir / "etc/vbox/vbox.cfg").write_text(
            "INSTALL_DIR=/usr/lib/virtualbox\n"
        )

        # licenses
        for licp in sorted(self.srcdir.glob("COPYING*")):
            self.install_license(licp)

        # kernel modules to load at boot
        self.install_file(
            self.files_path / "virtualbox.conf", "usr/lib/modules-load.d"
        )

        # group
        self.install_sysusers(self.files_path / "sysusers.conf")

        # documentation
        self.install_file(
            self.files_path / "README.chimera", "usr/share/doc/virtualbox"
        )

        self.install_files("UnattendedTemplates", "usr/share/virtualbox")

        # guest additions (taken by the -guest subpackage)
        with self.pushd("additions"):
            for f in ("VBoxClient", "VBoxControl", "VBoxService"):
                self.install_bin(f)
            self.install_bin("mount.vboxsf")
            self.install_bin(
                self.srcdir
                / "src/VBox/Additions/x11/Installer/98vboxadd-xclient",
                name="VBoxClient-all",
            )
            self.install_file("pam_vbox.so", "usr/lib/security", mode=0o755)
            self.install_file(
                self.files_path / "virtualbox-guest.conf",
                "usr/lib/modules-load.d",
            )
            self.install_service(self.files_path / "vboxservice")
            self.install_file(
                self.files_path / "virtualbox-guest.udev",
                "usr/lib/udev/rules.d",
                name="60-virtualbox-guest.rules",
            )


def post_install(self):
    # host kernel module sources, built through ckms
    destp = f"usr/src/virtualbox-{pkgver}"
    self.install_dir(destp)
    for f in sorted((self.srcdir / _vbox_binpath / "src").iterdir()):
        if f.name == "do_dkms":
            continue
        self.install_files(f, destp)
    self.install_files(self.srcdir / "include", destp)
    self.install_file(
        self.files_path / "virtualbox.ckms.ini",
        destp,
        name="ckms.ini",
        template={"VERSION": pkgver},
    )
    self.install_file(
        self.files_path / "virtualbox.udev",
        "usr/lib/udev/rules.d",
        name="60-virtualbox.rules",
    )

    # guest kernel module sources, built through ckms
    gdestp = f"usr/src/virtualbox-guest-{pkgver}"
    self.install_dir(gdestp)
    for f in sorted(
        (self.srcdir / _vbox_binpath / "additions" / "src").iterdir()
    ):
        if f.name == "do_dkms":
            continue
        self.install_files(f, gdestp)
    self.install_file(
        self.files_path / "virtualbox-guest.ckms.ini",
        gdestp,
        name="ckms.ini",
        template={"VERSION": pkgver},
    )


@split("ckms")
def _(self):
    self.subdesc = "host kernel module sources"
    self.install_if = [self.parent, "ckms"]
    self.depends = [
        self.parent,
        "ckms",
        "gmake",
    ]

    return [f"usr/src/virtualbox-{pkgver}"]


@split("guest")
def _(self):
    self.subdesc = "guest utilities"

    return [
        "usr/bin/VBoxClient",
        "usr/bin/VBoxControl",
        "usr/bin/VBoxService",
        "usr/bin/VBoxClient-all",
        "usr/bin/mount.vboxsf",
        "usr/lib/security/pam_vbox.so",
        "usr/lib/dinit.d/vboxservice",
        "usr/lib/modules-load.d/virtualbox-guest.conf",
        "usr/lib/udev/rules.d/60-virtualbox-guest.rules",
    ]


@split("guest-ckms")
def _(self):
    self.subdesc = "guest kernel module sources"
    # only useful on systems that actually run the guest stack;
    # do not drag it in on every host together with virtualbox-ckms
    self.install_if = [self.with_pkgver("virtualbox-guest"), "ckms"]
    self.depends = [
        self.parent,
        "ckms",
        "gmake",
    ]

    return [f"usr/src/virtualbox-guest-{pkgver}"]
