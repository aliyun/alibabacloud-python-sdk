# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryContextModelRequest(DaraModel):
    def __init__(
        self,
        query: str = None,
    ):
        # The SPL query statement. This parameter is required and cannot be an empty string. Otherwise, a 400 error is returned. It uses .umodel as the data source to query the element definitions of the model. Pipeline operations such as where, project, and limit are supported. Example: .umodel | where kind = \"log_set\" | limit 50.
        # 
        # This parameter is required.
        self.query = query

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.query is not None:
            result['query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('query') is not None:
            self.query = m.get('query')

        return self

