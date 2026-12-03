# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_starrocks20221019 import models as main_models
from darabonba.model import DaraModel

class GetInstanceFeatureGateResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        data: main_models.GetInstanceFeatureGateResponseBodyData = None,
        err_code: str = None,
        err_message: str = None,
        http_status_code: int = None,
        request_id: str = None,
        success: bool = None,
        total: int = None,
    ):
        # AccessDeniedDetail
        self.access_denied_detail = access_denied_detail
        # The returned data.
        self.data = data
        # The error code.
        self.err_code = err_code
        # The error message.
        self.err_message = err_message
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of instances.
        self.total = total

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.err_code is not None:
            result['ErrCode'] = self.err_code

        if self.err_message is not None:
            result['ErrMessage'] = self.err_message

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Data') is not None:
            temp_model = main_models.GetInstanceFeatureGateResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrCode') is not None:
            self.err_code = m.get('ErrCode')

        if m.get('ErrMessage') is not None:
            self.err_message = m.get('ErrMessage')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class GetInstanceFeatureGateResponseBodyData(DaraModel):
    def __init__(
        self,
        console_control_restart: bool = None,
        enable_manage_mv: bool = None,
        full_managed_security_group: bool = None,
        mount_dlf_meta_token: bool = None,
        support_add_config_types: List[str] = None,
        support_backup: bool = None,
        support_convert_compute_free_to_post_paid: bool = None,
        support_create_agent: bool = None,
        support_create_non_standard_node_group: bool = None,
        support_eed: bool = None,
        support_enable_ai: bool = None,
        support_enable_ssl: bool = None,
        support_fast_mode_modify_config: bool = None,
        support_fast_mode_modify_resource: bool = None,
        support_fast_restart: bool = None,
        support_fe_gateway: bool = None,
        support_host_alias: bool = None,
        support_modify_timezone: bool = None,
        support_multi_az: bool = None,
        use_compute_node: bool = None,
        kv_compute_group_unavailable_reason: str = None,
        managed_kv_volume_sets: List[main_models.GetInstanceFeatureGateResponseBodyDataManagedKvVolumeSets] = None,
        multimodal_compute_group_unavailable_reason: str = None,
        support_compaction_service: bool = None,
        support_compaction_service_white_list: bool = None,
        support_kv_compute_group: bool = None,
        support_load_based_auto_scaling: bool = None,
        support_multimodal_compute_group: bool = None,
        support_split_kv_disks: bool = None,
        supported_warehouse_types: List[str] = None,
    ):
        # Specifies whether controlling the restart process from the console is supported.
        self.console_control_restart = console_control_restart
        # Specifies whether managing materialized views is supported.
        self.enable_manage_mv = enable_manage_mv
        # Specifies whether fully managed security groups are supported.
        self.full_managed_security_group = full_managed_security_group
        # Specifies whether mounting DLF meta tokens is supported.
        self.mount_dlf_meta_token = mount_dlf_meta_token
        # The list of added configuration types.
        self.support_add_config_types = support_add_config_types
        # Specifies whether data backup is supported. Valid values:
        # 
        # - **1**: Data backup is supported.
        # - **2**: Data backup is not supported.
        self.support_backup = support_backup
        # Specifies whether instances with free compute resources can be converted to pay-as-you-go instances. A value of true indicates that the conversion is supported. A value of false indicates that the conversion is not supported.
        self.support_convert_compute_free_to_post_paid = support_convert_compute_free_to_post_paid
        # Specifies whether creating agents is supported.
        self.support_create_agent = support_create_agent
        # Specifies whether creating compute groups of instance types other than standard is supported.
        self.support_create_non_standard_node_group = support_create_non_standard_node_group
        # Specifies whether elastic ephemeral disks are supported.
        self.support_eed = support_eed
        # Specifies whether AI functions are supported.
        self.support_enable_ai = support_enable_ai
        # Specifies whether enabling SSL is supported.
        self.support_enable_ssl = support_enable_ssl
        # Specifies whether fast restart is supported during configuration changes.
        self.support_fast_mode_modify_config = support_fast_mode_modify_config
        # Specifies whether modifying resources by using fast restart is supported.
        self.support_fast_mode_modify_resource = support_fast_mode_modify_resource
        # Specifies whether fast restart is supported.
        self.support_fast_restart = support_fast_restart
        # Specifies whether FE gateways are supported.
        self.support_fe_gateway = support_fe_gateway
        # Specifies whether custom domain names are supported.
        self.support_host_alias = support_host_alias
        # Specifies whether modifying the time zone is supported.
        self.support_modify_timezone = support_modify_timezone
        # Specifies whether deploying Observers across multiple zones is supported.
        self.support_multi_az = support_multi_az
        # Specifies whether using compute nodes is supported.
        self.use_compute_node = use_compute_node
        # The reason code for why KV compute groups cannot be created. This parameter is empty if KV compute groups are supported.
        self.kv_compute_group_unavailable_reason = kv_compute_group_unavailable_reason
        # The list of reserved managed KV volume sets. This list is not returned in the current version.
        self.managed_kv_volume_sets = managed_kv_volume_sets
        # The reason code for why multimodal compute groups cannot be created. This parameter is empty if multimodal compute groups are supported.
        self.multimodal_compute_group_unavailable_reason = multimodal_compute_group_unavailable_reason
        # Specifies whether Compaction Service is supported.
        self.support_compaction_service = support_compaction_service
        # Specifies whether the Compaction Service whitelist feature is supported.
        self.support_compaction_service_white_list = support_compaction_service_white_list
        # Specifies whether the current instance supports creating KV compute groups.
        self.support_kv_compute_group = support_kv_compute_group
        # Specifies whether load-based auto scaling rules are supported.
        self.support_load_based_auto_scaling = support_load_based_auto_scaling
        # Specifies whether the current instance supports creating multimodal compute groups.
        self.support_multimodal_compute_group = support_multimodal_compute_group
        # Specifies whether the software version of the current instance supports configuring separate data disks and write-ahead log disks for KV compute groups.
        self.support_split_kv_disks = support_split_kv_disks
        # The types of compute groups that can be created in the current DPI engine version.
        self.supported_warehouse_types = supported_warehouse_types

    def validate(self):
        if self.managed_kv_volume_sets:
            for v1 in self.managed_kv_volume_sets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.console_control_restart is not None:
            result['ConsoleControlRestart'] = self.console_control_restart

        if self.enable_manage_mv is not None:
            result['EnableManageMv'] = self.enable_manage_mv

        if self.full_managed_security_group is not None:
            result['FullManagedSecurityGroup'] = self.full_managed_security_group

        if self.mount_dlf_meta_token is not None:
            result['MountDlfMetaToken'] = self.mount_dlf_meta_token

        if self.support_add_config_types is not None:
            result['SupportAddConfigTypes'] = self.support_add_config_types

        if self.support_backup is not None:
            result['SupportBackup'] = self.support_backup

        if self.support_convert_compute_free_to_post_paid is not None:
            result['SupportConvertComputeFreeToPostPaid'] = self.support_convert_compute_free_to_post_paid

        if self.support_create_agent is not None:
            result['SupportCreateAgent'] = self.support_create_agent

        if self.support_create_non_standard_node_group is not None:
            result['SupportCreateNonStandardNodeGroup'] = self.support_create_non_standard_node_group

        if self.support_eed is not None:
            result['SupportEed'] = self.support_eed

        if self.support_enable_ai is not None:
            result['SupportEnableAi'] = self.support_enable_ai

        if self.support_enable_ssl is not None:
            result['SupportEnableSSL'] = self.support_enable_ssl

        if self.support_fast_mode_modify_config is not None:
            result['SupportFastModeModifyConfig'] = self.support_fast_mode_modify_config

        if self.support_fast_mode_modify_resource is not None:
            result['SupportFastModeModifyResource'] = self.support_fast_mode_modify_resource

        if self.support_fast_restart is not None:
            result['SupportFastRestart'] = self.support_fast_restart

        if self.support_fe_gateway is not None:
            result['SupportFeGateway'] = self.support_fe_gateway

        if self.support_host_alias is not None:
            result['SupportHostAlias'] = self.support_host_alias

        if self.support_modify_timezone is not None:
            result['SupportModifyTimezone'] = self.support_modify_timezone

        if self.support_multi_az is not None:
            result['SupportMultiAZ'] = self.support_multi_az

        if self.use_compute_node is not None:
            result['UseComputeNode'] = self.use_compute_node

        if self.kv_compute_group_unavailable_reason is not None:
            result['kvComputeGroupUnavailableReason'] = self.kv_compute_group_unavailable_reason

        result['managedKvVolumeSets'] = []
        if self.managed_kv_volume_sets is not None:
            for k1 in self.managed_kv_volume_sets:
                result['managedKvVolumeSets'].append(k1.to_map() if k1 else None)

        if self.multimodal_compute_group_unavailable_reason is not None:
            result['multimodalComputeGroupUnavailableReason'] = self.multimodal_compute_group_unavailable_reason

        if self.support_compaction_service is not None:
            result['supportCompactionService'] = self.support_compaction_service

        if self.support_compaction_service_white_list is not None:
            result['supportCompactionServiceWhiteList'] = self.support_compaction_service_white_list

        if self.support_kv_compute_group is not None:
            result['supportKvComputeGroup'] = self.support_kv_compute_group

        if self.support_load_based_auto_scaling is not None:
            result['supportLoadBasedAutoScaling'] = self.support_load_based_auto_scaling

        if self.support_multimodal_compute_group is not None:
            result['supportMultimodalComputeGroup'] = self.support_multimodal_compute_group

        if self.support_split_kv_disks is not None:
            result['supportSplitKvDisks'] = self.support_split_kv_disks

        if self.supported_warehouse_types is not None:
            result['supportedWarehouseTypes'] = self.supported_warehouse_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConsoleControlRestart') is not None:
            self.console_control_restart = m.get('ConsoleControlRestart')

        if m.get('EnableManageMv') is not None:
            self.enable_manage_mv = m.get('EnableManageMv')

        if m.get('FullManagedSecurityGroup') is not None:
            self.full_managed_security_group = m.get('FullManagedSecurityGroup')

        if m.get('MountDlfMetaToken') is not None:
            self.mount_dlf_meta_token = m.get('MountDlfMetaToken')

        if m.get('SupportAddConfigTypes') is not None:
            self.support_add_config_types = m.get('SupportAddConfigTypes')

        if m.get('SupportBackup') is not None:
            self.support_backup = m.get('SupportBackup')

        if m.get('SupportConvertComputeFreeToPostPaid') is not None:
            self.support_convert_compute_free_to_post_paid = m.get('SupportConvertComputeFreeToPostPaid')

        if m.get('SupportCreateAgent') is not None:
            self.support_create_agent = m.get('SupportCreateAgent')

        if m.get('SupportCreateNonStandardNodeGroup') is not None:
            self.support_create_non_standard_node_group = m.get('SupportCreateNonStandardNodeGroup')

        if m.get('SupportEed') is not None:
            self.support_eed = m.get('SupportEed')

        if m.get('SupportEnableAi') is not None:
            self.support_enable_ai = m.get('SupportEnableAi')

        if m.get('SupportEnableSSL') is not None:
            self.support_enable_ssl = m.get('SupportEnableSSL')

        if m.get('SupportFastModeModifyConfig') is not None:
            self.support_fast_mode_modify_config = m.get('SupportFastModeModifyConfig')

        if m.get('SupportFastModeModifyResource') is not None:
            self.support_fast_mode_modify_resource = m.get('SupportFastModeModifyResource')

        if m.get('SupportFastRestart') is not None:
            self.support_fast_restart = m.get('SupportFastRestart')

        if m.get('SupportFeGateway') is not None:
            self.support_fe_gateway = m.get('SupportFeGateway')

        if m.get('SupportHostAlias') is not None:
            self.support_host_alias = m.get('SupportHostAlias')

        if m.get('SupportModifyTimezone') is not None:
            self.support_modify_timezone = m.get('SupportModifyTimezone')

        if m.get('SupportMultiAZ') is not None:
            self.support_multi_az = m.get('SupportMultiAZ')

        if m.get('UseComputeNode') is not None:
            self.use_compute_node = m.get('UseComputeNode')

        if m.get('kvComputeGroupUnavailableReason') is not None:
            self.kv_compute_group_unavailable_reason = m.get('kvComputeGroupUnavailableReason')

        self.managed_kv_volume_sets = []
        if m.get('managedKvVolumeSets') is not None:
            for k1 in m.get('managedKvVolumeSets'):
                temp_model = main_models.GetInstanceFeatureGateResponseBodyDataManagedKvVolumeSets()
                self.managed_kv_volume_sets.append(temp_model.from_map(k1))

        if m.get('multimodalComputeGroupUnavailableReason') is not None:
            self.multimodal_compute_group_unavailable_reason = m.get('multimodalComputeGroupUnavailableReason')

        if m.get('supportCompactionService') is not None:
            self.support_compaction_service = m.get('supportCompactionService')

        if m.get('supportCompactionServiceWhiteList') is not None:
            self.support_compaction_service_white_list = m.get('supportCompactionServiceWhiteList')

        if m.get('supportKvComputeGroup') is not None:
            self.support_kv_compute_group = m.get('supportKvComputeGroup')

        if m.get('supportLoadBasedAutoScaling') is not None:
            self.support_load_based_auto_scaling = m.get('supportLoadBasedAutoScaling')

        if m.get('supportMultimodalComputeGroup') is not None:
            self.support_multimodal_compute_group = m.get('supportMultimodalComputeGroup')

        if m.get('supportSplitKvDisks') is not None:
            self.support_split_kv_disks = m.get('supportSplitKvDisks')

        if m.get('supportedWarehouseTypes') is not None:
            self.supported_warehouse_types = m.get('supportedWarehouseTypes')

        return self

class GetInstanceFeatureGateResponseBodyDataManagedKvVolumeSets(DaraModel):
    def __init__(
        self,
        data_volume: str = None,
        set_id: str = None,
        wal_volume: str = None,
        warehouse_name: str = None,
    ):
        # The name of the data storage volume in the volume set.
        self.data_volume = data_volume
        # The ID of the reserved volume set.
        self.set_id = set_id
        # The name of the write-ahead log storage volume in the volume set.
        self.wal_volume = wal_volume
        # The name of the compute group associated with the volume set.
        self.warehouse_name = warehouse_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_volume is not None:
            result['dataVolume'] = self.data_volume

        if self.set_id is not None:
            result['setId'] = self.set_id

        if self.wal_volume is not None:
            result['walVolume'] = self.wal_volume

        if self.warehouse_name is not None:
            result['warehouseName'] = self.warehouse_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataVolume') is not None:
            self.data_volume = m.get('dataVolume')

        if m.get('setId') is not None:
            self.set_id = m.get('setId')

        if m.get('walVolume') is not None:
            self.wal_volume = m.get('walVolume')

        if m.get('warehouseName') is not None:
            self.warehouse_name = m.get('warehouseName')

        return self

