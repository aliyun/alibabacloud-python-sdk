# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetAclAuthInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAclAuthInfoResponseBodyData = None,
        request_id: str = None,
    ):
        # The object permission check results and the total number of results.
        self.data = data
        # The request ID, which can be used to locate server-side call logs.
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
            temp_model = main_models.GetAclAuthInfoResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetAclAuthInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        result: List[main_models.GetAclAuthInfoResponseBodyDataResult] = None,
        total_count: int = None,
    ):
        # The page number of the results, which is fixed to 1.
        self.page_number = page_number
        # The number of objects returned for this permission check.
        self.page_size = page_size
        # The list of permission check results for the specified objects.
        self.result = result
        # The total number of results returned for this permission check.
        self.total_count = total_count

    def validate(self):
        if self.result:
            for v1 in self.result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        result['result'] = []
        if self.result is not None:
            for k1 in self.result:
                result['result'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        self.result = []
        if m.get('result') is not None:
            for k1 in m.get('result'):
                temp_model = main_models.GetAclAuthInfoResponseBodyDataResult()
                self.result.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class GetAclAuthInfoResponseBodyDataResult(DaraModel):
    def __init__(
        self,
        action_type: str = None,
        is_granted: bool = None,
        object_name: str = None,
        object_type: str = None,
    ):
        # The operation to be checked. Valid values: SELECT and DESCRIBE.
        self.action_type = action_type
        # Indicates whether the caller has the permissions for the specified operation. A value of true indicates that the caller is authorized. A value of false indicates that the caller is not authorized.
        self.is_granted = is_granted
        # The name of the checked object.
        self.object_name = object_name
        # The object type to be checked. Valid values: TABLE, FUNCTION, and RESOURCE.
        self.object_type = object_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_type is not None:
            result['actionType'] = self.action_type

        if self.is_granted is not None:
            result['isGranted'] = self.is_granted

        if self.object_name is not None:
            result['objectName'] = self.object_name

        if self.object_type is not None:
            result['objectType'] = self.object_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actionType') is not None:
            self.action_type = m.get('actionType')

        if m.get('isGranted') is not None:
            self.is_granted = m.get('isGranted')

        if m.get('objectName') is not None:
            self.object_name = m.get('objectName')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        return self

