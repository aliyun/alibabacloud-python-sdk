# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListPluginSupportKernelStatusRequest(DaraModel):
    def __init__(
        self,
        kernel: str = None,
        os: str = None,
    ):
        # The kernel version of the operating system.
        self.kernel = kernel
        # The operating system.
        self.os = os

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kernel is not None:
            result['Kernel'] = self.kernel

        if self.os is not None:
            result['Os'] = self.os

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Kernel') is not None:
            self.kernel = m.get('Kernel')

        if m.get('Os') is not None:
            self.os = m.get('Os')

        return self

