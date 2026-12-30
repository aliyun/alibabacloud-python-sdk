# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateDefenseTemplateRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        defense_scene: str = None,
        defense_sub_scene: str = None,
        description: str = None,
        detail: str = None,
        dry_run: bool = None,
        instance_id: str = None,
        region_id: str = None,
        resource_manager_resource_group_id: str = None,
        template_name: str = None,
        template_origin: str = None,
        template_status: int = None,
        template_type: str = None,
        unbind_resource_groups: List[str] = None,
        unbind_resources: List[str] = None,
    ):
        # The client token that is used to ensure the idempotence of the request. If you do not specify this parameter, idempotence is not verified. You can use the client to generate the value, and you must ensure that the value is unique among different requests. Use a UUID. The token must be 1 to 64 characters in length, and can contain only English letters, digits, and hyphens (-). The token is case-sensitive.
        # 
        # - When you retry a request, use the same **ClientToken** and keep other business request parameters unchanged.
        # 
        # - Within the idempotence validity period, if the original request is successfully executed, a repeated request returns the business result of the original request.
        # 
        # - If the original request is being processed, the **IdempotentRequestInProgress** error is returned. Try again later.
        # 
        # - If you use the same **ClientToken** but different business request parameters, the **IdempotentParameterMismatch** error is returned.
        # 
        # - The idempotence record of a successful request is valid for **10** minutes. A repeated request may be re-executed after the validity period expires.
        self.client_token = client_token
        # The protection scenario. For more information, see the **DefenseScene** parameter in [CreateDefenseRule](https://help.aliyun.com/document_detail/461421.html).
        # 
        # This parameter is required.
        self.defense_scene = defense_scene
        # The sub-scenario of security protection template. This parameter is required only when security protection scenario (**DefenseScene**) is **bot_manager** or **apisec_shield**. You do not need to specify this parameter for other protection scenarios.
        #  
        # When **DefenseScene** is set to **bot_manager** (Bot Management), valid values:
        #  
        # - **web**: web scenario template.
        # - **app**: app scenario template.
        # - **bot_custom_acl**: advanced custom rule template.
        #  
        # When **DefenseScene** is set to **apisec_shield** (API Security Shield), valid values:
        #  
        # - **sensimask**: sensitive data masking template.
        # - **swagger**: API contract validation template.
        self.defense_sub_scene = defense_sub_scene
        # The description of the protection template to be created.
        self.description = description
        # The detailed template information. The value is a JSON string. Different key-value pairs indicate different attributes of the protected object. For more information, see the Detail parameter description.
        # 
        # > This parameter applies only to the new basic protection (**waf_base**) and new Bot Management (**bot_manager**) scenarios. This parameter is required for the new Bot Management (**bot_manager**) scenario.
        self.detail = detail
        # Specifies whether to enable the dry run mode. If you do not specify this parameter, a normal request is initiated. Valid values:
        # 
        # - **true**: A dry run request is initiated to check whether the request meets the execution conditions without performing the specified operation. If the dry run fails, the corresponding error code is returned. If the dry run succeeds, the error code Defense.Control.DryRunOperation is returned.
        # 
        # - **false**: A normal request is initiated. The specified operation is performed after the check succeeds.
        self.dry_run = dry_run
        # The ID of the WAF instance.
        # 
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query the ID of the WAF instance.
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
        # The name of the protection template to be created. The name must be 1 to 255 characters in length, and can contain Chinese characters, English letters, digits, underscores (_), periods (.), and hyphens (-).
        # 
        # > Template names for the same protection scenario (**DefenseScene**) must be unique.
        # 
        # This parameter is required.
        self.template_name = template_name
        # The source of the protection template to be created. Set the value to **custom**, which indicates user-defined.
        # 
        # This parameter is required.
        self.template_origin = template_origin
        # The status of the protection template to be created. Valid values:
        # - **0**: disabled.
        # - **1**: enabled.
        # 
        # This parameter is required.
        self.template_status = template_status
        # The type of the protection template to be created. Valid values:
        # - **user_default**: user default protection.
        # - **user_custom**: user custom protection.
        # 
        # This parameter is required.
        self.template_type = template_type
        # The protected object groups to be unbound when you create a default protection template. Use the [**"group1","group2",...**] format.
        # > This parameter takes effect only when you create a **default template** (set **TemplateType** to **user_default**).
        self.unbind_resource_groups = unbind_resource_groups
        # The protected objects to be unbound when you create a default protection template. Use the [**"XX1","XX2",...**] format.
        # > This parameter takes effect only when you create a **default template** (set **TemplateType** to **user_default**).
        self.unbind_resources = unbind_resources

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.defense_scene is not None:
            result['DefenseScene'] = self.defense_scene

        if self.defense_sub_scene is not None:
            result['DefenseSubScene'] = self.defense_sub_scene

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

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        if self.template_origin is not None:
            result['TemplateOrigin'] = self.template_origin

        if self.template_status is not None:
            result['TemplateStatus'] = self.template_status

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        if self.unbind_resource_groups is not None:
            result['UnbindResourceGroups'] = self.unbind_resource_groups

        if self.unbind_resources is not None:
            result['UnbindResources'] = self.unbind_resources

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DefenseScene') is not None:
            self.defense_scene = m.get('DefenseScene')

        if m.get('DefenseSubScene') is not None:
            self.defense_sub_scene = m.get('DefenseSubScene')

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

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TemplateOrigin') is not None:
            self.template_origin = m.get('TemplateOrigin')

        if m.get('TemplateStatus') is not None:
            self.template_status = m.get('TemplateStatus')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        if m.get('UnbindResourceGroups') is not None:
            self.unbind_resource_groups = m.get('UnbindResourceGroups')

        if m.get('UnbindResources') is not None:
            self.unbind_resources = m.get('UnbindResources')

        return self

