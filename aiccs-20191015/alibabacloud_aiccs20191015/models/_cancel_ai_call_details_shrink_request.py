# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelAiCallDetailsShrinkRequest(DaraModel):
    def __init__(
        self,
        batch_id: str = None,
        detail_id_list_shrink: str = None,
        encryption_type: int = None,
        owner_id: int = None,
        phone_numbers_shrink: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        task_id: str = None,
    ):
        # The batch ID. This is the batch ID returned when callee data is imported. You can view the batch ID on the **Voice Call Task Management** > **Details** > **Execution Records** page, or obtain the import batch ID returned when you call the [ImportTaskNumberDatas](https://help.aliyun.com/document_detail/2926815.html) operation to import callee data. If DetailIdList is specified, this parameter is invalid.
        self.batch_id = batch_id
        # The list of task detail IDs. If this parameter is specified, it takes precedence, and the BatchId and PhoneNumbers parameters are invalid.
        self.detail_id_list_shrink = detail_id_list_shrink
        # The encryption method. Valid values:
        # - 0: No encryption.
        # - 1: MD5.
        # - 2: SHA256.
        # - 3: SM3.
        self.encryption_type = encryption_type
        self.owner_id = owner_id
        # The list of phone numbers. To use this parameter, you must specify BatchId. Otherwise, this parameter is considered invalid.
        self.phone_numbers_shrink = phone_numbers_shrink
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The task ID. You can view the task ID on the **Voice Call Task Management** page or obtain it by calling the [QueryAiCallTaskPage](https://help.aliyun.com/document_detail/2926799.html) operation.
        # 
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.batch_id is not None:
            result['BatchId'] = self.batch_id

        if self.detail_id_list_shrink is not None:
            result['DetailIdList'] = self.detail_id_list_shrink

        if self.encryption_type is not None:
            result['EncryptionType'] = self.encryption_type

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.phone_numbers_shrink is not None:
            result['PhoneNumbers'] = self.phone_numbers_shrink

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BatchId') is not None:
            self.batch_id = m.get('BatchId')

        if m.get('DetailIdList') is not None:
            self.detail_id_list_shrink = m.get('DetailIdList')

        if m.get('EncryptionType') is not None:
            self.encryption_type = m.get('EncryptionType')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PhoneNumbers') is not None:
            self.phone_numbers_shrink = m.get('PhoneNumbers')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

