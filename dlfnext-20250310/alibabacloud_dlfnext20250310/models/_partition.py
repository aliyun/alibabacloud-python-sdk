# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class Partition(DaraModel):
    def __init__(
        self,
        created_at: int = None,
        created_by: str = None,
        done: bool = None,
        file_count: int = None,
        file_size_in_bytes: int = None,
        last_file_creation_time: int = None,
        options: Dict[str, str] = None,
        record_count: int = None,
        spec: Dict[str, Any] = None,
        storage_action: str = None,
        storage_action_params: Dict[str, str] = None,
        storage_action_timestamp: int = None,
        storage_class: str = None,
        storage_refresh_status: str = None,
        total_buckets: int = None,
        updated_at: int = None,
        updated_by: str = None,
    ):
        # The creation time.
        self.created_at = created_at
        # The creator.
        self.created_by = created_by
        # Indicates whether the marking is completed.
        self.done = done
        # The number of files.
        self.file_count = file_count
        # The file size.
        self.file_size_in_bytes = file_size_in_bytes
        # The latest file creation time.
        self.last_file_creation_time = last_file_creation_time
        # The extended options.
        self.options = options
        # The number of records.
        self.record_count = record_count
        # The key-value pairs of partition values.
        self.spec = spec
        # The storage class transition status.
        self.storage_action = storage_action
        # The storage action parameters.
        self.storage_action_params = storage_action_params
        # The storage class transition time.
        self.storage_action_timestamp = storage_action_timestamp
        # The storage class.
        self.storage_class = storage_class
        # The storage class refresh status.
        self.storage_refresh_status = storage_refresh_status
        # The total number of buckets.
        self.total_buckets = total_buckets
        # The update time.
        self.updated_at = updated_at
        # The updater.
        self.updated_by = updated_by

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        if self.done is not None:
            result['done'] = self.done

        if self.file_count is not None:
            result['fileCount'] = self.file_count

        if self.file_size_in_bytes is not None:
            result['fileSizeInBytes'] = self.file_size_in_bytes

        if self.last_file_creation_time is not None:
            result['lastFileCreationTime'] = self.last_file_creation_time

        if self.options is not None:
            result['options'] = self.options

        if self.record_count is not None:
            result['recordCount'] = self.record_count

        if self.spec is not None:
            result['spec'] = self.spec

        if self.storage_action is not None:
            result['storageAction'] = self.storage_action

        if self.storage_action_params is not None:
            result['storageActionParams'] = self.storage_action_params

        if self.storage_action_timestamp is not None:
            result['storageActionTimestamp'] = self.storage_action_timestamp

        if self.storage_class is not None:
            result['storageClass'] = self.storage_class

        if self.storage_refresh_status is not None:
            result['storageRefreshStatus'] = self.storage_refresh_status

        if self.total_buckets is not None:
            result['totalBuckets'] = self.total_buckets

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.updated_by is not None:
            result['updatedBy'] = self.updated_by

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        if m.get('done') is not None:
            self.done = m.get('done')

        if m.get('fileCount') is not None:
            self.file_count = m.get('fileCount')

        if m.get('fileSizeInBytes') is not None:
            self.file_size_in_bytes = m.get('fileSizeInBytes')

        if m.get('lastFileCreationTime') is not None:
            self.last_file_creation_time = m.get('lastFileCreationTime')

        if m.get('options') is not None:
            self.options = m.get('options')

        if m.get('recordCount') is not None:
            self.record_count = m.get('recordCount')

        if m.get('spec') is not None:
            self.spec = m.get('spec')

        if m.get('storageAction') is not None:
            self.storage_action = m.get('storageAction')

        if m.get('storageActionParams') is not None:
            self.storage_action_params = m.get('storageActionParams')

        if m.get('storageActionTimestamp') is not None:
            self.storage_action_timestamp = m.get('storageActionTimestamp')

        if m.get('storageClass') is not None:
            self.storage_class = m.get('storageClass')

        if m.get('storageRefreshStatus') is not None:
            self.storage_refresh_status = m.get('storageRefreshStatus')

        if m.get('totalBuckets') is not None:
            self.total_buckets = m.get('totalBuckets')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('updatedBy') is not None:
            self.updated_by = m.get('updatedBy')

        return self

