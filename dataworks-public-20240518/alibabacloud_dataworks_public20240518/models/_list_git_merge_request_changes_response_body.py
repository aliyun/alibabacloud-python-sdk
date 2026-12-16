# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class ListGitMergeRequestChangesResponseBody(DaraModel):
    def __init__(
        self,
        paging_info: main_models.ListGitMergeRequestChangesResponseBodyPagingInfo = None,
        request_id: str = None,
    ):
        # The paging information.
        self.paging_info = paging_info
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.paging_info:
            self.paging_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.paging_info is not None:
            result['PagingInfo'] = self.paging_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PagingInfo') is not None:
            temp_model = main_models.ListGitMergeRequestChangesResponseBodyPagingInfo()
            self.paging_info = temp_model.from_map(m.get('PagingInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListGitMergeRequestChangesResponseBodyPagingInfo(DaraModel):
    def __init__(
        self,
        changes: List[main_models.ListGitMergeRequestChangesResponseBodyPagingInfoChanges] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of resources on the current page.
        self.changes = changes
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.changes:
            for v1 in self.changes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Changes'] = []
        if self.changes is not None:
            for k1 in self.changes:
                result['Changes'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.changes = []
        if m.get('Changes') is not None:
            for k1 in m.get('Changes'):
                temp_model = main_models.ListGitMergeRequestChangesResponseBodyPagingInfoChanges()
                self.changes.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListGitMergeRequestChangesResponseBodyPagingInfoChanges(DaraModel):
    def __init__(
        self,
        command: str = None,
        logical_name: str = None,
        name: str = None,
        object_id: str = None,
        op_type: str = None,
        original_name: str = None,
        original_path: str = None,
        path: str = None,
        root_directory: str = None,
    ):
        # The node command.
        self.command = command
        # The logical identifier of the object.
        self.logical_name = logical_name
        # The object name after the change.
        self.name = name
        # The UUID of the object. This parameter may be empty.
        self.object_id = object_id
        # The operation type. Valid values: Add, Modify, Delete, and Rename.
        self.op_type = op_type
        # The original object name.
        self.original_name = original_name
        # The original path.
        self.original_path = original_path
        # The path after the change.
        self.path = path
        # The root directory of the scenario to which the object belongs.
        self.root_directory = root_directory

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command

        if self.logical_name is not None:
            result['LogicalName'] = self.logical_name

        if self.name is not None:
            result['Name'] = self.name

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.op_type is not None:
            result['OpType'] = self.op_type

        if self.original_name is not None:
            result['OriginalName'] = self.original_name

        if self.original_path is not None:
            result['OriginalPath'] = self.original_path

        if self.path is not None:
            result['Path'] = self.path

        if self.root_directory is not None:
            result['RootDirectory'] = self.root_directory

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('LogicalName') is not None:
            self.logical_name = m.get('LogicalName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('OpType') is not None:
            self.op_type = m.get('OpType')

        if m.get('OriginalName') is not None:
            self.original_name = m.get('OriginalName')

        if m.get('OriginalPath') is not None:
            self.original_path = m.get('OriginalPath')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('RootDirectory') is not None:
            self.root_directory = m.get('RootDirectory')

        return self

