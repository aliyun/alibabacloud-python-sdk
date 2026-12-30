# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDefenseTemplateRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        description: str = None,
        detail: str = None,
        dry_run: bool = None,
        instance_id: str = None,
        region_id: str = None,
        resource_manager_resource_group_id: str = None,
        template_id: int = None,
        template_name: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, and you must ensure that the value is unique among different requests. Use a UUID. The client token must be 1 to 64 characters in length, and can contain only English letters, digits, and hyphens (-). It is case-sensitive.
        # 
        # - When you retry a request, use the same **ClientToken** and keep other business request parameters unchanged.
        # 
        # - Within the idempotence validity period, if the original request has been successfully executed, a repeated request returns the business result of the original request.
        # 
        # - If the original request is being processed, the **IdempotentRequestInProgress** error is returned. Try again later.
        # 
        # - If you use the same ClientToken but the business request parameters are different, the **IdempotentParameterMismatch** error is returned.
        # 
        # - The idempotence record of a successful request is valid for **10** minutes. After the validity period expires, repeated requests may be executed again.
        # 
        # - If you do not specify this parameter, idempotence check is not performed.
        self.client_token = client_token
        # The description of the protection template to be modified.
        self.description = description
        # The detailed template information. For more information, see the Detail parameter in [CreateDefenseTemplate](https://help.aliyun.com/document_detail/461613.html).
        self.detail = detail
        # Specifies whether to enable the dry run mode. If you do not specify this parameter, a normal request is initiated. Valid values:
        # - **true**: initiates a dry run request to check whether the request meets the execution conditions without performing the specified operations. If the dry run fails, the corresponding error code is returned. If the dry run succeeds, the Defense.Control.DryRunOperation error code is returned.
        # - **false**: initiates a normal request. If the check succeeds, the specified operations are performed.
        self.dry_run = dry_run
        # The ID of the WAF instance.
        # 
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query the ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the Alibaba Cloud resource group.
        self.resource_manager_resource_group_id = resource_manager_resource_group_id
        # The ID of the protection template to be modified.
        # 
        # This parameter is required.
        self.template_id = template_id
        # The name of the protection template to be modified. The name must be 1 to 255 characters in length, and can contain Chinese characters, English letters, digits, underscores (_), periods (.), and hyphens (-).
        # 
        # > The names of templates for the same protection scenario (**DefenseScene**) must be unique.
        # 
        # This parameter is required.
        self.template_name = template_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.description is not None:
            result['Description'] = self.description

        if self.detail is not None:
            result['Detail'] = self.detail

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_manager_resource_group_id is not None:
            result['ResourceManagerResourceGroupId'] = self.resource_manager_resource_group_id

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Detail') is not None:
            self.detail = m.get('Detail')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceManagerResourceGroupId') is not None:
            self.resource_manager_resource_group_id = m.get('ResourceManagerResourceGroupId')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        return self

