# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyServerlessAuthToMachineRequest(DaraModel):
    def __init__(
        self,
        app_criteria: str = None,
        auth_item: str = None,
        auto_bind: int = None,
        auto_open_serverless: bool = None,
        bind_all: bool = None,
        bind_app_list: List[str] = None,
        bind_asset_type: str = None,
        bind_template_id_list: List[str] = None,
        bind_uuid_list: List[str] = None,
        client_token: str = None,
        criteria: str = None,
        dry_run: bool = None,
        logical_exp: str = None,
        ntm_version: str = None,
        pre_bind: int = None,
        pre_bind_order_id: int = None,
        resource_directory_uid: int = None,
        un_bind_app_list: List[str] = None,
        un_bind_template_id_list: List[str] = None,
        un_bind_uuid_list: List[str] = None,
    ):
        # The query conditions for applications.
        self.app_criteria = app_criteria
        # The instance type. Valid values:
        # - **SERVERLESS**: Serverless asset.
        self.auth_item = auth_item
        # Specifies whether to enable auto-binding. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        self.auto_bind = auto_bind
        # A value of true indicates that the pay-as-you-go and Serverless modules are automatically enabled before binding. This may incur fees and requires customer confirmation. In FUNCTION mode, enabling may be triggered even if there are no pods, as long as valid function bindings exist. Other modes require valid assets to be bound. Unbinding only does not trigger enabling. If this parameter is not specified or is set to false, the original behavior is maintained. This parameter cannot be used together with PreBind=1. If ServerlessOpening is returned, retry the binding later.
        self.auto_open_serverless = auto_open_serverless
        # Specifies whether to bind all assets. Default value: **false**. Valid values:
        # 
        # - **true**: yes.
        # - **false**: no.
        self.bind_all = bind_all
        # The list of application IDs to bind.
        # 
        # > You can obtain the application IDs by calling the [ListMachineApps](~~ListMachineApps~~) operation.
        self.bind_app_list = bind_app_list
        # The asset type to operate. Valid values:
        # - **INSTANCE**: instance.
        # - **APP**: application.
        # 
        # This parameter is required when you manage Serverless asset authorizations.
        self.bind_asset_type = bind_asset_type
        # Specifies the MicroSandbox template IDs for TEMPLATE mode or the Function Compute (FC) function IDs of the current account for FUNCTION mode. Each ID can be up to 64 characters in length. You can bind a function even if it has no running instances. Subsequent instances inherit the authorization based on the AutoBind rule.
        self.bind_template_id_list = bind_template_id_list
        # The list of asset UUIDs to bind.
        self.bind_uuid_list = bind_uuid_list
        # The client token that is used to ensure the idempotence of the request. You must use different tokens for different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies the conditions for searching assets. This parameter is in JSON format. Pay attention to the case sensitivity when entering the parameter.
        # > You can search for assets by using conditions such as the instance ID, instance name, VPC ID, region, and public IP address. You can call the [DescribeCriteria](~~DescribeCriteria~~) operation to query the supported search conditions.
        self.criteria = criteria
        # Specifies whether to only precheck the request. Valid values: true: only prechecks the request and does not perform the actual operation. false: performs the actual operation.
        self.dry_run = dry_run
        # Specifies the logical relationship among multiple search conditions. Valid values:
        # - **OR**: indicates the logical **OR** relationship among multiple conditions.
        # - **AND**: indicates the logical **AND** relationship among multiple conditions.
        self.logical_exp = logical_exp
        # The NTM version code for pre-binding.
        self.ntm_version = ntm_version
        # Specifies whether to perform a pre-bind operation. Valid values:
        # 
        # - **0**: no.
        # - **1**: yes.
        # 
        # 
        # > After pre-binding is enabled, the system automatically binds the corresponding version of authorizations to the specified server after the purchase is completed.
        self.pre_bind = pre_bind
        # The ID of the pre-bind order.
        self.pre_bind_order_id = pre_bind_order_id
        # The UID of the associated resource directory.
        self.resource_directory_uid = resource_directory_uid
        # The list of application IDs to unbind.
        # 
        # > You can obtain the application IDs by calling the [ListMachineApps](~~ListMachineApps~~) operation.
        self.un_bind_app_list = un_bind_app_list
        # Specifies the MicroSandbox template IDs to unbind and deactivate the corresponding continuous binding rules when BindAssetType is set to TEMPLATE. For FUNCTION mode, specifies the FC function IDs of the current customer. Each ID can be up to 64 characters in length. This unbinds the matched pods and stops subsequent authorization inheritance.
        self.un_bind_template_id_list = un_bind_template_id_list
        # The list of asset UUIDs to unbind.
        self.un_bind_uuid_list = un_bind_uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_criteria is not None:
            result['AppCriteria'] = self.app_criteria

        if self.auth_item is not None:
            result['AuthItem'] = self.auth_item

        if self.auto_bind is not None:
            result['AutoBind'] = self.auto_bind

        if self.auto_open_serverless is not None:
            result['AutoOpenServerless'] = self.auto_open_serverless

        if self.bind_all is not None:
            result['BindAll'] = self.bind_all

        if self.bind_app_list is not None:
            result['BindAppList'] = self.bind_app_list

        if self.bind_asset_type is not None:
            result['BindAssetType'] = self.bind_asset_type

        if self.bind_template_id_list is not None:
            result['BindTemplateIdList'] = self.bind_template_id_list

        if self.bind_uuid_list is not None:
            result['BindUuidList'] = self.bind_uuid_list

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.criteria is not None:
            result['Criteria'] = self.criteria

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.logical_exp is not None:
            result['LogicalExp'] = self.logical_exp

        if self.ntm_version is not None:
            result['NtmVersion'] = self.ntm_version

        if self.pre_bind is not None:
            result['PreBind'] = self.pre_bind

        if self.pre_bind_order_id is not None:
            result['PreBindOrderId'] = self.pre_bind_order_id

        if self.resource_directory_uid is not None:
            result['ResourceDirectoryUid'] = self.resource_directory_uid

        if self.un_bind_app_list is not None:
            result['UnBindAppList'] = self.un_bind_app_list

        if self.un_bind_template_id_list is not None:
            result['UnBindTemplateIdList'] = self.un_bind_template_id_list

        if self.un_bind_uuid_list is not None:
            result['UnBindUuidList'] = self.un_bind_uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppCriteria') is not None:
            self.app_criteria = m.get('AppCriteria')

        if m.get('AuthItem') is not None:
            self.auth_item = m.get('AuthItem')

        if m.get('AutoBind') is not None:
            self.auto_bind = m.get('AutoBind')

        if m.get('AutoOpenServerless') is not None:
            self.auto_open_serverless = m.get('AutoOpenServerless')

        if m.get('BindAll') is not None:
            self.bind_all = m.get('BindAll')

        if m.get('BindAppList') is not None:
            self.bind_app_list = m.get('BindAppList')

        if m.get('BindAssetType') is not None:
            self.bind_asset_type = m.get('BindAssetType')

        if m.get('BindTemplateIdList') is not None:
            self.bind_template_id_list = m.get('BindTemplateIdList')

        if m.get('BindUuidList') is not None:
            self.bind_uuid_list = m.get('BindUuidList')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('LogicalExp') is not None:
            self.logical_exp = m.get('LogicalExp')

        if m.get('NtmVersion') is not None:
            self.ntm_version = m.get('NtmVersion')

        if m.get('PreBind') is not None:
            self.pre_bind = m.get('PreBind')

        if m.get('PreBindOrderId') is not None:
            self.pre_bind_order_id = m.get('PreBindOrderId')

        if m.get('ResourceDirectoryUid') is not None:
            self.resource_directory_uid = m.get('ResourceDirectoryUid')

        if m.get('UnBindAppList') is not None:
            self.un_bind_app_list = m.get('UnBindAppList')

        if m.get('UnBindTemplateIdList') is not None:
            self.un_bind_template_id_list = m.get('UnBindTemplateIdList')

        if m.get('UnBindUuidList') is not None:
            self.un_bind_uuid_list = m.get('UnBindUuidList')

        return self

