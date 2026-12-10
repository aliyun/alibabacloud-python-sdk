# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class CreateWuyingServerRequest(DaraModel):
    def __init__(
        self,
        amount: int = None,
        auto_pay: bool = None,
        auto_renew: bool = None,
        bandwidth: int = None,
        biz_region_id: str = None,
        charge_type: str = None,
        data_disk: List[main_models.CreateWuyingServerRequestDataDisk] = None,
        erdma_enabled: bool = None,
        gpu_driver_version: str = None,
        host_name: str = None,
        idempotence_token: str = None,
        image_id: str = None,
        max_price: float = None,
        model_config: main_models.CreateWuyingServerRequestModelConfig = None,
        network_strategy_type: str = None,
        office_site_id: str = None,
        password: str = None,
        period: int = None,
        period_unit: str = None,
        product_type: str = None,
        promotion_id: str = None,
        saving_plan_id: str = None,
        server_instance_type: str = None,
        server_port_range: str = None,
        sub_pay_type: str = None,
        system_disk_category: str = None,
        system_disk_performance_level: str = None,
        system_disk_size: int = None,
        v_switch_ids: List[str] = None,
        virtual_node_pool_id: str = None,
        wuying_server_name: str = None,
    ):
        # The number of workstations to create. Default value: `1`. Valid values: 1 to 100.
        self.amount = amount
        # Specifies whether to enable automatic payment. Default value: `false`.
        # 
        # - `true`: attempts to automatically pay when the order is placed.
        # - `false`: requires manual payment after the order is created.
        # 
        # A returned workstation ID does not indicate that the resource has been created. You must still confirm that the order payment is completed and query the workstation status.
        self.auto_pay = auto_pay
        # Specifies whether to enable auto-renewal. Default value: `false`.
        # 
        # - `true`: enables auto-renewal.
        # - `false`: disables auto-renewal.
        # 
        # Whether this parameter can be configured depends on the sales rules of the selected billing method.
        self.auto_renew = auto_renew
        # The bandwidth. Unit: Mbit/s. If this parameter is specified, the value must be greater than 0 and cannot exceed 1000.
        # 
        # This parameter is required when `NetworkStrategyType` is set to `DirectIp`. The value must also meet the actual available configurations of the target region and office network.
        self.bandwidth = bandwidth
        # The region ID.
        self.biz_region_id = biz_region_id
        # The billing method. **This parameter is required.** If this parameter is not specified or an unrecognized value is specified, `InvalidParameter.chargeType` is returned.
        # 
        # - `PrePaid`: subscription. You must specify both `Period` and `PeriodUnit`, and use the matching `SubPayType=prePaid`.
        # - `PostPaid`: pay-as-you-go. The sub-billing method and specification must support the corresponding sales method.
        self.charge_type = charge_type
        # The list of data cloud disks. This parameter is optional. You can configure up to 16 data cloud disks, and the number cannot exceed the maximum number supported by the selected workstation specification. The data cloud disk types and performance levels in the same request must be the same. The capacity of each data cloud disk is verified separately.
        self.data_disk = data_disk
        # Specifies whether to enable the dedicated eRDMA NIC.
        # 
        # - `true`: enabled.
        # - `false`: disabled.
        self.erdma_enabled = erdma_enabled
        # The configuration version of the GPU driver, such as grid19.
        self.gpu_driver_version = gpu_driver_version
        # The hostname. The limits are as follows:
        # 
        # - The hostname cannot start or end with a period (.) or a hyphen (-). Consecutive periods or hyphens are not allowed.
        # 
        # - Windows workstation: The hostname must be 2 to 15 characters in length. Periods (.) are not supported. Consecutive hyphens are not allowed. The hostname cannot contain only digits. It can contain uppercase and lowercase letters, digits, and hyphens (-).
        # 
        # - Linux workstation:
        # 
        #   - The hostname must be 2 to 64 characters in length. Multiple periods (.) are supported. The string between two periods is a segment, and each segment can contain uppercase and lowercase letters, digits, and hyphens (-).
        # 
        #   - You can use the `${instance_id}` placeholder to write the instance ID into the `HostName` parameter. For example, if `HostName` is set to `k8s-${instance_id}` and the created ECS instance ID is `i-123abc****`, the hostname of the instance is `k8s-i-123abc****`.
        # 
        # - When you create multiple workstation instances at a time, you can use the `name_prefix[begin_number,bits]name_suffix` naming format to uniformly name the workstations. For example, if `HostName` is set to `ecd-[1,4]-test`, the hostname of the first workstation is `ecd-0001-test`, the hostname of the second workstation is `ecd-0002-test`, and so on.
        # 
        #   - `name_prefix`: the prefix of the hostname.
        # 
        #   - `[begin_number,bits]`: the sequential number in the hostname.
        # 
        #     - `begin_number`: the starting number. Valid values: 0 to 999999. Default value: 0. If the specified value is invalid, it is set to 0.
        # 
        #     - `bits`: the number of digits. Valid values: 1 to 6. Default value: 6. If the specified value is invalid, it is set to 6.
        # 
        #   - `name_suffix`: the suffix of the hostname.
        self.host_name = host_name
        # The idempotence token that ensures the uniqueness of the operation.
        self.idempotence_token = idempotence_token
        # The ID of the workstation image. **This parameter is required when you create a workstation by calling this operation.** If this parameter is not specified, `InvalidParameter.imageId` is returned.
        # 
        # You can call [ListImage](~~ListImage~~) to obtain the image ID applicable to the target workstation.
        self.image_id = image_id
        # The maximum bid for a preemptible workstation. This parameter is required when `ChargeType` is set to `PostPaid` and `SubPayType` is set to `spot`. If this parameter is not specified, `InvalidParameter.maxPrice` is returned. The final availability depends on the preemptible sales rules of the target specification.
        self.max_price = max_price
        # The model configuration of the model workstation. This parameter is required when `ProductType` is set to `WuyingModelServer`. It includes the model identifier, access method, and runtime configuration.
        self.model_config = model_config
        # The network policy type (invitational preview).
        self.network_strategy_type = network_strategy_type
        # The ID of the office network. To specify an office network, specify the ID of an available office network for the current account in the target region.
        # 
        # If this parameter is not specified, the service attempts to reuse a valid office network configured for the current account in the region. If no reusable network is available, a default office network is created. If this process fails, the workstation creation fails.
        # 
        # The office network ID is different from the region ID and zone ID. You cannot use the zone ID returned by [ListZones](~~ListZones~~) as a substitute.
        self.office_site_id = office_site_id
        # The logon password of the workstation. **This parameter is required when you create a workstation by calling this operation.** If this parameter is not specified, `InvalidParameter.password` is returned.
        # 
        # The password must be 8 to 30 characters in length and must contain at least three of the following character types: uppercase letters, lowercase letters, digits, and special characters. Spaces, Chinese characters, backslashes, and double quotation marks are not supported. The supported special characters are:
        # 
        # ~~~text
        # ()`~!@#$%^&*-_+=|{}[]:;\"<>,.?/
        # ~~~
        # 
        # The password of a Windows workstation cannot start with a forward slash `/`.
        self.password = password
        # The numeric part of the subscription duration. This parameter is used together with `PeriodUnit`.
        # 
        # **This parameter is required when `ChargeType` is set to `PrePaid`, and `PeriodUnit` must also be specified. This parameter has no default value.** If this parameter is not specified, `InvalidParameter.period` is returned (HTTP status code: 400). For example, `Period=1` and `PeriodUnit=Month` indicate a subscription duration of one month.
        # 
        # The numeric value and unit are verified based on the requested combination and are not automatically converted to other periods. The subscription duration must comply with the sales rules of the target workstation product. If the order verification determines that the combination exceeds the allowed range, `OrderPeriod.Invalid` is returned (HTTP status code: 400).
        self.period = period
        # The unit of the subscription duration. This parameter is used together with `Period`.
        # 
        # **This parameter is required when `ChargeType` is set to `PrePaid`, and `Period` must also be specified.** If this parameter is not specified or an unrecognized unit is specified, `InvalidParameter.periodUnit` is returned (HTTP status code: 400). The value is case-sensitive.
        # 
        # The following units are recognized by this operation:
        # 
        # - `Hour`: hour.
        # - `Day`: day.
        # - `Week`: week.
        # - `Month`: month.
        # - `Year`: year.
        # 
        # The actual combination of unit and numeric value that can be purchased must comply with the sales rules of the target workstation product. A recognized unit does not mean that the combination can definitely be purchased.
        self.period_unit = period_unit
        # The product type. For a model creation workstation, set this parameter to `WuyingModelServer`.
        self.product_type = product_type
        # The ID of the discount.
        # 
        # 
        # > If `PromotionId` is specified, the system attempts to apply the corresponding discount.
        self.promotion_id = promotion_id
        # The ID of the savings plan.
        self.saving_plan_id = saving_plan_id
        # The workstation specification. **This parameter is required.** If this parameter is not specified, `InvalidParameter.serverInstanceType` is returned.
        # 
        # You can call [ListNodeInstanceType](~~ListNodeInstanceType~~) to query the specifications available for purchase in the target region and confirm that they support the selected billing method.
        self.server_instance_type = server_instance_type
        # The range of service ports.
        self.server_port_range = server_port_range
        # The sub-billing method. This parameter must match `ChargeType` and the sales method of the target specification.
        # 
        # Billing combinations for Enterprise Edition workstations:
        # 
        # - `ChargeType=PrePaid`: use `prePaid`, which indicates subscription. It cannot be used with `postPaid`.
        # - `ChargeType=PostPaid`: usually use `postPaid`, which indicates pay-as-you-go. If you use `spot` for preemptible billing, you must also specify `MaxPrice`, and the target specification must support this method.
        # 
        # If this parameter is not specified, the default value is `prePaid` for `PrePaid` and `postPaid` for `PostPaid`. Incompatible combinations may return `InvalidOrder.CommodityCodeNotMatch`.
        # 
        # The enum values are as follows. The actual availability depends on the sales method of the target resource. You cannot arbitrarily combine different billing methods.
        # 
        # - `prePaid`: subscription.
        # - `postPaid`: pay-as-you-go.
        # - `spot`: preemptible billing.
        # - `duration`: duration package.
        # - `mau`: pay-as-you-go based on monthly active users.
        # - `monthPackage`: monthly subscription.
        self.sub_pay_type = sub_pay_type
        # The type of the system cloud disk. Default value: `cloud_auto`.
        # 
        # - `cloud`: basic cloud disk.
        # - `cloud_efficiency`: ultra disk.
        # - `cloud_ssd`: standard SSD.
        # - `cloud_essd`: ESSD.
        # - `cloud_auto`: ESSD AutoPL disk.
        # 
        # If you set this parameter to `cloud_essd`, you must specify `SystemDiskPerformanceLevel`. The final availability is subject to the limits of the specification, region, and cloud disk capacity.
        self.system_disk_category = system_disk_category
        # The performance level of the ESSD system cloud disk. This parameter is required when `SystemDiskCategory` is set to `cloud_essd`.
        # 
        # - `PL0`: ESSD performance level 0.
        # - `PL1`: ESSD performance level 1.
        # - `PL2`: ESSD performance level 2.
        # - `PL3`: ESSD performance level 3.
        # 
        # The capacity must also meet the 10 GiB step size for system cloud disks: at least 20 GiB for PL0 and PL1, at least 470 GiB for PL2, and at least 1270 GiB for PL3.
        self.system_disk_performance_level = system_disk_performance_level
        # The size of the system cloud disk. Unit: GiB. Default value: `200`. The value must be a multiple of 10. The general valid range is 20 to 65536. The value must also meet the capacity limits of the selected cloud disk type and performance level.
        # 
        # The maximum size of a basic cloud disk is 2000 GiB. The maximum size of a standard SSD or ultra disk is 32768 GiB. If the system cloud disk capacity required by the selected image is greater than the requested value, the capacity required by the image is used during creation.
        self.system_disk_size = system_disk_size
        # The list of vSwitches in the office network.
        self.v_switch_ids = v_switch_ids
        # The ID of the existing virtual node pool. This parameter is optional. If this parameter is specified, the node pool must exist and belong to the current account.
        # 
        # This operation associates the workstation with an existing node pool and does not create a node pool. If this parameter is not specified, no association is established.
        self.virtual_node_pool_id = virtual_node_pool_id
        # The name of the workstation. A numeric suffix is automatically added when multiple workstations are created.
        self.wuying_server_name = wuying_server_name

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()
        if self.model_config:
            self.model_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.amount is not None:
            result['Amount'] = self.amount

        if self.auto_pay is not None:
            result['AutoPay'] = self.auto_pay

        if self.auto_renew is not None:
            result['AutoRenew'] = self.auto_renew

        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        result['DataDisk'] = []
        if self.data_disk is not None:
            for k1 in self.data_disk:
                result['DataDisk'].append(k1.to_map() if k1 else None)

        if self.erdma_enabled is not None:
            result['ErdmaEnabled'] = self.erdma_enabled

        if self.gpu_driver_version is not None:
            result['GpuDriverVersion'] = self.gpu_driver_version

        if self.host_name is not None:
            result['HostName'] = self.host_name

        if self.idempotence_token is not None:
            result['IdempotenceToken'] = self.idempotence_token

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.max_price is not None:
            result['MaxPrice'] = self.max_price

        if self.model_config is not None:
            result['ModelConfig'] = self.model_config.to_map()

        if self.network_strategy_type is not None:
            result['NetworkStrategyType'] = self.network_strategy_type

        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.password is not None:
            result['Password'] = self.password

        if self.period is not None:
            result['Period'] = self.period

        if self.period_unit is not None:
            result['PeriodUnit'] = self.period_unit

        if self.product_type is not None:
            result['ProductType'] = self.product_type

        if self.promotion_id is not None:
            result['PromotionId'] = self.promotion_id

        if self.saving_plan_id is not None:
            result['SavingPlanId'] = self.saving_plan_id

        if self.server_instance_type is not None:
            result['ServerInstanceType'] = self.server_instance_type

        if self.server_port_range is not None:
            result['ServerPortRange'] = self.server_port_range

        if self.sub_pay_type is not None:
            result['SubPayType'] = self.sub_pay_type

        if self.system_disk_category is not None:
            result['SystemDiskCategory'] = self.system_disk_category

        if self.system_disk_performance_level is not None:
            result['SystemDiskPerformanceLevel'] = self.system_disk_performance_level

        if self.system_disk_size is not None:
            result['SystemDiskSize'] = self.system_disk_size

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.virtual_node_pool_id is not None:
            result['VirtualNodePoolId'] = self.virtual_node_pool_id

        if self.wuying_server_name is not None:
            result['WuyingServerName'] = self.wuying_server_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Amount') is not None:
            self.amount = m.get('Amount')

        if m.get('AutoPay') is not None:
            self.auto_pay = m.get('AutoPay')

        if m.get('AutoRenew') is not None:
            self.auto_renew = m.get('AutoRenew')

        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.CreateWuyingServerRequestDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        if m.get('ErdmaEnabled') is not None:
            self.erdma_enabled = m.get('ErdmaEnabled')

        if m.get('GpuDriverVersion') is not None:
            self.gpu_driver_version = m.get('GpuDriverVersion')

        if m.get('HostName') is not None:
            self.host_name = m.get('HostName')

        if m.get('IdempotenceToken') is not None:
            self.idempotence_token = m.get('IdempotenceToken')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('MaxPrice') is not None:
            self.max_price = m.get('MaxPrice')

        if m.get('ModelConfig') is not None:
            temp_model = main_models.CreateWuyingServerRequestModelConfig()
            self.model_config = temp_model.from_map(m.get('ModelConfig'))

        if m.get('NetworkStrategyType') is not None:
            self.network_strategy_type = m.get('NetworkStrategyType')

        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('PeriodUnit') is not None:
            self.period_unit = m.get('PeriodUnit')

        if m.get('ProductType') is not None:
            self.product_type = m.get('ProductType')

        if m.get('PromotionId') is not None:
            self.promotion_id = m.get('PromotionId')

        if m.get('SavingPlanId') is not None:
            self.saving_plan_id = m.get('SavingPlanId')

        if m.get('ServerInstanceType') is not None:
            self.server_instance_type = m.get('ServerInstanceType')

        if m.get('ServerPortRange') is not None:
            self.server_port_range = m.get('ServerPortRange')

        if m.get('SubPayType') is not None:
            self.sub_pay_type = m.get('SubPayType')

        if m.get('SystemDiskCategory') is not None:
            self.system_disk_category = m.get('SystemDiskCategory')

        if m.get('SystemDiskPerformanceLevel') is not None:
            self.system_disk_performance_level = m.get('SystemDiskPerformanceLevel')

        if m.get('SystemDiskSize') is not None:
            self.system_disk_size = m.get('SystemDiskSize')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VirtualNodePoolId') is not None:
            self.virtual_node_pool_id = m.get('VirtualNodePoolId')

        if m.get('WuyingServerName') is not None:
            self.wuying_server_name = m.get('WuyingServerName')

        return self

