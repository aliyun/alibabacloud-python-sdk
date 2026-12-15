# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecs20140526 import models as main_models
from darabonba.model import DaraModel

class DescribePriceRequest(DaraModel):
    def __init__(
        self,
        data_disk: List[main_models.DescribePriceRequestDataDisk] = None,
        scheduler_options: main_models.DescribePriceRequestSchedulerOptions = None,
        system_disk: main_models.DescribePriceRequestSystemDisk = None,
        amount: int = None,
        assurance_times: str = None,
        capacity: int = None,
        dedicated_host_type: str = None,
        image_id: str = None,
        instance_amount: int = None,
        instance_cpu_core_count: int = None,
        instance_network_type: str = None,
        instance_type: str = None,
        instance_type_list: List[str] = None,
        internet_charge_type: str = None,
        internet_max_bandwidth_out: int = None,
        io_optimized: str = None,
        isp: str = None,
        offering_type: str = None,
        owner_account: str = None,
        owner_id: int = None,
        period: int = None,
        platform: str = None,
        price_unit: str = None,
        recurrence_rules: List[main_models.DescribePriceRequestRecurrenceRules] = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        resource_type: str = None,
        scope: str = None,
        spot_duration: int = None,
        spot_strategy: str = None,
        start_time: str = None,
        zone_id: str = None,
    ):
        self.data_disk = data_disk
        self.scheduler_options = scheduler_options
        self.system_disk = system_disk
        # The number of Elastic Compute Service (ECS) instances with specified configurations that you want to purchase in batch. Valid values: 1 to 1000.
        # 
        # Default value: 1.
        self.amount = amount
        # The total number of elasticity assurances. Valid value: Unlimited. Currently, only the unlimited mode within the effective period of the service is supported.
        # 
        # Default value: Unlimited.
        self.assurance_times = assurance_times
        # The capacity. Unit: GiB.
        self.capacity = capacity
        # The dedicated host type. You can call the [DescribeDedicatedHostTypes](https://help.aliyun.com/document_detail/134240.html) operation to query the most recent dedicated host type list.
        self.dedicated_host_type = dedicated_host_type
        # This parameter takes effect only when the ResourceType parameter is set to instance.
        # 
        # The image ID, which specifies the runtime environment to be loaded when the instance is started. You can call the [DescribeImages](https://help.aliyun.com/document_detail/25534.html) operation to query the available image resources. If you do not specify this parameter, the prices of Linux images are queried by default.
        self.image_id = image_id
        # The total number of instances to be reserved within an instance type.
        # 
        # Valid values: 1 to 1000.
        self.instance_amount = instance_amount
        # The total number of vCPUs for instances supported by the elasticity assurance. When you call the API operation, the system calculates the number of instances to be supported by the elasticity assurance based on the specified InstanceType parameter and rounds up the result.
        # 
        # > When you call the API operation to query the price of an elasticity assurance, you can specify only one of the InstanceCpuCoreCount and InstanceAmount parameters.
        self.instance_cpu_core_count = instance_cpu_core_count
        # The network type of the instance. Valid values:
        # 
        # - vpc: VPC.
        # - classic: classic network. The classic network is discontinued. For more information, see [Discontinuation notice](https://help.aliyun.com/document_detail/2833134.html).
        # 
        # Default value: vpc.
        self.instance_network_type = instance_network_type
        # The instance type. When the `ResourceType` parameter is set to `instance`, you must specify this parameter. For more information, see [Instance families](https://help.aliyun.com/document_detail/25378.html). You can also call the [DescribeInstanceTypes](https://help.aliyun.com/document_detail/25620.html) operation to obtain the most recent instance type list.
        self.instance_type = instance_type
        # The instance type. Currently, only a single instance type can be specified for the unlimited assurance service.
        self.instance_type_list = instance_type_list
        # The billing method for network bandwidth. Valid values:
        # 
        # - PayByBandwidth: pay-by-bandwidth.
        # - PayByTraffic: pay-by-traffic.
        # 
        # Default value: PayByTraffic.
        self.internet_charge_type = internet_charge_type
        # The maximum outbound public bandwidth. Unit: Mbit/s. Valid values: 0 to 100.
        # 
        # Default value: 0.
        self.internet_max_bandwidth_out = internet_max_bandwidth_out
        # Specifies whether the queried instance is an I/O optimized instance. Valid values:
        # 
        # - none: The instance is not I/O optimized.
        # - optimized: The instance is I/O optimized.
        # 
        # When the InstanceType parameter is set to a [Generation I](https://help.aliyun.com/document_detail/55263.html) instance type, the default value is none.
        # 
        # When the InstanceType parameter is set to a non-[Generation I](https://help.aliyun.com/document_detail/55263.html) instance type, the default value is optimized.
        self.io_optimized = io_optimized
        # The Internet service provider. Valid values: 
        # - cmcc: China Mobile.
        # - telecom: China Telecom.
        # - unicom: China Unicom.
        # - multiCarrier: multi-ISP.
        self.isp = isp
        # The payment type of the reserved instance. Valid values:
        # 
        # - No Upfront: no upfront.
        # - Partial Upfront: partial upfront.
        # - All Upfront: all upfront.
        self.offering_type = offering_type
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The billing cycle of the Elastic Compute Service (ECS) instance. Valid values:
        # 
        # <props="china">
        # - When the PriceUnit parameter is set to Month: 1 to 9.
        # - When the PriceUnit parameter is set to Year: 1 to 5.
        # - When the PriceUnit parameter is set to Hour: 1.
        # - When the PriceUnit parameter is set to Week: 1 to 4.
        # 
        # 
        # 
        # <props="intl">
        # - When the PriceUnit parameter is set to Month: 1 to 9.
        # - When the PriceUnit parameter is set to Year: 1 to 5.
        # - When the PriceUnit parameter is set to Hour: 1.
        # 
        # 
        # 
        # Default value: 1.
        self.period = period
        # The operating system type of the image used by the instance. Valid values: 
        # - Windows: Windows Server operating systems.
        # - Linux: Linux and Unix-like operating systems.
        self.platform = platform
        # The unit of the billing cycle for Elastic Compute Service (ECS). Valid values:
        # 
        # <props="china">
        # - Month: monthly billing.
        # - Year: yearly billing.
        # - Hour (default): hourly billing.
        # - Week: weekly billing.
        # 
        # 
        # 
        # <props="intl">
        # - Month: monthly billing.
        # - Year: yearly billing.
        # - Hour (default): hourly billing.
        self.price_unit = price_unit
        # The recurrence rules for the scheduled elasticity assurance.
        # 
        # <props="china">
        # 
        # > The scheduled elasticity assurance feature is available only in specific regions and for specific users. If you want to use this feature, [submit a ticket](https://selfservice.console.aliyun.com/ticket/createIndex).
        # 
        # 
        # 
        # <props="intl">
        # 
        # > The scheduled elasticity assurance feature is available only in specific regions and for specific users. If you want to use this feature, [submit a ticket](https://smartservice.console.aliyun.com/service/create-ticket-intl).
        self.recurrence_rules = recurrence_rules
        # The region ID. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/25609.html) operation to query the most recent region list.
        # 
        # This parameter is required.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The type of the target resource. Valid values:
        # - instance: queries the latest prices of ECS instances. When this value is used, you must specify the `InstanceType` parameter.
        # - disk: queries the latest prices of cloud disks. When this value is used, you must specify the `DataDisk.1.Category` and `DataDisk.1.Size` parameters.
        # - diskperformance: queries the latest prices of the provisioned performance of ESSD AutoPL disks. You must specify the `DataDisk.1.Category` and `DataDisk.1.ProvisionedIops` parameters.
        # - bandwidth: queries the latest prices of bandwidth.
        # - ddh: queries the latest prices of dedicated hosts.
        # - ElasticityAssurance: queries the prices of elasticity assurances. When this value is used, you must specify the `InstanceType` parameter.
        # - CapacityReservation: queries the prices of capacity reservations. When this value is used, you must specify the `InstanceType` parameter.
        # 
        # Default value: instance.
        self.resource_type = resource_type
        # The scope of the reserved instance. Valid values: 
        #    
        # - Region: region-level. 
        # - Zone: zone-level.
        # 
        # Default value: Region.
        self.scope = scope
        # The protection period of the spot instance. Unit: hours. Default value: 1. Valid values:
        # - 1: Alibaba Cloud guarantees that the spot instance runs for 1 hour after it is created and is not subject to automatic release. After 1 hour, the system automatically compares your bid with the marketplace price and checks resource inventory to determine whether to retain or revoke the spot instance.
        # - 0: Alibaba Cloud does not guarantee that the spot instance runs for 1 hour after it is created. The system automatically compares your bid with the marketplace price and checks resource inventory to determine whether to retain or revoke the spot instance.
        # 
        # Alibaba Cloud sends a notification through an ECS system event 5 minutes before the spot instance is revoked. Spot instances support billing by the second. We recommend that you select an appropriate protection period based on the execution duration of your specific tasks.
        # 
        # > This parameter takes effect only when SpotStrategy is set to SpotWithPriceLimit or SpotAsPriceGo.
        self.spot_duration = spot_duration
        # The preemption policy for the pay-as-you-go instance. Valid values:
        # - NoSpot: regular pay-as-you-go instance.
        # - SpotWithPriceLimit: spot instance with a specified maximum price.
        # - SpotAsPriceGo: spot instance for which the system automatically bids up to the pay-as-you-go price.
        # 
        # Default value: NoSpot.
        # 
        # > This parameter takes effect only when `PriceUnit` is set to `Hour` and `Period` is set to `1`. The default value of `PriceUnit` is `Hour` and the default value of `Period` is `1`. Therefore, you do not need to specify `PriceUnit` and `Period` when you configure this parameter.
        self.spot_strategy = spot_strategy
        # The effective period of the scheduled elasticity assurance service. Specify the time in the ISO 8601 standard in the yyyy-MM-ddTHH:mm:ssZ format. The time must be in UTC. For more information, see [ISO 8601](https://help.aliyun.com/document_detail/25696.html).
        self.start_time = start_time
        # The zone ID.
        # 
        # > The prices of spot instances may vary across zones. When you query the prices of spot instances, we recommend that you specify ZoneId to query the prices in a specific zone.
        self.zone_id = zone_id

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()
        if self.scheduler_options:
            self.scheduler_options.validate()
        if self.system_disk:
            self.system_disk.validate()
        if self.recurrence_rules:
            for v1 in self.recurrence_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DataDisk'] = []
        if self.data_disk is not None:
            for k1 in self.data_disk:
                result['DataDisk'].append(k1.to_map() if k1 else None)

        if self.scheduler_options is not None:
            result['SchedulerOptions'] = self.scheduler_options.to_map()

        if self.system_disk is not None:
            result['SystemDisk'] = self.system_disk.to_map()

        if self.amount is not None:
            result['Amount'] = self.amount

        if self.assurance_times is not None:
            result['AssuranceTimes'] = self.assurance_times

        if self.capacity is not None:
            result['Capacity'] = self.capacity

        if self.dedicated_host_type is not None:
            result['DedicatedHostType'] = self.dedicated_host_type

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.instance_amount is not None:
            result['InstanceAmount'] = self.instance_amount

        if self.instance_cpu_core_count is not None:
            result['InstanceCpuCoreCount'] = self.instance_cpu_core_count

        if self.instance_network_type is not None:
            result['InstanceNetworkType'] = self.instance_network_type

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.instance_type_list is not None:
            result['InstanceTypeList'] = self.instance_type_list

        if self.internet_charge_type is not None:
            result['InternetChargeType'] = self.internet_charge_type

        if self.internet_max_bandwidth_out is not None:
            result['InternetMaxBandwidthOut'] = self.internet_max_bandwidth_out

        if self.io_optimized is not None:
            result['IoOptimized'] = self.io_optimized

        if self.isp is not None:
            result['Isp'] = self.isp

        if self.offering_type is not None:
            result['OfferingType'] = self.offering_type

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.period is not None:
            result['Period'] = self.period

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.price_unit is not None:
            result['PriceUnit'] = self.price_unit

        result['RecurrenceRules'] = []
        if self.recurrence_rules is not None:
            for k1 in self.recurrence_rules:
                result['RecurrenceRules'].append(k1.to_map() if k1 else None)

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.spot_duration is not None:
            result['SpotDuration'] = self.spot_duration

        if self.spot_strategy is not None:
            result['SpotStrategy'] = self.spot_strategy

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.DescribePriceRequestDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        if m.get('SchedulerOptions') is not None:
            temp_model = main_models.DescribePriceRequestSchedulerOptions()
            self.scheduler_options = temp_model.from_map(m.get('SchedulerOptions'))

        if m.get('SystemDisk') is not None:
            temp_model = main_models.DescribePriceRequestSystemDisk()
            self.system_disk = temp_model.from_map(m.get('SystemDisk'))

        if m.get('Amount') is not None:
            self.amount = m.get('Amount')

        if m.get('AssuranceTimes') is not None:
            self.assurance_times = m.get('AssuranceTimes')

        if m.get('Capacity') is not None:
            self.capacity = m.get('Capacity')

        if m.get('DedicatedHostType') is not None:
            self.dedicated_host_type = m.get('DedicatedHostType')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('InstanceAmount') is not None:
            self.instance_amount = m.get('InstanceAmount')

        if m.get('InstanceCpuCoreCount') is not None:
            self.instance_cpu_core_count = m.get('InstanceCpuCoreCount')

        if m.get('InstanceNetworkType') is not None:
            self.instance_network_type = m.get('InstanceNetworkType')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('InstanceTypeList') is not None:
            self.instance_type_list = m.get('InstanceTypeList')

        if m.get('InternetChargeType') is not None:
            self.internet_charge_type = m.get('InternetChargeType')

        if m.get('InternetMaxBandwidthOut') is not None:
            self.internet_max_bandwidth_out = m.get('InternetMaxBandwidthOut')

        if m.get('IoOptimized') is not None:
            self.io_optimized = m.get('IoOptimized')

        if m.get('Isp') is not None:
            self.isp = m.get('Isp')

        if m.get('OfferingType') is not None:
            self.offering_type = m.get('OfferingType')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('PriceUnit') is not None:
            self.price_unit = m.get('PriceUnit')

        self.recurrence_rules = []
        if m.get('RecurrenceRules') is not None:
            for k1 in m.get('RecurrenceRules'):
                temp_model = main_models.DescribePriceRequestRecurrenceRules()
                self.recurrence_rules.append(temp_model.from_map(k1))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('SpotDuration') is not None:
            self.spot_duration = m.get('SpotDuration')

        if m.get('SpotStrategy') is not None:
            self.spot_strategy = m.get('SpotStrategy')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribePriceRequestRecurrenceRules(DaraModel):
    def __init__(
        self,
        end_hour: int = None,
        recurrence_type: str = None,
        recurrence_value: str = None,
        start_hour: int = None,
    ):
        # The end hour of the scheduled assurance. The value must be an exact hour.
        self.end_hour = end_hour
        # The policy type of the recurrence rule. Valid values:
        # - Daily: repeats daily.
        # - Weekly: repeats weekly.
        # - Monthly: repeats monthly.
        # 
        # > You must specify both `RecurrenceType` and `RecurrenceValue`.
        self.recurrence_type = recurrence_type
        # The execution value of the recurrence rule.
        # 
        # - If `RecurrenceType` is set to `Daily`, you can specify only one value. Valid values: 1 to 31. This value indicates the interval in days.
        # - If `RecurrenceType` is set to `Weekly`, you can specify multiple values separated by commas (,). The values 0, 1, 2, 3, 4, 5, and 6 represent Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, and Saturday. For example, `1,2` indicates Monday and Tuesday.
        # - If `RecurrenceType` is set to `Monthly`, the format is `A-B`. Valid values of A and B: 1 to 31. B must be greater than or equal to A. For example, `1-5` indicates the 1st to the 5th day of each month.
        # 
        # > You must specify both `RecurrenceType` and `RecurrenceValue`.
        self.recurrence_value = recurrence_value
        # The start hour of the effective period for the scheduled assurance. The value must be an exact hour.
        # 
        # > You must specify both StartHour and EndHour, and the difference between them must be at least 4 hours.
        self.start_hour = start_hour

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_hour is not None:
            result['EndHour'] = self.end_hour

        if self.recurrence_type is not None:
            result['RecurrenceType'] = self.recurrence_type

        if self.recurrence_value is not None:
            result['RecurrenceValue'] = self.recurrence_value

        if self.start_hour is not None:
            result['StartHour'] = self.start_hour

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndHour') is not None:
            self.end_hour = m.get('EndHour')

        if m.get('RecurrenceType') is not None:
            self.recurrence_type = m.get('RecurrenceType')

        if m.get('RecurrenceValue') is not None:
            self.recurrence_value = m.get('RecurrenceValue')

        if m.get('StartHour') is not None:
            self.start_hour = m.get('StartHour')

        return self

