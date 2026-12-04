# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetFunctionInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetFunctionInfoResponseBodyData = None,
        request_id: str = None,
    ):
        # The metadata of the objective function.
        self.data = data
        # The request ID of the call. You can use this ID to query request logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetFunctionInfoResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetFunctionInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        class_: str = None,
        creation_time: int = None,
        display_name: str = None,
        name: str = None,
        owner: str = None,
        resources: str = None,
        schema: str = None,
    ):
        # The class path that implements the function.
        self.class_ = class_
        # The creation time of the function. The value is a UNIX timestamp in milliseconds.
        self.creation_time = creation_time
        # The display name that consists of the project, schema, and function name.
        self.display_name = display_name
        # The function name.
        self.name = name
        # The account identifier of the object owner.
        self.owner = owner
        # The list of full names of resources referenced by the function, returned as strings.
        self.resources = resources
        # The name of the target schema.
        self.schema = schema

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.class_ is not None:
            result['class'] = self.class_

        if self.creation_time is not None:
            result['creationTime'] = self.creation_time

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.name is not None:
            result['name'] = self.name

        if self.owner is not None:
            result['owner'] = self.owner

        if self.resources is not None:
            result['resources'] = self.resources

        if self.schema is not None:
            result['schema'] = self.schema

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('class') is not None:
            self.class_ = m.get('class')

        if m.get('creationTime') is not None:
            self.creation_time = m.get('creationTime')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('resources') is not None:
            self.resources = m.get('resources')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        return self

