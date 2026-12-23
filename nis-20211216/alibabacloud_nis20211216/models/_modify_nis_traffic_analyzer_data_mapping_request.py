# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyNisTrafficAnalyzerDataMappingRequest(DaraModel):
    def __init__(
        self,
        mapping_id: str = None,
        mapping_name: str = None,
    ):
        # The ID of the data source mapping to be modified. You can obtain the ID by calling ListNisTrafficAnalyzerDataMappings.
        # 
        # This parameter is required.
        self.mapping_id = mapping_id
        # The new name of the mapping. If this parameter is omitted, is an empty string, or contains only whitespace characters, the original name remains unchanged. You cannot use these values to clear the name.
        self.mapping_name = mapping_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mapping_id is not None:
            result['MappingId'] = self.mapping_id

        if self.mapping_name is not None:
            result['MappingName'] = self.mapping_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MappingId') is not None:
            self.mapping_id = m.get('MappingId')

        if m.get('MappingName') is not None:
            self.mapping_name = m.get('MappingName')

        return self