class DescribePriceRequestSystemDisk(DaraModel):
    def __init__(
        self,
        category: str = None,
        performance_level: str = None,
        size: int = None,
        storage_cluster_id: str = None,
    ):
        # The category of the system disk. When you query the price of the system disk, you must specify the `ImageId` parameter. Valid values:
        # 
        # - cloud: basic disk.
        # - cloud_efficiency: ultra disk.
        # - cloud_ssd: standard SSD.
        # - ephemeral_ssd: local SSD.
        # - cloud_essd: enterprise SSD.
        # - cloud_auto: ESSD AutoPL disk.
        # <props="china">
        # - cloud_essd_entry: ESSD Entry disk.
        # 
        # 
        # Default values:
        # 
        # - When the InstanceType parameter is set to a retired instance type and the `IoOptimized` parameter is set to `none`, the default value is `cloud`.
        # - In other cases, the default value is `cloud_efficiency`.<props="china"> After January 30, 2026, for instance types that support only cloud_essd, the default value is changed from cloud_efficiency to cloud_essd PL0. For more information, see [Announcement](https://www.aliyun.com/notice/117844).
        self.category = category
        # The performance level of the system disk when the system disk is an enterprise SSD. This parameter takes effect only when the `SystemDiskCategory` parameter is set to `cloud_essd`. Valid values:
        # 
        # - PL0.
        # - PL1 (default).
        # - PL2.
        # - PL3.
        self.performance_level = performance_level
        # The size of the system disk. Unit: GiB. Valid values:
        # 
        # - Basic disk: 20 to 500.
        # - Enterprise SSD:
        #   - PL0: 1 to 2048.
        #   - PL1: 20 to 2048.
        #   - PL2: 461 to 2048.
        #   - PL3: 1261 to 2048.
        # - ESSD AutoPL disk: 1 to 2048.
        # - Other disk categories: 20 to 2048.
        # 
        # Default value: the maximum value between 20 and the size of the image specified by the ImageId parameter.
        self.size = size
        # The ID of the dedicated block storage cluster. If you want to use a disk in a dedicated block storage cluster as the system disk, specify this parameter.
        self.storage_cluster_id = storage_cluster_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.size is not None:
            result['Size'] = self.size

        if self.storage_cluster_id is not None:
            result['StorageClusterId'] = self.storage_cluster_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('StorageClusterId') is not None:
            self.storage_cluster_id = m.get('StorageClusterId')

        return self

