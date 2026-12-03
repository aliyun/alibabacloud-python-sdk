# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class DescribeWorkgroupsResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
        workgroups: main_models.DescribeWorkgroupsResponseBodyWorkgroups = None,
    ):
        # The page number of the workgroup list.
        self.page_number = page_number
        # The number of entries per page for a paged query. Maximum value: 50. Default value: 10.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of workgroups.
        self.total_count = total_count
        self.workgroups = workgroups

    def validate(self):
        if self.workgroups:
            self.workgroups.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        if self.workgroups is not None:
            result['Workgroups'] = self.workgroups.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        if m.get('Workgroups') is not None:
            temp_model = main_models.DescribeWorkgroupsResponseBodyWorkgroups()
            self.workgroups = temp_model.from_map(m.get('Workgroups'))

        return self

class DescribeWorkgroupsResponseBodyWorkgroups(DaraModel):
    def __init__(
        self,
        workgroup: List[main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroup] = None,
    ):
        self.workgroup = workgroup

    def validate(self):
        if self.workgroup:
            for v1 in self.workgroup:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Workgroup'] = []
        if self.workgroup is not None:
            for k1 in self.workgroup:
                result['Workgroup'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.workgroup = []
        if m.get('Workgroup') is not None:
            for k1 in m.get('Workgroup'):
                temp_model = main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroup()
                self.workgroup.append(temp_model.from_map(k1))

        return self

class DescribeWorkgroupsResponseBodyWorkgroupsWorkgroup(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        status: str = None,
        tags: main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupTags = None,
        warnings: main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarnings = None,
        workgroup_id: str = None,
    ):
        self.description = description
        self.name = name
        self.status = status
        self.tags = tags
        self.warnings = warnings
        self.workgroup_id = workgroup_id

    def validate(self):
        if self.tags:
            self.tags.validate()
        if self.warnings:
            self.warnings.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.warnings is not None:
            result['Warnings'] = self.warnings.to_map()

        if self.workgroup_id is not None:
            result['WorkgroupId'] = self.workgroup_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tags') is not None:
            temp_model = main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('Warnings') is not None:
            temp_model = main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarnings()
            self.warnings = temp_model.from_map(m.get('Warnings'))

        if m.get('WorkgroupId') is not None:
            self.workgroup_id = m.get('WorkgroupId')

        return self

class DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarnings(DaraModel):
    def __init__(
        self,
        warning: List[main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarningsWarning] = None,
    ):
        self.warning = warning

    def validate(self):
        if self.warning:
            for v1 in self.warning:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Warning'] = []
        if self.warning is not None:
            for k1 in self.warning:
                result['Warning'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.warning = []
        if m.get('Warning') is not None:
            for k1 in m.get('Warning'):
                temp_model = main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarningsWarning()
                self.warning.append(temp_model.from_map(k1))

        return self

class DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarningsWarning(DaraModel):
    def __init__(
        self,
        source_ids: main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarningsWarningSourceIds = None,
        warning_type: str = None,
    ):
        self.source_ids = source_ids
        self.warning_type = warning_type

    def validate(self):
        if self.source_ids:
            self.source_ids.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_ids is not None:
            result['SourceIds'] = self.source_ids.to_map()

        if self.warning_type is not None:
            result['WarningType'] = self.warning_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SourceIds') is not None:
            temp_model = main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarningsWarningSourceIds()
            self.source_ids = temp_model.from_map(m.get('SourceIds'))

        if m.get('WarningType') is not None:
            self.warning_type = m.get('WarningType')

        return self

class DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupWarningsWarningSourceIds(DaraModel):
    def __init__(
        self,
        source_id: List[str] = None,
    ):
        self.source_id = source_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_id is not None:
            result['SourceId'] = self.source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        return self

class DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupTags(DaraModel):
    def __init__(
        self,
        tag: List[main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupTagsTag] = None,
    ):
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupTagsTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeWorkgroupsResponseBodyWorkgroupsWorkgroupTagsTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

