# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateServerIdeInstanceShrinkRequest(DaraModel):
    def __init__(
        self,
        credential_config_shrink: str = None,
        cu: int = None,
        datasets_shrink: str = None,
        image_id: str = None,
        image_url: str = None,
        instance_name: str = None,
        owner: str = None,
        project_id: int = None,
        resource_group_id: str = None,
        user_command_shrink: str = None,
        user_vpc_shrink: str = None,
    ):
        # The credential injection configuration of the instance. After this feature is enabled, you can use the default Resource Access Management (RAM) role chain or specify a custom RAM role.
        self.credential_config_shrink = credential_config_shrink
        # The number of compute units (CUs) used by the instance.
        self.cu = cu
        # The datasets mounted to the instance.
        self.datasets_shrink = datasets_shrink
        # The image ID. You can call the ListServerIdeImages operation to obtain the image ID.
        self.image_id = image_id
        # The image URL. Specify this parameter when you use an image other than an official DataWorks image.
        self.image_url = image_url
        # The name of the personal development environment instance.
        # 
        # This parameter is required.
        self.instance_name = instance_name
        # The Alibaba Cloud account ID of the instance owner. If omitted, the default is the account ID of the current caller.
        self.owner = owner
        # The DataWorks workspace ID.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The DataWorks resource group identifier. Supports the numeric ID of the resource group or the full identifier in the Serverless_res_group_{tenantId}_{resgId} format.
        # 
        # This parameter is required.
        self.resource_group_id = resource_group_id
        # The configuration for user commands to run when the instance starts.
        self.user_command_shrink = user_command_shrink
        # The virtual private cloud (VPC) configuration used by the instance.
        self.user_vpc_shrink = user_vpc_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credential_config_shrink is not None:
            result['CredentialConfig'] = self.credential_config_shrink

        if self.cu is not None:
            result['Cu'] = self.cu

        if self.datasets_shrink is not None:
            result['Datasets'] = self.datasets_shrink

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.user_command_shrink is not None:
            result['UserCommand'] = self.user_command_shrink

        if self.user_vpc_shrink is not None:
            result['UserVpc'] = self.user_vpc_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CredentialConfig') is not None:
            self.credential_config_shrink = m.get('CredentialConfig')

        if m.get('Cu') is not None:
            self.cu = m.get('Cu')

        if m.get('Datasets') is not None:
            self.datasets_shrink = m.get('Datasets')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('UserCommand') is not None:
            self.user_command_shrink = m.get('UserCommand')

        if m.get('UserVpc') is not None:
            self.user_vpc_shrink = m.get('UserVpc')

        return self

