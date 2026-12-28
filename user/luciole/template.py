pkgname = "luciole"
pkgver = "1.2.0"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dbuild_revision=v1.2.0",
    "-Dtests=enabled",
]
# Several tests share hardcoded /tmp paths and GLib's default context; run serially.
make_check_args = ["--num-processes", "1"]
# cbuild's default HOME is /tmp, which makes /tmp-inside-home breadcrumb tests fail.
make_check_env = {"HOME": "/var/tmp"}
hostmakedepends = [
    "dbus",
    "meson",
    "pkgconf",
    "python",
    "wayland-progs",
]
makedepends = [
    "acl-devel",
    "cairo-devel",
    "curl-devel",
    "fontconfig-devel",
    "freetype-devel",
    "gdk-pixbuf-devel",
    "harfbuzz-devel",
    "libarchive-devel",
    "libepoxy-devel",
    "libpng-devel",
    "librsvg-devel",
    "libwebp-devel",
    "libxkbcommon-devel",
    "libxml2-devel",
    "mesa-devel",
    "nlohmann-json",
    "pango-devel",
    "stb",
    "tomlplusplus-devel",
    "wayland-devel",
    "wayland-protocols",
    "xz-devel",
]
checkdepends = [
    "7zip",
    "bash",
    "ffmpeg",
    "ffmpegthumbnailer",
    "fonts-dejavu",
    "poppler",
]
# GVfs is required for Trash and network locations; glycin-loaders provides
# the image formats needed for previews (and exercised by the test suite).
depends = [
    "glycin-loaders",
    "gvfs",
    "hicolor-icon-theme",
    "shared-mime-info",
]
pkgdesc = "Native Wayland file manager with fast previews, tabs and split view"
license = "MIT"
url = "https://github.com/noctalia-dev/luciole"
source = f"{url}/releases/download/v{pkgver}/luciole-v{pkgver}.tar.gz"
sha256 = "2c6c80858ddfc7512be5df59e91c80ab926315ff26747c37e75395b1fdbbfed4"
# LTO miscompiles the injected libc++ compatibility shims in the test suite.
options = ["!lto"]


def post_install(self):
    # Meson already installs the MIT LICENSE into usr/share/licenses/luciole.
    self.install_license(
        "lib/assets/fonts/tabler-icons-license.txt", name="LICENSE.tabler"
    )
