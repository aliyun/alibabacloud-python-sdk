# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionModuleModeResponseBody(DaraModel):
    def __init__(
        self,
        mode: int = None,
        request_id: str = None,
    ):
        # The current protection pattern used by the protection module. The valid values and meanings of this parameter vary based on the **DefenseType** request parameter.
        # 
        # - If **DefenseType** is set to **waf** (the rule protection engine), valid values of **Mode**:
        # 
        #     - **0**: Block Mode.
        #     - **1**: alert mode.
        # 
        # - If **DefenseType** is set to **dld** (the deep learning engine), valid values of **Mode**:
        # 
        #     - **0**: alert mode.
        #     - **1**: Block Mode.
        # 
        # - If **DefenseType** is set to **ac_cc** (HTTP flood protection), valid values of **Mode**:
        # 
        #     - **0**: protection mode.
        #     - **1**: protection-emergency mode.
        # 
        # - If **DefenseType** is set to **antifraud** (data risk control), valid values of **Mode**:
        # 
        #     - **0**: alert mode.
        #     - **1**: Block Mode.
        #     - **2**: strict Block Mode.
        # 
        # - If **DefenseType** is set to **normalized** (proactive defense), valid values of **Mode**:
        # 
        #     - **0**: alert mode.
        #     - **1**: Block Mode.
        self.mode = mode
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['Mode'] = self.mode

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

