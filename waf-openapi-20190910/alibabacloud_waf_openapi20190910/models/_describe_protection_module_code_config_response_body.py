# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionModuleCodeConfigResponseBody(DaraModel):
    def __init__(
        self,
        code_configs: str = None,
        request_id: str = None,
    ):
        # The specific configurations of region codes, represented as a string converted from a JSON array. Each element in the JSON array represents a type of region code and contains the following fields:
        # 
        # - **code**: Integer | The type of the region code. Valid values: **0** (region codes for regions inside the Chinese mainland) and **1** (region codes for regions outside the Chinese mainland).
        # 
        # - **name**: String | All region codes of this type. Multiple region codes are separated by commas (,). For more information about the specific meanings of region codes, see the descriptions below the **Response parameters** table.
        # 
        # - **env**: String | Indicates whether the region code is available. Valid values: **online** (available) and **offline** (unavailable).
        self.code_configs = code_configs
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_configs is not None:
            result['CodeConfigs'] = self.code_configs

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CodeConfigs') is not None:
            self.code_configs = m.get('CodeConfigs')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