class DescribePriceRequestSchedulerOptions(DaraModel):
    def __init__(
        self,
        dedicated_host_id: str = None,
        deployment_set_strategy: str = None,
    ):
        # This parameter takes effect only when the ResourceType parameter is set to instance.
        # 
        # The ID of the dedicated host. You can call the [DescribeDedicatedHosts](https://help.aliyun.com/document_detail/134242.html) operation to query the list of dedicated host IDs.
        self.dedicated_host_id = dedicated_host_id
        # The deployment set policy. Valid values:
        # - Availability: high availability policy.
        # - AvailabilityGroup: deployment set group high availability policy.
        # - LowLatency: low network latency policy.
        # - ProximityLooseDispersion: proximity loose dispersion policy.
        # 
        # > The API response includes the price details for `"Resource": "deploymentSet"` only when the policy is set to ProximityLooseDispersion. Other deployment set policies are free of charge, so the API response does not include the price information for `"Resource": "deploymentSet"`.
        self.deployment_set_strategy = deployment_set_strategy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dedicated_host_id is not None:
            result['DedicatedHostId'] = self.dedicated_host_id

        if self.deployment_set_strategy is not None:
            result['DeploymentSetStrategy'] = self.deployment_set_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DedicatedHostId') is not None:
            self.dedicated_host_id = m.get('DedicatedHostId')

        if m.get('DeploymentSetStrategy') is not None:
            self.deployment_set_strategy = m.get('DeploymentSetStrategy')

        return self

