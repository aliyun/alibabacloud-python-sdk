# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class DescribeKBSyncLinksResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.DescribeKBSyncLinksResponseBodyItems] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_record_count: int = None,
    ):
        # The list of synchronization links.
        self.items = items
        # The current page number of the returned results.
        self.page_number = page_number
        # The number of entries per page in the current returned results.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of synchronization links that meet the query conditions.
        self.total_record_count = total_record_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_record_count is not None:
            result['TotalRecordCount'] = self.total_record_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeKBSyncLinksResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalRecordCount') is not None:
            self.total_record_count = m.get('TotalRecordCount')

        return self

class DescribeKBSyncLinksResponseBodyItems(DaraModel):
    def __init__(
        self,
        client_id: str = None,
        creation_time: str = None,
        description: str = None,
        im_platform: str = None,
        link_id: str = None,
        link_name: str = None,
        source_dir: str = None,
        source_type: str = None,
        sync_interval_minutes: int = None,
        sync_status: str = None,
    ):
        # The client identifier.
        self.client_id = client_id
        # The creation time.
        # 
        # The time follows the ISO 8601 standard in UTC (format: YYYY-MM-DDTHH:mm:ssZ).
        self.creation_time = creation_time
        # The description of the synchronization link.
        self.description = description
        # The source channel of the synchronization link.
        self.im_platform = im_platform
        # The ID of the synchronization link.
        self.link_id = link_id
        # The name of the synchronization link.
        self.link_name = link_name
        # The address of the synchronization source directory.
        self.source_dir = source_dir
        # The data source type. Valid values: OSS, DINGTALK, FEISHU, SHAREPOINT, and DINGTALK_MINUTES. DINGTALK_MINUTES indicates an independent source for DingTalk AI Minutes.
        self.source_type = source_type
        # The synchronization interval. Unit: minutes.
        self.sync_interval_minutes = sync_interval_minutes
        # The synchronization status. Valid values:
        # - CREATING
        # - RUNNING
        # - PAUSED
        # - DELETING
        self.sync_status = sync_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_id is not None:
            result['ClientId'] = self.client_id

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.description is not None:
            result['Description'] = self.description

        if self.im_platform is not None:
            result['ImPlatform'] = self.im_platform

        if self.link_id is not None:
            result['LinkId'] = self.link_id

        if self.link_name is not None:
            result['LinkName'] = self.link_name

        if self.source_dir is not None:
            result['SourceDir'] = self.source_dir

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.sync_interval_minutes is not None:
            result['SyncIntervalMinutes'] = self.sync_interval_minutes

        if self.sync_status is not None:
            result['SyncStatus'] = self.sync_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientId') is not None:
            self.client_id = m.get('ClientId')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ImPlatform') is not None:
            self.im_platform = m.get('ImPlatform')

        if m.get('LinkId') is not None:
            self.link_id = m.get('LinkId')

        if m.get('LinkName') is not None:
            self.link_name = m.get('LinkName')

        if m.get('SourceDir') is not None:
            self.source_dir = m.get('SourceDir')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('SyncIntervalMinutes') is not None:
            self.sync_interval_minutes = m.get('SyncIntervalMinutes')

        if m.get('SyncStatus') is not None:
            self.sync_status = m.get('SyncStatus')

        return self

