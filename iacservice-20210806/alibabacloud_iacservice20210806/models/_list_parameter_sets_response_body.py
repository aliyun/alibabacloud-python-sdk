# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_iacservice20210806 import models as main_models
from darabonba.model import DaraModel

class ListParameterSetsResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        parameter_sets: List[main_models.ListParameterSetsResponseBodyParameterSets] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries to return on each page. Default value: 20. Minimum value: 1. Maximum value: 200.
        self.page_size = page_size
        # The parameter sets.
        self.parameter_sets = parameter_sets
        # The request ID.
        self.request_id = request_id
        # The total number of records.
        self.total_count = total_count

    def validate(self):
        if self.parameter_sets:
            for v1 in self.parameter_sets:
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

        result['parameterSets'] = []
        if self.parameter_sets is not None:
            for k1 in self.parameter_sets:
                result['parameterSets'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        self.parameter_sets = []
        if m.get('parameterSets') is not None:
            for k1 in m.get('parameterSets'):
                temp_model = main_models.ListParameterSetsResponseBodyParameterSets()
                self.parameter_sets.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListParameterSetsResponseBodyParameterSets(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        deletion_protection: bool = None,
        description: str = None,
        name: str = None,
        parameter_set_id: str = None,
        parameters: List[main_models.ListParameterSetsResponseBodyParameterSetsParameters] = None,
        relation_list: List[main_models.ListParameterSetsResponseBodyParameterSetsRelationList] = None,
    ):
        # The creation time. The time is displayed in UTC in the ISO 8601 format: YYYY-MM-DDTHH:mm:ssZ.
        self.create_time = create_time
        # Specifies whether deletion protection is enabled.
        self.deletion_protection = deletion_protection
        # The description of the parameter set.
        self.description = description
        # The name of the parameter set.
        self.name = name
        # The ID of the parameter set.
        self.parameter_set_id = parameter_set_id
        # The content of the parameter set.
        self.parameters = parameters
        # The association relationships.
        self.relation_list = relation_list

    def validate(self):
        if self.parameters:
            for v1 in self.parameters:
                 if v1:
                    v1.validate()
        if self.relation_list:
            for v1 in self.relation_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.deletion_protection is not None:
            result['deletionProtection'] = self.deletion_protection

        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        if self.parameter_set_id is not None:
            result['parameterSetId'] = self.parameter_set_id

        result['parameters'] = []
        if self.parameters is not None:
            for k1 in self.parameters:
                result['parameters'].append(k1.to_map() if k1 else None)

        result['relationList'] = []
        if self.relation_list is not None:
            for k1 in self.relation_list:
                result['relationList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('deletionProtection') is not None:
            self.deletion_protection = m.get('deletionProtection')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('parameterSetId') is not None:
            self.parameter_set_id = m.get('parameterSetId')

        self.parameters = []
        if m.get('parameters') is not None:
            for k1 in m.get('parameters'):
                temp_model = main_models.ListParameterSetsResponseBodyParameterSetsParameters()
                self.parameters.append(temp_model.from_map(k1))

        self.relation_list = []
        if m.get('relationList') is not None:
            for k1 in m.get('relationList'):
                temp_model = main_models.ListParameterSetsResponseBodyParameterSetsRelationList()
                self.relation_list.append(temp_model.from_map(k1))

        return self

class ListParameterSetsResponseBodyParameterSetsRelationList(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        resource_id: str = None,
        resource_type: str = None,
    ):
        # The creation time. The time is displayed in UTC in the ISO 8601 format: YYYY-MM-DDTHH:mm:ssZ.
        self.create_time = create_time
        # The ID of the resource. If the resource type is ModuleVersion, the ID is concatenated in the <moduleId>-<moduleversion> format, such as mod-34535345df123fr-v3.
        self.resource_id = resource_id
        # The type of the resource. Valid values:
        # 
        # - Module: template
        # - ModuleVersion: template version
        # - Task: node
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        return self

class ListParameterSetsResponseBodyParameterSetsParameters(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        secret: bool = None,
        status: str = None,
        type: str = None,
        value: Any = None,
    ):
        # The description of the parameter.
        self.description = description
        # The name of the parameter.
        self.name = name
        # Specifies whether the parameter is confidential. Confidential parameters are hidden in API responses and the console, and are encrypted for storage.
        self.secret = secret
        # The status of the parameter. Valid values:
        # 
        # - HAS_VALUE: A specific value is defined. This is the default value.
        # 
        # - EXPLICIT_NULL: The value is explicitly set to null.
        self.status = status
        # The type of the parameter. Valid values: string, number, bool, map(string), and list(string).
        self.type = type
        # The value of the parameter.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        if self.secret is not None:
            result['secret'] = self.secret

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('secret') is not None:
            self.secret = m.get('secret')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

