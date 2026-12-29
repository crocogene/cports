pkgname = "nvdriver-firmware"
pkgver = "580.178.04"
pkgrel = 1
archs = ["x86_64"]
hostmakedepends = ["python"]
pkgdesc = "GSP firmware for nvdriver"
license = "custom:nvidia"
url = "https://github.com/nvdriver/nvdriver"
_nvrun = "NVIDIA-Linux-x86_64-580.196.11.run"
source = [
    f"https://github.com/nvdriver/nvdriver-firmware/releases/download/linux-v{pkgver}/nvidia-linux-x86_64-{pkgver}-firmware.tar.zst",
    f"!https://download.nvidia.com/XFree86/Linux-x86_64/580.196.11/{_nvrun}",
]
sha256 = [
    "90fb51959d7363dc9f6c9d2944a9a5f1e648b674ccd7b88a1b1649ff3bcc1919",
    "ffc99e852d31cc0d01d246a35374c8ff18035b4adb328ead4cd06ef878dac57e",
]
# binary firmware blobs; no test suite
options = ["!check", "!strip", "!lto", "!debug", "foreignelf", "execstack"]


def prepare(self):
    self.cp(self.sources_path / _nvrun, "nvrun.run")
    self.do("sh", "nvrun.run", "--extract-only", "--target", "nvrun-extract")
    # AD102 booter directory is shared by all Ada chips (AD102-AD107)
    self.cp(
        self.files_path / "extract_gsp_boot_ucode.py",
        "extract_gsp_boot_ucode.py",
    )
    self.do(
        "python3",
        "extract_gsp_boot_ucode.py",
        "--chip",
        "ad102",
        "--rm-object",
        "nvrun-extract/kernel-open/nvidia/nv-kernel.o_binary",
        "--out-dir",
        "booters",
    )


def install(self):
    self.install_license("licenses/LICENSE")
    self.install_files("booters/ad102/gsp", "usr/lib/firmware/nvidia/ad102")
    self.install_file(
        "files/firmware/gsp_ga10x.bin",
        "usr/lib/firmware/nvdriver/580.178.04",
    )
    self.install_file(
        "files/firmware/gsp_tu10x.bin",
        "usr/lib/firmware/nvdriver/580.178.04",
    )
