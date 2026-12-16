# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDataQualityScanRunRequest(DaraModel):
    def __init__(
        self,
        id: int = None,
    ):
        # The ID of the data quality scan run. This parameter is required. You can obtain the ID from the PageInfo.DataQualityScanRuns[].Id parameter returned by the [ListDataQualityScanRuns](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListDataQualityScanRuns) operation.
        self.id = id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        return self