class CreateWuyingServerRequestModelConfig(DaraModel):
    def __init__(
        self,
        model_access_method: str = None,
        model_id: str = None,
        served_model_name: str = None,
        server_run_config: main_models.CreateWuyingServerRequestModelConfigServerRunConfig = None,
    ):
        # The model access method. `Normal` indicates standard access, and `Lan` indicates LAN access. Default value: `Normal`.
        self.model_access_method = model_access_method
        # The actual model ID, which is obtained from the model list. This parameter is required for a model creation workstation.
        self.model_id = model_id
        # The custom model ID defined by the tenant. If this parameter is not specified, `ModelId` is used.
        self.served_model_name = served_model_name
        # The runtime configuration of the model service, which includes the Settings mode, maximum context, and maximum concurrent. This parameter is required for a model creation workstation. To use the default values of the specification, you can pass `{"SettingMode":"Basic"}`.
        self.server_run_config = server_run_config

    def validate(self):
        if self.server_run_config:
            self.server_run_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_access_method is not None:
            result['ModelAccessMethod'] = self.model_access_method

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.served_model_name is not None:
            result['ServedModelName'] = self.served_model_name

        if self.server_run_config is not None:
            result['ServerRunConfig'] = self.server_run_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModelAccessMethod') is not None:
            self.model_access_method = m.get('ModelAccessMethod')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ServedModelName') is not None:
            self.served_model_name = m.get('ServedModelName')

        if m.get('ServerRunConfig') is not None:
            temp_model = main_models.CreateWuyingServerRequestModelConfigServerRunConfig()
            self.server_run_config = temp_model.from_map(m.get('ServerRunConfig'))

        return self

