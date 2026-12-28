# Copyright 2025. WebPros International GmbH. All rights reserved.

import subprocess

from pleskdistup.common import action, dist


class AssertDistroIsCloudLinux8(action.CheckAction):
    def __init__(self) -> None:
        self.name = "checking if distro is CloudLinux 8"
        self.description = "You are running a distribution other than CloudLinux 8. The finalization stage can only be started on CloudLinux 8."

    def _do_check(self) -> bool:
        return dist.get_distro() == dist.CloudLinux("8")


class AssertRedHatKernelInstalled(action.CheckAction):
    def __init__(self) -> None:
        self.name = "checking if the Red Hat kernel is installed"
        self.description = """No Red Hat signed kernel is installed.
\tTo proceed with the conversion, install a kernel by running:
\t- 'yum install kernel kernel-tools kernel-tools-libs'
\tAfter installing the kernel fix the grub configuration by calling:
\t- `grub2-set-default 'CentOS Linux (newly_installed_kernel_version) 7 (Core)'`
\t- `grub2-mkconfig -o /boot/grub2/grub.cfg`
\t- `reboot`
"""

    def _do_check(self) -> bool:
        redhat_kernel_packages = subprocess.check_output(
            [
                "/usr/bin/rpm", "-q", "-a", "kernel", "kernel-rt"
            ], universal_newlines=True
        ).splitlines()
        return len(redhat_kernel_packages) > 0
