# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_paistudio20220112 import models as main_models
from darabonba.model import DaraModel

class ListStorageAccessPointsResponseBody(DaraModel):
    def __init__(
        self,
        access_points: List[main_models.ListStorageAccessPointsResponseBodyAccessPoints] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The access point options for the specified role in the target file system.
        # 
        # This parameter is required.
        self.access_points = access_points
        # Always returns the actual page number used. If the page number exceeds the last page, the list is empty, but TotalCount still represents the total number of matched items.
        self.page_number = page_number
        # Always returns the actual page size used, which may be greater than the actual number of entries returned on the current page.
        self.page_size = page_size
        # The unique identifier of the request, which is used to locate and troubleshoot issues.
        # 
        # This parameter is required.
        self.request_id = request_id
        # The total number of access points for which the role has mount permissions and that match the keyword.
        # 
        # This parameter is required.
        self.total_count = total_count

    def validate(self):
        if self.access_points:
            for v1 in self.access_points:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AccessPoints'] = []
        if self.access_points is not None:
            for k1 in self.access_points:
                result['AccessPoints'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.access_points = []
        if m.get('AccessPoints') is not None:
            for k1 in m.get('AccessPoints'):
                temp_model = main_models.ListStorageAccessPointsResponseBodyAccessPoints()
                self.access_points.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListStorageAccessPointsResponseBodyAccessPoints(DaraModel):
    def __init__(
        self,
        arn: str = None,
        access_point_arn: str = None,
        access_point_id: str = None,
        can_write: bool = None,
        create_time: str = None,
        description: str = None,
        file_system_id: str = None,
        modify_time: str = None,
        region_id: str = None,
        root_directory: main_models.ListStorageAccessPointsResponseBodyAccessPointsRootDirectory = None,
        status: str = None,
        tags: List[main_models.ListStorageAccessPointsResponseBodyAccessPointsTags] = None,
    ):
        # The ARN of the access point returned by NAS, which is the same as AccessPointArn.
        self.arn = arn
        # The full ARN of the access point.
        # 
        # This parameter is required.
        self.access_point_arn = access_point_arn
        # The ID of the access point.
        # 
        # This parameter is required.
        self.access_point_id = access_point_id
        # Indicates whether the role has write permissions for the access point. This write capability prompt is generated based on the RAM batch authentication result of the selected role and may come from a short-term cache. Actual write permissions must still be verified when a task is submitted.
        # 
        # This parameter is required.
        self.can_write = can_write
        # The time when the NAS resource was created. The value is a UTC ISO 8601 string.
        self.create_time = create_time
        # The description of the NAS access point, which is used as the display name of the access point.
        self.description = description
        # The file system ID.
        self.file_system_id = file_system_id
        # The time when the NAS resource was modified. The value is a UTC ISO 8601 string.
        self.modify_time = modify_time
        # The region to which the access point belongs.
        self.region_id = region_id
        # The root directory information of the NAS access point.
        self.root_directory = root_directory
        # The status of the NAS access point. The original value and case are preserved and are not changed based on CanWrite.
        self.status = status
        # The list of NAS tags. The value can be null if NAS does not return tags.
        self.tags = tags

    def validate(self):
        if self.root_directory:
            self.root_directory.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.arn is not None:
            result['ARN'] = self.arn

        if self.access_point_arn is not None:
            result['AccessPointArn'] = self.access_point_arn

        if self.access_point_id is not None:
            result['AccessPointId'] = self.access_point_id

        if self.can_write is not None:
            result['CanWrite'] = self.can_write

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.root_directory is not None:
            result['RootDirectory'] = self.root_directory.to_map()

        if self.status is not None:
            result['Status'] = self.status

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ARN') is not None:
            self.arn = m.get('ARN')

        if m.get('AccessPointArn') is not None:
            self.access_point_arn = m.get('AccessPointArn')

        if m.get('AccessPointId') is not None:
            self.access_point_id = m.get('AccessPointId')

        if m.get('CanWrite') is not None:
            self.can_write = m.get('CanWrite')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RootDirectory') is not None:
            temp_model = main_models.ListStorageAccessPointsResponseBodyAccessPointsRootDirectory()
            self.root_directory = temp_model.from_map(m.get('RootDirectory'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.ListStorageAccessPointsResponseBodyAccessPointsTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class ListStorageAccessPointsResponseBodyAccessPointsTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the tag.
        self.key = key
        # The value of the tag.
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

class ListStorageAccessPointsResponseBodyAccessPointsRootDirectory(DaraModel):
    def __init__(
        self,
        root_path: str = None,
        root_path_status: str = None,
    ):
        # The path of the root directory.
        self.root_path = root_path
        # The status of the root directory. The original NAS value is preserved.
        self.root_path_status = root_path_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.root_path is not None:
            result['RootPath'] = self.root_path

        if self.root_path_status is not None:
            result['RootPathStatus'] = self.root_path_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RootPath') is not None:
            self.root_path = m.get('RootPath')

        if m.get('RootPathStatus') is not None:
            self.root_path_status = m.get('RootPathStatus')

        return self