class CreateWuyingServerRequestModelConfigServerRunConfig(DaraModel):
    def __init__(
        self,
        max_model_len: int = None,
        max_num_seqs: int = None,
        setting_mode: str = None,
    ):
        # The maximum context length of the model service. If this parameter is omitted, the default value of the selected specification is used. The value must be within the range allowed by the selected specification.
        self.max_model_len = max_model_len
        # The maximum concurrency of the model service. If this parameter is omitted, the recommended value `RecommendedMaxNumSeqs` of the selected specification is used. The value must be within the range allowed by the selected specification.
        self.max_num_seqs = max_num_seqs
        # The setting mode of the model service runtime configuration. `Basic` indicates basic settings, and `CustomStartupCommand` indicates a custom startup command. If this parameter is omitted or set to `null`, `Basic` is used.
        self.setting_mode = setting_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_model_len is not None:
            result['MaxModelLen'] = self.max_model_len

        if self.max_num_seqs is not None:
            result['MaxNumSeqs'] = self.max_num_seqs

        if self.setting_mode is not None:
            result['SettingMode'] = self.setting_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxModelLen') is not None:
            self.max_model_len = m.get('MaxModelLen')

        if m.get('MaxNumSeqs') is not None:
            self.max_num_seqs = m.get('MaxNumSeqs')

        if m.get('SettingMode') is not None:
            self.setting_mode = m.get('SettingMode')

        return self

