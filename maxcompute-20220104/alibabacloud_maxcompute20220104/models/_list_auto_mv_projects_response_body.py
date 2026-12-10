# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListAutoMvProjectsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAutoMvProjectsResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of project configurations and the cursor pagination information.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. Provide this identifier when you troubleshoot call issues.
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

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListAutoMvProjectsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListAutoMvProjectsResponseBodyData(DaraModel):
    def __init__(
        self,
        data_list: List[main_models.ListAutoMvProjectsResponseBodyDataDataList] = None,
        marker: str = None,
        max_item: int = None,
    ):
        # The list of automatic materialized view configurations for the projects.
        self.data_list = data_list
        # The pagination cursor for the next page.
        self.marker = marker
        # The maximum number of records returned on the current page.
        self.max_item = max_item

    def validate(self):
        if self.data_list:
            for v1 in self.data_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['dataList'] = []
        if self.data_list is not None:
            for k1 in self.data_list:
                result['dataList'].append(k1.to_map() if k1 else None)

        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_list = []
        if m.get('dataList') is not None:
            for k1 in m.get('dataList'):
                temp_model = main_models.ListAutoMvProjectsResponseBodyDataDataList()
                self.data_list.append(temp_model.from_map(k1))

        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        return self

class ListAutoMvProjectsResponseBodyDataDataList(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        project: str = None,
        storage_size: int = None,
        system_grayscale: bool = None,
    ):
        # Indicates whether automatic materialized views are enabled.
        self.enable = enable
        # The name of the MaxCompute project.
        self.project = project
        # The storage quota for automatic materialized views, in GB. A value of -1 indicates that no quota is configured.
        self.storage_size = storage_size
        # **[Deprecated]** Do not rely on this field. This operation does not populate this field.
        self.system_grayscale = system_grayscale

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['enable'] = self.enable

        if self.project is not None:
            result['project'] = self.project

        if self.storage_size is not None:
            result['storageSize'] = self.storage_size

        if self.system_grayscale is not None:
            result['systemGrayscale'] = self.system_grayscale

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('storageSize') is not None:
            self.storage_size = m.get('storageSize')

        if m.get('systemGrayscale') is not None:
            self.system_grayscale = m.get('systemGrayscale')

        return self

