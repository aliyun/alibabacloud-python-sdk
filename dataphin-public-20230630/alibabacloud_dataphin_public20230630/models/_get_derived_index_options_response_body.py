# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetDerivedIndexOptionsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetDerivedIndexOptionsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, check this code together with Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The available options for creating a derived metric under the current atomic metric and statistical period.
        self.data = data
        # The HTTP status code of the request. The business success depends on the Success field and the specific operation result.
        self.http_status_code = http_status_code
        # The result message of the request. If the request fails, check this message together with Code and RequestId to locate the issue.
        self.message = message
        # The trace ID of the request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the request is successful. If the value is false, check Code and Message. If the value is true, read Data.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetDerivedIndexOptionsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetDerivedIndexOptionsResponseBodyData(DaraModel):
    def __init__(
        self,
        parents: List[main_models.GetDerivedIndexOptionsResponseBodyDataParents] = None,
    ):
        # The candidate items grouped by source atomic metric. A native atomic metric corresponds to itself. A derived atomic metric must be configured separately for each source. Do not reuse candidate items across sources.
        self.parents = parents

    def validate(self):
        if self.parents:
            for v1 in self.parents:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Parents'] = []
        if self.parents is not None:
            for k1 in self.parents:
                result['Parents'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.parents = []
        if m.get('Parents') is not None:
            for k1 in m.get('Parents'):
                temp_model = main_models.GetDerivedIndexOptionsResponseBodyDataParents()
                self.parents.append(temp_model.from_map(k1))

        return self

class GetDerivedIndexOptionsResponseBodyDataParents(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        biz_conditions: List[main_models.GetDerivedIndexOptionsResponseBodyDataParentsBizConditions] = None,
        dimensions: List[main_models.GetDerivedIndexOptionsResponseBodyDataParentsDimensions] = None,
        display_name: str = None,
        name: str = None,
    ):
        # The ID of the source atomic metric in this group. Specify this value in Parents[].AtomicIndexId when creating or updating a derived metric. The source ID of a derived atomic metric may differ from the query input parameter.
        self.atomic_index_id = atomic_index_id
        # The available business conditions for this source. Select at most one condition when filtering is required. If the list is empty, omit BizConditionId for this source.
        self.biz_conditions = biz_conditions
        # The available dimensions and statistical paths for this source. You do not need to select a dimension for full-table statistics. The dimensions and roles selected for each source must be consistent.
        self.dimensions = dimensions
        # The Chinese name of the source atomic metric.
        self.display_name = display_name
        # The English name of the source atomic metric.
        self.name = name

    def validate(self):
        if self.biz_conditions:
            for v1 in self.biz_conditions:
                 if v1:
                    v1.validate()
        if self.dimensions:
            for v1 in self.dimensions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        result['BizConditions'] = []
        if self.biz_conditions is not None:
            for k1 in self.biz_conditions:
                result['BizConditions'].append(k1.to_map() if k1 else None)

        result['Dimensions'] = []
        if self.dimensions is not None:
            for k1 in self.dimensions:
                result['Dimensions'].append(k1.to_map() if k1 else None)

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        self.biz_conditions = []
        if m.get('BizConditions') is not None:
            for k1 in m.get('BizConditions'):
                temp_model = main_models.GetDerivedIndexOptionsResponseBodyDataParentsBizConditions()
                self.biz_conditions.append(temp_model.from_map(k1))

        self.dimensions = []
        if m.get('Dimensions') is not None:
            for k1 in m.get('Dimensions'):
                temp_model = main_models.GetDerivedIndexOptionsResponseBodyDataParentsDimensions()
                self.dimensions.append(temp_model.from_map(k1))

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class GetDerivedIndexOptionsResponseBodyDataParentsDimensions(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        model_id: int = None,
        name: str = None,
        paths: List[main_models.GetDerivedIndexOptionsResponseBodyDataParentsDimensionsPaths] = None,
    ):
        # The Chinese name of the dimension.
        self.display_name = display_name
        # The model ID of the candidate dimension. Use this ID together with the selected path and role under this dimension.
        self.model_id = model_id
        # The English name of the dimension.
        self.name = name
        # The available statistical paths for this dimension. Select one record and use Path and Role as a group. Do not concatenate them manually or mix roles from different paths.
        self.paths = paths

    def validate(self):
        if self.paths:
            for v1 in self.paths:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        result['Paths'] = []
        if self.paths is not None:
            for k1 in self.paths:
                result['Paths'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.paths = []
        if m.get('Paths') is not None:
            for k1 in m.get('Paths'):
                temp_model = main_models.GetDerivedIndexOptionsResponseBodyDataParentsDimensionsPaths()
                self.paths.append(temp_model.from_map(k1))

        return self

class GetDerivedIndexOptionsResponseBodyDataParentsDimensionsPaths(DaraModel):
    def __init__(
        self,
        path: str = None,
        role: str = None,
        role_display_name: str = None,
    ):
        # The original value of the statistical path. Pass this value as is to the Path parameter of the corresponding source and dimension.
        self.path = path
        # The English name of the dimension role. If the selected path has a role, pass this value as is to the Role parameter.
        self.role = role
        # The Chinese name of the dimension role. This value is for display purposes only and cannot be used as the Role parameter.
        self.role_display_name = role_display_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path is not None:
            result['Path'] = self.path

        if self.role is not None:
            result['Role'] = self.role

        if self.role_display_name is not None:
            result['RoleDisplayName'] = self.role_display_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('RoleDisplayName') is not None:
            self.role_display_name = m.get('RoleDisplayName')

        return self

class GetDerivedIndexOptionsResponseBodyDataParentsBizConditions(DaraModel):
    def __init__(
        self,
        biz_condition_id: int = None,
        display_name: str = None,
        name: str = None,
    ):
        # The ID of the business condition in this group. Specify this value in BizConditionId of the corresponding Parents element.
        self.biz_condition_id = biz_condition_id
        # The Chinese name of the business condition.
        self.display_name = display_name
        # The English name of the business condition.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

