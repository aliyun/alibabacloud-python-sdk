# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetAclAuthInfoRequest(DaraModel):
    def __init__(
        self,
        action_type: str = None,
        body: List[str] = None,
        object_type: str = None,
        schema_name: str = None,
    ):
        # The operation to be checked. Valid values: SELECT and DESCRIBE.
        # 
        # This parameter is required.
        self.action_type = action_type
        # The array of object names for which permissions need to be checked. The objects in the array must belong to the same project, schema, and object type.
        self.body = body
        # The object type to be checked. Valid values: TABLE, FUNCTION, and RESOURCE.
        # 
        # This parameter is required.
        self.object_type = object_type
        # The name of the schema to which the object belongs.
        self.schema_name = schema_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_type is not None:
            result['actionType'] = self.action_type

        if self.body is not None:
            result['body'] = self.body

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actionType') is not None:
            self.action_type = m.get('actionType')

        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        return self