class CreateWuyingServerRequestDataDisk(DaraModel):
    def __init__(
        self,
        data_disk_category: str = None,
        data_disk_performance_level: str = None,
        data_disk_size: int = None,
    ):
        # The type of the data cloud disk.
        # 
        # - `cloud`: basic cloud disk.
        # - `cloud_efficiency`: ultra disk.
        # - `cloud_ssd`: standard SSD.
        # - `cloud_essd`: ESSD.
        # - `cloud_auto`: ESSD AutoPL disk.
        # 
        # If this parameter is not specified, `cloud` is used. The final availability is subject to the limits of the specification, region, and cloud disk capacity.
        self.data_disk_category = data_disk_category
        # The performance level of the ESSD data cloud disk. This parameter takes effect when `cloud_essd` is used. Default value: `PL1`.
        # 
        # - `PL0`: ESSD performance level 0.
        # - `PL1`: ESSD performance level 1.
        # - `PL2`: ESSD performance level 2.
        # - `PL3`: ESSD performance level 3.
        # 
        # Based on the 10 GiB step size for data cloud disks, the minimum capacity is 10 GiB for PL0, 20 GiB for PL1, 470 GiB for PL2, and 1270 GiB for PL3.
        self.data_disk_performance_level = data_disk_performance_level
        # The size of the data cloud disk. Unit: GiB. This parameter is required when you configure a data cloud disk. The value must be a positive integer and a multiple of 10, and cannot exceed 65536.
        # 
        # The value must also fall within the capacity range of the selected cloud disk type: up to 2000 GiB for basic cloud disks, 20 to 32768 GiB for standard SSDs and ultra disks. ESSDs must also meet the minimum capacity requirements of the performance level.
        self.data_disk_size = data_disk_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_disk_category is not None:
            result['DataDiskCategory'] = self.data_disk_category

        if self.data_disk_performance_level is not None:
            result['DataDiskPerformanceLevel'] = self.data_disk_performance_level

        if self.data_disk_size is not None:
            result['DataDiskSize'] = self.data_disk_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataDiskCategory') is not None:
            self.data_disk_category = m.get('DataDiskCategory')

        if m.get('DataDiskPerformanceLevel') is not None:
            self.data_disk_performance_level = m.get('DataDiskPerformanceLevel')

        if m.get('DataDiskSize') is not None:
            self.data_disk_size = m.get('DataDiskSize')

        return self

