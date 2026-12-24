# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class AlterTableStorageRequest(DaraModel):
    def __init__(
        self,
        storage_action: str = None,
        storage_action_params: Dict[str, str] = None,
        storage_class: str = None,
    ):
        # The storage action to be performed. This parameter is required. Valid values: TO_RESTORE (restores an Archive or Cold Archive table), TO_STANDARD (converts the storage class to Standard), TO_IA (converts the storage class to Infrequent Access), TO_ARCHIVE (converts the storage class to Archive), and TO_COLD_ARCHIVE (converts the storage class to Cold Archive).
        self.storage_action = storage_action
        # The extended parameters for the storage action, specified as key-value pairs. This parameter is optional and applies only when storageAction is set to TO_RESTORE. You can specify the key storage-lifecycle.restore-state.duration-day to set the number of days for which the restored state is retained. Valid values: 1 to 7 for Archive storage and 1 to 365 for Cold Archive storage. Default value: 1. Do not specify this parameter when you perform other storage class conversion actions.
        self.storage_action_params = storage_action_params
        # A reserved field. Do not specify an actual storage class enum value when you call this operation. Leave this parameter empty or set it to NONE. Specify the target operation by using storageAction.
        self.storage_class = storage_class

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.storage_action is not None:
            result['storageAction'] = self.storage_action

        if self.storage_action_params is not None:
            result['storageActionParams'] = self.storage_action_params

        if self.storage_class is not None:
            result['storageClass'] = self.storage_class

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('storageAction') is not None:
            self.storage_action = m.get('storageAction')

        if m.get('storageActionParams') is not None:
            self.storage_action_params = m.get('storageActionParams')

        if m.get('storageClass') is not None:
            self.storage_class = m.get('storageClass')

        return self

