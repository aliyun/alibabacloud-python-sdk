# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class GetServiceDictionaryRequest(DaraModel):
    def __init__(
        self,
        meta_keys: Dict[str, Any] = None,
        meta_type: str = None,
    ):
        # The metadata dictionary codes to query. The key of the object is the application ID (PID), and the value is a list of dictionary code strings to query for the application.
        self.meta_keys = meta_keys
        # The type of the dictionary to query. Valid values: `exception` (exception), `exceptionType` (exception type), `exceptionMessage` (exception message), `sql` (SQL statement), and `api` (API operation).
        # 
        # This parameter is required.
        self.meta_type = meta_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.meta_keys is not None:
            result['metaKeys'] = self.meta_keys

        if self.meta_type is not None:
            result['metaType'] = self.meta_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('metaKeys') is not None:
            self.meta_keys = m.get('metaKeys')

        if m.get('metaType') is not None:
            self.meta_type = m.get('metaType')

        return self

