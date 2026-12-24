# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DownloadGatewayProgramRequest(DaraModel):
    def __init__(
        self,
        dg_version: str = None,
        user_os: str = None,
    ):
        # The DG version.
        self.dg_version = dg_version
        # The operating system of the user.
        self.user_os = user_os

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dg_version is not None:
            result['DgVersion'] = self.dg_version

        if self.user_os is not None:
            result['UserOS'] = self.user_os

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DgVersion') is not None:
            self.dg_version = m.get('DgVersion')

        if m.get('UserOS') is not None:
            self.user_os = m.get('UserOS')

        return self