class DescribePriceRequestDataDisk(DaraModel):
    def __init__(
        self,
        category: str = None,
        performance_level: str = None,
        size: int = None,
        provisioned_iops: int = None,
        storage_cluster_id: str = None,
    ):
        # The category of data disk N. Valid values:
        # 
        # - cloud: basic disk.
        # - cloud_efficiency: ultra disk.
        # - cloud_ssd: standard SSD.
        # - ephemeral_ssd: local SSD.
        # - cloud_essd: enterprise SSD.
        # - cloud_auto: ESSD AutoPL disk.
        # <props="china">
        # - cloud_essd_entry: ESSD Entry disk.
        # 
        # 
        # Valid values of N: 1 to 16.
        self.category = category
        # The performance level of data disk N when the disk is an ESSD. This parameter takes effect only when `DataDisk.N.Category` is set to `cloud_essd`. Valid values:
        # 
        # - PL0.
        # - PL1 (default).
        # - PL2.
        # - PL3.
        # 
        # Valid values of N: 1 to 16.
        self.performance_level = performance_level
        # The size of data disk N. Unit: GiB. Valid values:
        # 
        # - cloud: 5 to 2000.
        # - cloud_efficiency: 20 to 32768.
        # - cloud_ssd: 20 to 32768.
        # - cloud_auto: 1 to 32768.
        # <props="china">
        # - cloud_essd_entry: 10 to 32768.
        # 
        # - cloud_essd: The valid values vary based on the value of `DataDisk.N.PerformanceLevel`.	
        #     - PL0: 1 to 32768.
        #     - PL1: 20 to 32768.
        #     - PL2: 461 to 32768.
        #     - PL3: 1261 to 32768.
        # - ephemeral_ssd: 5 to 800.
        # 
        # Valid values of N: 1 to 16.
        self.size = size
        # The provisioned read and write IOPS of the ESSD AutoPL disk. Valid values: 0 to min{50,000, 1000 × Capacity - Baseline performance}.
        # 
        # Baseline performance = min{1,800 + 50 × Capacity, 50,000}.
        # 
        # > This parameter is supported only when `DiskCategory` is set to `cloud_auto`. For more information, see [ESSD AutoPL disks](https://help.aliyun.com/document_detail/368372.html).
        self.provisioned_iops = provisioned_iops
        # The ID of the dedicated block storage cluster. If you want to use disk resources in a dedicated block storage cluster as data disks, set this parameter.
        self.storage_cluster_id = storage_cluster_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.size is not None:
            result['Size'] = self.size

        if self.provisioned_iops is not None:
            result['ProvisionedIops'] = self.provisioned_iops

        if self.storage_cluster_id is not None:
            result['StorageClusterId'] = self.storage_cluster_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('ProvisionedIops') is not None:
            self.provisioned_iops = m.get('ProvisionedIops')

        if m.get('StorageClusterId') is not None:
            self.storage_cluster_id = m.get('StorageClusterId')

        return self

