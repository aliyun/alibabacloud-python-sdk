# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyPostPayModuleSwitchShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        edr_module_switch_shrink: str = None,
        free_trial: bool = None,
        post_paid_host_auto_bind: int = None,
        post_paid_host_auto_bind_version: int = None,
        post_pay_instance_id: str = None,
        post_pay_module_switch: str = None,
        post_pay_module_switch_obj_shrink: str = None,
        resource_directory_account_id: int = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use different tokens for different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies whether to only precheck the request. Valid values: true: Only prechecks the request without performing the actual operation. false: Performs the actual operation.
        self.dry_run = dry_run
        # The switch configuration for the EDR module.
        self.edr_module_switch_shrink = edr_module_switch_shrink
        # Specifies whether to use the free trial. Default value: false. This parameter cannot be modified.
        self.free_trial = free_trial
        # Specifies whether to automatically bind new assets to host and container protection. Valid values:
        # 
        # - **0**: Disabled.
        # - **1**: Enabled.
        self.post_paid_host_auto_bind = post_paid_host_auto_bind
        # The edition to which new assets are automatically bound for host and container protection. Valid values:
        # - **1**: Free Edition 
        # - **3**: Enterprise Edition
        # - **5**: Premium Edition
        # - **6**: Anti-virus Edition    
        # - **7**: Ultimate Edition
        self.post_paid_host_auto_bind_version = post_paid_host_auto_bind_version
        # The pay-as-you-go instance ID. This parameter is required.
        # 
        # > Invoke the [DescribeVersionConfig](~~DescribeVersionConfig~~) operation to obtain this parameter.
        self.post_pay_instance_id = post_pay_instance_id
        # The switch status of pay-as-you-go modules. The value is a JSON string. Valid values:
        # - Key:
        #   - **VUL**: Vulnerability fixing module
        #   - **CSPM**: Cloud Security Posture Management (CSPM) module
        #   - **AGENTLESS**: Agentless detection module
        #   - **SERVERLESS**: Serverless security module
        #   - **CTDR**: Cloud Threat Detection and Response (CTDR) module
        #   - **POST_HOST**: Host and container security module
        #   - **SDK**: Malicious file detection SDK module
        #   - **RASP**: Application protection module
        #   - **CTDR_STORAGE**: Log management module
        #   - **ANTI_RANSOMWARE**: Anti-ransomware management
        # - Value: 0: Disabled. 1: Enabled.
        # 
        # > The values of modules that are not specified remain unchanged.
        # 
        # <notice>This parameter has the same meaning as PostPayModuleSwitchObj. If both parameters are specified, the value of PostPayModuleSwitch takes precedence.</notice>
        self.post_pay_module_switch = post_pay_module_switch
        # The switches of pay-as-you-go modules.
        # >Notice: This parameter has the same meaning as PostPayModuleSwitch. If both parameters are specified, the value of PostPayModuleSwitch takes precedence.</notice>
        self.post_pay_module_switch_obj_shrink = post_pay_module_switch_obj_shrink
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.edr_module_switch_shrink is not None:
            result['EdrModuleSwitch'] = self.edr_module_switch_shrink

        if self.free_trial is not None:
            result['FreeTrial'] = self.free_trial

        if self.post_paid_host_auto_bind is not None:
            result['PostPaidHostAutoBind'] = self.post_paid_host_auto_bind

        if self.post_paid_host_auto_bind_version is not None:
            result['PostPaidHostAutoBindVersion'] = self.post_paid_host_auto_bind_version

        if self.post_pay_instance_id is not None:
            result['PostPayInstanceId'] = self.post_pay_instance_id

        if self.post_pay_module_switch is not None:
            result['PostPayModuleSwitch'] = self.post_pay_module_switch

        if self.post_pay_module_switch_obj_shrink is not None:
            result['PostPayModuleSwitchObj'] = self.post_pay_module_switch_obj_shrink

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EdrModuleSwitch') is not None:
            self.edr_module_switch_shrink = m.get('EdrModuleSwitch')

        if m.get('FreeTrial') is not None:
            self.free_trial = m.get('FreeTrial')

        if m.get('PostPaidHostAutoBind') is not None:
            self.post_paid_host_auto_bind = m.get('PostPaidHostAutoBind')

        if m.get('PostPaidHostAutoBindVersion') is not None:
            self.post_paid_host_auto_bind_version = m.get('PostPaidHostAutoBindVersion')

        if m.get('PostPayInstanceId') is not None:
            self.post_pay_instance_id = m.get('PostPayInstanceId')

        if m.get('PostPayModuleSwitch') is not None:
            self.post_pay_module_switch = m.get('PostPayModuleSwitch')

        if m.get('PostPayModuleSwitchObj') is not None:
            self.post_pay_module_switch_obj_shrink = m.get('PostPayModuleSwitchObj')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

