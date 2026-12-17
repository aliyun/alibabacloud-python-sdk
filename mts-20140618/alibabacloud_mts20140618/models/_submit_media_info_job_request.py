# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitMediaInfoJobRequest(DaraModel):
    def __init__(
        self,
        async_: bool = None,
        config: str = None,
        input: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pipeline_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        user_data: str = None,
    ):
        # Specifies whether to submit an asynchronous job. Valid values:
        # 
        # - **true**: submits an asynchronous job. This value is recommended.
        # - **false**: does not submit an asynchronous job.
        self.async_ = async_
        # The additional configuration for media information analysis, which is a JSON string. Currently, only the needMd5 field (Boolean) is supported. This field specifies whether to calculate and return the MD5 hash value of the input media file. This field takes effect only for asynchronous jobs (when Async is set to **true**). If this field is not configured, the MD5 hash value is not calculated.
        self.config = config
        # The job input. For more information, see [Input details](~~29253#section-f3p-d24-y2b~~).
        # 
        # > - In ApsaraVideo Media Processing API operations, the Object parameter must be [URL-encoded](https://help.aliyun.com/document_detail/423796.html) based on UTF-8 before use.
        # - The region of the OSS bucket must be the same as the region where MPS is deployed.
        # 
        # This parameter is required.
        self.input = input
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The ID of the MPS queue. For more information, see [Terms](https://help.aliyun.com/document_detail/29197.html).
        # - Valid values: You can query and create MPS queues in the [MPS console](https://mps.console.aliyun.com/overview) by choosing **Global Settings** > **MPS Queues**.
        # - If you need asynchronous notifications, attach an MNS message to the MPS queue. For more information, see <props="china">[Accept message notifications](https://help.aliyun.com/document_detail/42618.html)<props="intl">[Accept message notifications](https://www.alibabacloud.com/help/en/mps/receive-message-notifications/?spm=a2c63.p38356.0.0.b48576d2jxNSca).
        self.pipeline_id = pipeline_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The custom user data. It can contain letters, digits, and hyphens (-), and cannot start with a special character. The maximum length is 1,024 bytes.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.async_ is not None:
            result['Async'] = self.async_

        if self.config is not None:
            result['Config'] = self.config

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
        if m.get('Async') is not None:
            self.async_ = m.get('Async')

        if m.get('Config') is not None:
            self.config = m.get('Config')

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

