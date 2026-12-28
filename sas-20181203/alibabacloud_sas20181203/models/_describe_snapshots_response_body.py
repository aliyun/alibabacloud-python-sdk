# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeSnapshotsResponseBody(DaraModel):
    def __init__(
        self,
        page_info: main_models.DescribeSnapshotsResponseBodyPageInfo = None,
        request_id: str = None,
        snapshots: List[main_models.DescribeSnapshotsResponseBodySnapshots] = None,
    ):
        # The pagination information.
        self.page_info = page_info
        # The request ID.
        self.request_id = request_id
        # The list of snapshots.
        self.snapshots = snapshots

    def validate(self):
        if self.page_info:
            self.page_info.validate()
        if self.snapshots:
            for v1 in self.snapshots:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Snapshots'] = []
        if self.snapshots is not None:
            for k1 in self.snapshots:
                result['Snapshots'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageInfo') is not None:
            temp_model = main_models.DescribeSnapshotsResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.snapshots = []
        if m.get('Snapshots') is not None:
            for k1 in m.get('Snapshots'):
                temp_model = main_models.DescribeSnapshotsResponseBodySnapshots()
                self.snapshots.append(temp_model.from_map(k1))

        return self

class DescribeSnapshotsResponseBodySnapshots(DaraModel):
    def __init__(
        self,
        actual_bytes: int = None,
        actual_items: int = None,
        bytes_done: int = None,
        bytes_total: int = None,
        client_id: str = None,
        client_version: str = None,
        created_time: int = None,
        error_file: str = None,
        expire_time: int = None,
        instance_id: str = None,
        items_done: int = None,
        items_total: int = None,
        job_id: str = None,
        parent_snapshot_hash: str = None,
        path: str = None,
        paths: List[str] = None,
        plan_id: str = None,
        region_id: str = None,
        retention: int = None,
        snapshot_hash: str = None,
        snapshot_id: str = None,
        source_type: str = None,
        status: str = None,
        uuid: str = None,
        vault_id: str = None,
    ):
        # The actual data size of the snapshot after deduplication. Unit: bytes.
        self.actual_bytes = actual_bytes
        # The actual number of items in the snapshot.
        # 
        # > This parameter is available only for file backups.
        self.actual_items = actual_items
        # The data size of the incremental backup. Unit: bytes.
        self.bytes_done = bytes_done
        # The total data size of the data source. Unit: bytes.
        self.bytes_total = bytes_total
        # The ID of the backup client. This parameter is valid only when the **SourceType** parameter is set to **ECS_FILE**.
        self.client_id = client_id
        # The version number of the anti-ransomware client.
        self.client_version = client_version
        # The time when the backup snapshot was created. The value is a UNIX timestamp. Unit: seconds.
        self.created_time = created_time
        # The file that records backup failure information, including information about partially completed backups.
        self.error_file = error_file
        # The expiration timestamp of the snapshot. Unit: milliseconds.
        self.expire_time = expire_time
        # The ECS instance ID.
        self.instance_id = instance_id
        # The number of backed-up items.
        # 
        # > This parameter is available only for file backups.
        self.items_done = items_done
        # The total number of items in the data source.
        # 
        # > This parameter is available only for file backups.
        self.items_total = items_total
        # The ID of the backup task.
        self.job_id = job_id
        # The hash value of the parent backup snapshot.
        self.parent_snapshot_hash = parent_snapshot_hash
        # The path of the backed-up file. This parameter is valid only when the **SourceType** parameter is set to **ECS_FILE**.
        self.path = path
        # The paths of the backed-up files. This parameter is valid only when the **SourceType** parameter is set to **NAS**.
        self.paths = paths
        # The ID of the backup plan.
        self.plan_id = plan_id
        # The region ID of the backup service.
        self.region_id = region_id
        # The retention period of the backup snapshot. Unit: days.
        self.retention = retention
        # The hash value of the snapshot.
        self.snapshot_hash = snapshot_hash
        # The ID of the snapshot.
        self.snapshot_id = snapshot_id
        # The type of the data source. Valid values:
        # 
        # - **ECS_FILE**: Backup snapshots of ECS files.
        # - **OSS**: Backup snapshots of Alibaba Cloud OSS.
        # - **NAS**: Backup snapshots of Alibaba Cloud NAS.
        # - **OTS_TABLE**: Backup snapshots of Alibaba Cloud Tablestore.
        self.source_type = source_type
        # The status of the backup snapshot task. Valid values:
        # 
        # - **COMPLETE**: Successful.
        # - **PARTIAL_COMPLETE**: Partially successful.
        # - **FAILED**: Failed.
        self.status = status
        # The UUID of the server.
        self.uuid = uuid
        # The ID of the vault that stores the backup snapshot.
        self.vault_id = vault_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actual_bytes is not None:
            result['ActualBytes'] = self.actual_bytes

        if self.actual_items is not None:
            result['ActualItems'] = self.actual_items

        if self.bytes_done is not None:
            result['BytesDone'] = self.bytes_done

        if self.bytes_total is not None:
            result['BytesTotal'] = self.bytes_total

        if self.client_id is not None:
            result['ClientId'] = self.client_id

        if self.client_version is not None:
            result['ClientVersion'] = self.client_version

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.error_file is not None:
            result['ErrorFile'] = self.error_file

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.items_done is not None:
            result['ItemsDone'] = self.items_done

        if self.items_total is not None:
            result['ItemsTotal'] = self.items_total

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.parent_snapshot_hash is not None:
            result['ParentSnapshotHash'] = self.parent_snapshot_hash

        if self.path is not None:
            result['Path'] = self.path

        if self.paths is not None:
            result['Paths'] = self.paths

        if self.plan_id is not None:
            result['PlanId'] = self.plan_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.retention is not None:
            result['Retention'] = self.retention

        if self.snapshot_hash is not None:
            result['SnapshotHash'] = self.snapshot_hash

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.status is not None:
            result['Status'] = self.status

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActualBytes') is not None:
            self.actual_bytes = m.get('ActualBytes')

        if m.get('ActualItems') is not None:
            self.actual_items = m.get('ActualItems')

        if m.get('BytesDone') is not None:
            self.bytes_done = m.get('BytesDone')

        if m.get('BytesTotal') is not None:
            self.bytes_total = m.get('BytesTotal')

        if m.get('ClientId') is not None:
            self.client_id = m.get('ClientId')

        if m.get('ClientVersion') is not None:
            self.client_version = m.get('ClientVersion')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('ErrorFile') is not None:
            self.error_file = m.get('ErrorFile')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('ItemsDone') is not None:
            self.items_done = m.get('ItemsDone')

        if m.get('ItemsTotal') is not None:
            self.items_total = m.get('ItemsTotal')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('ParentSnapshotHash') is not None:
            self.parent_snapshot_hash = m.get('ParentSnapshotHash')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Paths') is not None:
            self.paths = m.get('Paths')

        if m.get('PlanId') is not None:
            self.plan_id = m.get('PlanId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Retention') is not None:
            self.retention = m.get('Retention')

        if m.get('SnapshotHash') is not None:
            self.snapshot_hash = m.get('SnapshotHash')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        return self

class DescribeSnapshotsResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        next_token: str = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of backup snapshot entries returned on the current page.
        self.count = count
        # The current page number in a paging query.
        self.current_page = current_page
        # The token used to query the next page.
        self.next_token = next_token
        # The number of backup snapshot entries returned per page in a paging query.
        self.page_size = page_size
        # The total number of backup snapshot entries returned.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

