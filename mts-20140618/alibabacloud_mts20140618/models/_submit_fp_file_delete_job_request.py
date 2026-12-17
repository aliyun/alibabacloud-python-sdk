# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitFpFileDeleteJobRequest(DaraModel):
    def __init__(
        self,
        file_ids: str = None,
        fp_dbid: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pipeline_id: str = None,
        primary_keys: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        user_data: str = None,
    ):
        # The IDs of the files to be deleted. Separate multiple IDs with commas (,). You can delete up to 200 files at a time. You can obtain the IDs from the response parameters of [Query the file list of a DNA library](https://help.aliyun.com/document_detail/209266.html).
        self.file_ids = file_ids
        # The ID of the DNA library. You can obtain the ID from the response parameters of [Submit a DNA library creation job](https://help.aliyun.com/document_detail/170149.html).
        # 
        # This parameter is required.
        self.fp_dbid = fp_dbid
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The ID of the MPS queue, which is used to bind message notifications. You can obtain the ID by navigating to **MPS Console** > **Global Settings** > **MPS Queues**.
        self.pipeline_id = pipeline_id
        # The primary keys of the files to be deleted. Separate multiple primary keys with commas (,). You can delete up to 200 files at a time. You can obtain the primary keys from the response parameters of [Query the file list of a DNA library](https://help.aliyun.com/document_detail/209266.html).
        # 
        # > This parameter is currently supported only in the China (Beijing), China (Hangzhou), and China (Shanghai) regions.
        self.primary_keys = primary_keys
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The custom user data, which supports Chinese and English characters and digits. The maximum length is 128 bytes.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_ids is not None:
            result['FileIds'] = self.file_ids

        if self.fp_dbid is not None:
            result['FpDBId'] = self.fp_dbid

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.primary_keys is not None:
            result['PrimaryKeys'] = self.primary_keys

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileIds') is not None:
            self.file_ids = m.get('FileIds')

        if m.get('FpDBId') is not None:
            self.fp_dbid = m.get('FpDBId')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('PrimaryKeys') is not None:
            self.primary_keys = m.get('PrimaryKeys')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

