# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImportFpShotJobRequest(DaraModel):
    def __init__(
        self,
        fp_dbid: str = None,
        fp_import_config: str = None,
        input: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pipeline_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        user_data: str = None,
    ):
        # The ID of the DNA library. It is used to import text features in batches. A library can process only one import job in parallel. You can obtain the ID from the response parameters of [Submit a DNA library creation job](https://help.aliyun.com/document_detail/170149.html).
        # 
        # This parameter is required.
        self.fp_dbid = fp_dbid
        # The import configuration. The value is a JSON object. Example: `{"SaveType":"onlysave"}`. The `SaveType` field specifies the storage type. Valid values:
        # 
        # - **save**: Deduplicates and imports data.
        # 
        # - **onlysave**: Imports data without deduplication.
        # 
        # This parameter is required.
        self.fp_import_config = fp_import_config
        # The OSS address of the import file. The value is a JSON object. Example: `{"Bucket":"example-bucket","Location":"oss-cn-shanghai","Object":"example.txt"}`.
        # 
        # > The region of the OSS bucket must be the same as the region where ApsaraVideo Media Processing (MPS) is deployed.
        # 
        # This parameter is required.
        self.input = input
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The ID of the MPS queue. You can obtain the ID from the **MPS console** > **Global Settings** > **MPS Queues** page. It is used to distinguish business and bind message notifications. If this parameter is not specified, the default MPS queue is used and no message notification is bound.
        self.pipeline_id = pipeline_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The custom user data. It supports Chinese characters, English letters, digits, and special characters. The maximum length is 128 bytes.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fp_dbid is not None:
            result['FpDBId'] = self.fp_dbid

        if self.fp_import_config is not None:
            result['FpImportConfig'] = self.fp_import_config

        if self.input is not None:
            result['Input'] = self.input

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FpDBId') is not None:
            self.fp_dbid = m.get('FpDBId')

        if m.get('FpImportConfig') is not None:
            self.fp_import_config = m.get('FpImportConfig')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

