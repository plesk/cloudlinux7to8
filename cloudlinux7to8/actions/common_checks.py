# Copyright 2025. WebPros International GmbH. All rights reserved.

from pleskdistup.common import action, dist


class AssertDistroIsCloudLinux8(action.CheckAction):
    def __init__(self) -> None:
        self.name = "checking if distro is CloudLinux 8"
        self.description = "You are running a distribution other than CloudLinux 8. The finalization stage can only be started on CloudLinux 8."

    def _do_check(self) -> bool:
        return dist.get_distro() == dist.CloudLinux("8")
