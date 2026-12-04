# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListSchemasResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListSchemasResponseBodyData = None,
        request_id: str = None,
    ):
        # The list of schemas on the current page and the pagination information.
        self.data = data
        # The ID of the request. You can use the request ID to query request logs and troubleshoot issues.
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
            temp_model = main_models.ListSchemasResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListSchemasResponseBodyData(DaraModel):
    def __init__(
        self,
        marker: str = None,
        max_item: int = None,
        schemas: List[main_models.ListSchemasResponseBodyDataSchemas] = None,
    ):
        # The pagination cursor for the next page. An empty value indicates that there are no more pages for the current query.
        self.marker = marker
        # The number of entries returned on the current page.
        self.max_item = max_item
        # The list of schemas on the current page.
        self.schemas = schemas

    def validate(self):
        if self.schemas:
            for v1 in self.schemas:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        result['schemas'] = []
        if self.schemas is not None:
            for k1 in self.schemas:
                result['schemas'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        self.schemas = []
        if m.get('schemas') is not None:
            for k1 in m.get('schemas'):
                temp_model = main_models.ListSchemasResponseBodyDataSchemas()
                self.schemas.append(temp_model.from_map(k1))

        return self

class ListSchemasResponseBodyDataSchemas(DaraModel):
    def __init__(
        self,
        comment: str = None,
        creation_time: int = None,
        modified_time: int = None,
        name: str = None,
        owner: str = None,
        project_name: str = None,
        type: str = None,
    ):
        # The comment of the schema.
        self.comment = comment
        # The creation time of the schema. The value is a UNIX timestamp in milliseconds.
        self.creation_time = creation_time
        # The last modification time of the schema. The value is a UNIX timestamp in milliseconds.
        self.modified_time = modified_time
        # The name of the schema.
        self.name = name
        # The account identifier of the object owner.
        self.owner = owner
        # The name of the target MaxCompute project.
        self.project_name = project_name
        # The type of the schema.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['comment'] = self.comment

        if self.creation_time is not None:
            result['creationTime'] = self.creation_time

        if self.modified_time is not None:
            result['modifiedTime'] = self.modified_time

        if self.name is not None:
            result['name'] = self.name

        if self.owner is not None:
            result['owner'] = self.owner

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('creationTime') is not None:
            self.creation_time = m.get('creationTime')

        if m.get('modifiedTime') is not None:
            self.modified_time = m.get('modifiedTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

