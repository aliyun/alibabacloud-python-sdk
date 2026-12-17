# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitJobsRequest(DaraModel):
    def __init__(
        self,
        input: str = None,
        output_bucket: str = None,
        output_location: str = None,
        outputs: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pipeline_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The job input. For more information, see [Input details](https://help.aliyun.com/document_detail/29253.html).
        # 
        # > - In ApsaraVideo Media Processing (MPS) API operations, an object must be URL-encoded in UTF-8 before it is used.
        # - The region of the OSS bucket must be the same as the region where MPS is deployed.
        # 
        # This parameter is required.
        self.input = input
        # The OSS bucket where the output file is stored.
        # - The bucket must comply with OSS bucket definitions. For more information, see [Terms](https://help.aliyun.com/document_detail/31827.html).
        # 
        # This parameter is required.
        self.output_bucket = output_bucket
        # The region (OSS region) of the OSS bucket where the output file is stored.
        # - The OSS bucket must be in the same region as ApsaraVideo Media Processing.
        # - The bucket must comply with OSS bucket definitions. For more information, see [Terms](https://help.aliyun.com/document_detail/31827.html).
        self.output_location = output_location
        # The job output configurations. For more information, see [Output details](https://help.aliyun.com/document_detail/29253.html).
        # - Outputs is a JSON array of Output objects. The maximum size is 30.
        # 
        # This parameter is required.
        self.outputs = outputs
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The ApsaraVideo Media Processing (MPS) queue ID. For more information, see [Terms](https://help.aliyun.com/document_detail/31827.html).
        # 
        # - You can view the ID in the [MPS console](https://mps.console.aliyun.com/overview) by choosing **Global Settings** > **MPS queues and callbacks**.
        # 
        # - If you need asynchronous notifications, attach a Message Service (MNS) message to the MPS queue. For more information, see <props="china">[Receive message notifications](https://help.aliyun.com/document_detail/42618.html)<props="intl">[Receive message notifications](https://www.alibabacloud.com/help/zh/apsaravideo-for-media-processing/latest/receive-message-notifications).
        # 
        # This parameter is required.
        self.pipeline_id = pipeline_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['Input'] = self.input

        if self.output_bucket is not None:
            result['OutputBucket'] = self.output_bucket

        if self.output_location is not None:
            result['OutputLocation'] = self.output_location

        if self.outputs is not None:
            result['Outputs'] = self.outputs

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('OutputBucket') is not None:
            self.output_bucket = m.get('OutputBucket')

        if m.get('OutputLocation') is not None:
            self.output_location = m.get('OutputLocation')

        if m.get('Outputs') is not None:
            self.outputs = m.get('Outputs')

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

        return self

