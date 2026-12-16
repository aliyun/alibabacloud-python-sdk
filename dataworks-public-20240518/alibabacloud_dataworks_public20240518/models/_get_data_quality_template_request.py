# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDataQualityTemplateRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
    ):
        # The ID of the data quality rule template. You can use the `Id` returned when the template is created, or obtain it from `PageInfo.DataQualityTemplates[].Id` in the response of [ListDataQualityTemplates](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListDataQualityTemplates).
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

