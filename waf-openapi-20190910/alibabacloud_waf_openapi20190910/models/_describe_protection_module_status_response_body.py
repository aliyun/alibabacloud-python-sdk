# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionModuleStatusResponseBody(DaraModel):
    def __init__(
        self,
        module_status: int = None,
        request_id: str = None,
    ):
        # The enabling status of the protection feature module. Valid values:
        # 
        # - **0**: The feature module is disabled.
        # - **1**: The feature module is enabled.
        self.module_status = module_status
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.module_status is not None:
            result['ModuleStatus'] = self.module_status

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModuleStatus') is not None:
            self.module_status = m.get('ModuleStatus')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

