# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class AlterPartitionStorageRequest(DaraModel):
    def __init__(
        self,
        partition_name: str = None,
        storage_action: str = None,
        storage_action_params: Dict[str, str] = None,
        storage_class: str = None,
    ):
        # The name of the target partition. This parameter is required. Concatenate the partition keys in the order of the table partition keys in the key=value format, and separate multi-level partitions with a forward slash (/).
        self.partition_name = partition_name
        # The storage action to be executed. This parameter is required. Valid values:
        # - TO_RESTORE: Restores an archive or cold archive partition.
        # - TO_STANDARD: Transitions the partition to standard storage.
        # - TO_IA: Transitions the partition to Infrequent Access storage.
        # - TO_ARCHIVE: Transitions the partition to archive storage.
        # - TO_COLD_ARCHIVE: Transitions the partition to cold archive storage.
        self.storage_action = storage_action
        # The extended parameters for the storage action in key-value pairs. Only when storageAction is set to TO_RESTORE, you can optionally pass the key storage-lifecycle.restore-state.duration-day to specify the restore duration in days. Archive storage supports 1 to 7 days, and cold archive storage supports 1 to 365 days. The default value is 1 if this parameter is not specified. Do not pass this parameter when executing other storage class transition actions.
        self.storage_action_params = storage_action_params
        # A reserved field. Do not pass an actual storage class enumeration when calling this operation. Leave it empty or pass NONE. Specify the target operation uniformly through storageAction.
        self.storage_class = storage_class

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.partition_name is not None:
            result['partitionName'] = self.partition_name

        if self.storage_action is not None:
            result['storageAction'] = self.storage_action

        if self.storage_action_params is not None:
            result['storageActionParams'] = self.storage_action_params

        if self.storage_class is not None:
            result['storageClass'] = self.storage_class

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('partitionName') is not None:
            self.partition_name = m.get('partitionName')

        if m.get('storageAction') is not None:
            self.storage_action = m.get('storageAction')

        if m.get('storageActionParams') is not None:
            self.storage_action_params = m.get('storageActionParams')

        if m.get('storageClass') is not None:
            self.storage_class = m.get('storageClass')

        return self

