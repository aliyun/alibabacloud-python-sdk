# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class ListLoadBalancersResponseBody(DaraModel):
    def __init__(
        self,
        load_balancers: List[main_models.ListLoadBalancersResponseBodyLoadBalancers] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of Application Load Balancing instances.
        self.load_balancers = load_balancers
        # The maximum number of entries returned per request.
        self.max_results = max_results
        # Indicates whether a next token is returned for subsequent queries. Valid values:
        # - If **NextToken** is empty, no subsequent query is available.
        # - If **NextToken** is returned, the value indicates the token used to start the next query.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.load_balancers:
            for v1 in self.load_balancers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['LoadBalancers'] = []
        if self.load_balancers is not None:
            for k1 in self.load_balancers:
                result['LoadBalancers'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.load_balancers = []
        if m.get('LoadBalancers') is not None:
            for k1 in m.get('LoadBalancers'):
                temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancers()
                self.load_balancers.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListLoadBalancersResponseBodyLoadBalancers(DaraModel):
    def __init__(
        self,
        access_log_config: main_models.ListLoadBalancersResponseBodyLoadBalancersAccessLogConfig = None,
        address_allocated_mode: str = None,
        address_ip_version: str = None,
        address_type: str = None,
        bandwidth_package_id: str = None,
        create_time: str = None,
        dnsname: str = None,
        deletion_protection_config: main_models.ListLoadBalancersResponseBodyLoadBalancersDeletionProtectionConfig = None,
        ipv_6address_type: str = None,
        load_balancer_billing_config: main_models.ListLoadBalancersResponseBodyLoadBalancersLoadBalancerBillingConfig = None,
        load_balancer_bussiness_status: str = None,
        load_balancer_edition: str = None,
        load_balancer_id: str = None,
        load_balancer_name: str = None,
        load_balancer_operation_locks: List[main_models.ListLoadBalancersResponseBodyLoadBalancersLoadBalancerOperationLocks] = None,
        load_balancer_status: str = None,
        modification_protection_config: main_models.ListLoadBalancersResponseBodyLoadBalancersModificationProtectionConfig = None,
        resource_group_id: str = None,
        security_group_ids: List[str] = None,
        tags: List[main_models.ListLoadBalancersResponseBodyLoadBalancersTags] = None,
        vpc_id: str = None,
        zone_mappings: List[main_models.ListLoadBalancersResponseBodyLoadBalancersZoneMappings] = None,
    ):
        # The access log configuration structure.
        self.access_log_config = access_log_config
        # The address mode. Valid values:
        # 
        # - **Fixed**: Fixed IP mode. Indicates that a fixed IP address is used.
        # 
        # - **Dynamic**: Dynamic IP mode. Indicates that an IP address is dynamically allocated to each zone.
        self.address_allocated_mode = address_allocated_mode
        # The IP version. Valid values:
        # 
        # - **IPv4**: IPv4.
        # 
        # - **DualStack**: Dual-stack.
        self.address_ip_version = address_ip_version
        # The address type of the load balancing instance. Valid values:
        # 
        # - **Internet**: The load balancing instance has a public IP address. The DNS domain name is parsed to the public IP address, so it can be accessed in the public network environment.
        # 
        # - **Intranet**: The load balancing instance has only a private IP address. The DNS domain name is parsed to the private IP address, so it can only be accessed in the internal network environment of the VPC where the load balancing instance is deployed.
        self.address_type = address_type
        # The ID of the Internet Shared Bandwidth plan associated with the Internet-facing instance.
        self.bandwidth_package_id = bandwidth_package_id
        # The time when the resource was created. The time is displayed in UTC and follows the ISO 8601 standard in the YYYY-MM-DDTHH:mm:ssZ format.
        self.create_time = create_time
        # The DNS domain name.
        self.dnsname = dnsname
        # The deletion protection configuration.
        self.deletion_protection_config = deletion_protection_config
        # The IPv6 network address type of the Application Load Balancing instance. Valid values:
        # 
        # - **Internet**: Internet. The load balancing instance has a public IP address. The DNS domain name is parsed to the public IP address, so it can be accessed in the public network environment.
        # 
        # - **Intranet**: Private network. The load balancing instance has only a private IP address. The DNS domain name is parsed to the private IP address, so it can only be accessed in the internal network environment of the VPC where the load balancing instance is deployed.
        self.ipv_6address_type = ipv_6address_type
        # The billing configuration of the load balancing instance.
        self.load_balancer_billing_config = load_balancer_billing_config
        # The business status of the load balancing instance. Valid values:
        # 
        # - **Abnormal**: Abnormal.
        # 
        # - **Normal**: Normal.
        self.load_balancer_bussiness_status = load_balancer_bussiness_status
        # The edition of the load balancing instance. Different editions have different feature limits and billing policy. Valid values:
        # 
        # - **Basic**: Basic Edition.
        # 
        # - **Standard**: Standard Edition.
        # 
        # - **StandardWithWaf**: WAF-enhanced Edition.
        self.load_balancer_edition = load_balancer_edition
        # The instance ID of the Application Load Balancing instance.
        self.load_balancer_id = load_balancer_id
        # The name of the load balancing instance.
        self.load_balancer_name = load_balancer_name
        # The operation lock configuration of the load balancing instance.
        self.load_balancer_operation_locks = load_balancer_operation_locks
        # The instance status of the Application Load Balancing instance. Valid values:
        # 
        # - **Inactive**: Stopped. Indicates that the listeners of the instance no longer forward traffic.
        # 
        # - **Active**: Running.
        # 
        # - **Provisioning**: Creating.
        # 
        # - **Configuring**: Upgrade/Downgrade.
        # 
        # - **CreateFailed**: Creation failed.
        self.load_balancer_status = load_balancer_status
        # The modification protection configuration.
        self.modification_protection_config = modification_protection_config
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The security groups to which the Application Load Balancing instance is added.
        self.security_group_ids = security_group_ids
        # The list of tags.
        self.tags = tags
        # The ID of the virtual private cloud (VPC) where the Application Load Balancing instance is deployed.
        self.vpc_id = vpc_id
        # The list of zone and vSwitch mappings. A maximum of 10 zones can be returned. If the current region supports two or more zones, at least two zones are returned.
        self.zone_mappings = zone_mappings

    def validate(self):
        if self.access_log_config:
            self.access_log_config.validate()
        if self.deletion_protection_config:
            self.deletion_protection_config.validate()
        if self.load_balancer_billing_config:
            self.load_balancer_billing_config.validate()
        if self.load_balancer_operation_locks:
            for v1 in self.load_balancer_operation_locks:
                 if v1:
                    v1.validate()
        if self.modification_protection_config:
            self.modification_protection_config.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.zone_mappings:
            for v1 in self.zone_mappings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_log_config is not None:
            result['AccessLogConfig'] = self.access_log_config.to_map()

        if self.address_allocated_mode is not None:
            result['AddressAllocatedMode'] = self.address_allocated_mode

        if self.address_ip_version is not None:
            result['AddressIpVersion'] = self.address_ip_version

        if self.address_type is not None:
            result['AddressType'] = self.address_type

        if self.bandwidth_package_id is not None:
            result['BandwidthPackageId'] = self.bandwidth_package_id

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dnsname is not None:
            result['DNSName'] = self.dnsname

        if self.deletion_protection_config is not None:
            result['DeletionProtectionConfig'] = self.deletion_protection_config.to_map()

        if self.ipv_6address_type is not None:
            result['Ipv6AddressType'] = self.ipv_6address_type

        if self.load_balancer_billing_config is not None:
            result['LoadBalancerBillingConfig'] = self.load_balancer_billing_config.to_map()

        if self.load_balancer_bussiness_status is not None:
            result['LoadBalancerBussinessStatus'] = self.load_balancer_bussiness_status

        if self.load_balancer_edition is not None:
            result['LoadBalancerEdition'] = self.load_balancer_edition

        if self.load_balancer_id is not None:
            result['LoadBalancerId'] = self.load_balancer_id

        if self.load_balancer_name is not None:
            result['LoadBalancerName'] = self.load_balancer_name

        result['LoadBalancerOperationLocks'] = []
        if self.load_balancer_operation_locks is not None:
            for k1 in self.load_balancer_operation_locks:
                result['LoadBalancerOperationLocks'].append(k1.to_map() if k1 else None)

        if self.load_balancer_status is not None:
            result['LoadBalancerStatus'] = self.load_balancer_status

        if self.modification_protection_config is not None:
            result['ModificationProtectionConfig'] = self.modification_protection_config.to_map()

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.security_group_ids is not None:
            result['SecurityGroupIds'] = self.security_group_ids

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        result['ZoneMappings'] = []
        if self.zone_mappings is not None:
            for k1 in self.zone_mappings:
                result['ZoneMappings'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessLogConfig') is not None:
            temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersAccessLogConfig()
            self.access_log_config = temp_model.from_map(m.get('AccessLogConfig'))

        if m.get('AddressAllocatedMode') is not None:
            self.address_allocated_mode = m.get('AddressAllocatedMode')

        if m.get('AddressIpVersion') is not None:
            self.address_ip_version = m.get('AddressIpVersion')

        if m.get('AddressType') is not None:
            self.address_type = m.get('AddressType')

        if m.get('BandwidthPackageId') is not None:
            self.bandwidth_package_id = m.get('BandwidthPackageId')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DNSName') is not None:
            self.dnsname = m.get('DNSName')

        if m.get('DeletionProtectionConfig') is not None:
            temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersDeletionProtectionConfig()
            self.deletion_protection_config = temp_model.from_map(m.get('DeletionProtectionConfig'))

        if m.get('Ipv6AddressType') is not None:
            self.ipv_6address_type = m.get('Ipv6AddressType')

        if m.get('LoadBalancerBillingConfig') is not None:
            temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersLoadBalancerBillingConfig()
            self.load_balancer_billing_config = temp_model.from_map(m.get('LoadBalancerBillingConfig'))

        if m.get('LoadBalancerBussinessStatus') is not None:
            self.load_balancer_bussiness_status = m.get('LoadBalancerBussinessStatus')

        if m.get('LoadBalancerEdition') is not None:
            self.load_balancer_edition = m.get('LoadBalancerEdition')

        if m.get('LoadBalancerId') is not None:
            self.load_balancer_id = m.get('LoadBalancerId')

        if m.get('LoadBalancerName') is not None:
            self.load_balancer_name = m.get('LoadBalancerName')

        self.load_balancer_operation_locks = []
        if m.get('LoadBalancerOperationLocks') is not None:
            for k1 in m.get('LoadBalancerOperationLocks'):
                temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersLoadBalancerOperationLocks()
                self.load_balancer_operation_locks.append(temp_model.from_map(k1))

        if m.get('LoadBalancerStatus') is not None:
            self.load_balancer_status = m.get('LoadBalancerStatus')

        if m.get('ModificationProtectionConfig') is not None:
            temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersModificationProtectionConfig()
            self.modification_protection_config = temp_model.from_map(m.get('ModificationProtectionConfig'))

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SecurityGroupIds') is not None:
            self.security_group_ids = m.get('SecurityGroupIds')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        self.zone_mappings = []
        if m.get('ZoneMappings') is not None:
            for k1 in m.get('ZoneMappings'):
                temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersZoneMappings()
                self.zone_mappings.append(temp_model.from_map(k1))

        return self

class ListLoadBalancersResponseBodyLoadBalancersZoneMappings(DaraModel):
    def __init__(
        self,
        load_balancer_addresses: List[main_models.ListLoadBalancersResponseBodyLoadBalancersZoneMappingsLoadBalancerAddresses] = None,
        status: str = None,
        v_switch_id: str = None,
        zone_id: str = None,
    ):
        # The instance addresses.
        self.load_balancer_addresses = load_balancer_addresses
        # The status of the zone.
        self.status = status
        # The ID of the vSwitch in the zone. Each zone supports only one vSwitch and one subnet.
        self.v_switch_id = v_switch_id
        # The zone ID of the Application Load Balancer instance.
        self.zone_id = zone_id

    def validate(self):
        if self.load_balancer_addresses:
            for v1 in self.load_balancer_addresses:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['LoadBalancerAddresses'] = []
        if self.load_balancer_addresses is not None:
            for k1 in self.load_balancer_addresses:
                result['LoadBalancerAddresses'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.load_balancer_addresses = []
        if m.get('LoadBalancerAddresses') is not None:
            for k1 in m.get('LoadBalancerAddresses'):
                temp_model = main_models.ListLoadBalancersResponseBodyLoadBalancersZoneMappingsLoadBalancerAddresses()
                self.load_balancer_addresses.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class ListLoadBalancersResponseBodyLoadBalancersZoneMappingsLoadBalancerAddresses(DaraModel):
    def __init__(
        self,
        address: str = None,
        allocation_id: str = None,
        eip_type: str = None,
        intranet_address: str = None,
        intranet_address_hc_status: str = None,
        ipv_6address: str = None,
        ipv_6address_hc_status: str = None,
    ):
        # The IPv4 address.
        self.address = address
        # The allocation ID of the elastic IP address (EIP).
        self.allocation_id = allocation_id
        # The type of the EIP.
        self.eip_type = eip_type
        # The IPv4 private network address.
        self.intranet_address = intranet_address
        # The health check status of the private network IPv4 address for the Application Load Balancer instance.
        self.intranet_address_hc_status = intranet_address_hc_status
        # The IPv6 address.
        self.ipv_6address = ipv_6address
        # The health check status of the IPv6 address for the Application Load Balancer instance.
        self.ipv_6address_hc_status = ipv_6address_hc_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.allocation_id is not None:
            result['AllocationId'] = self.allocation_id

        if self.eip_type is not None:
            result['EipType'] = self.eip_type

        if self.intranet_address is not None:
            result['IntranetAddress'] = self.intranet_address

        if self.intranet_address_hc_status is not None:
            result['IntranetAddressHcStatus'] = self.intranet_address_hc_status

        if self.ipv_6address is not None:
            result['Ipv6Address'] = self.ipv_6address

        if self.ipv_6address_hc_status is not None:
            result['Ipv6AddressHcStatus'] = self.ipv_6address_hc_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('AllocationId') is not None:
            self.allocation_id = m.get('AllocationId')

        if m.get('EipType') is not None:
            self.eip_type = m.get('EipType')

        if m.get('IntranetAddress') is not None:
            self.intranet_address = m.get('IntranetAddress')

        if m.get('IntranetAddressHcStatus') is not None:
            self.intranet_address_hc_status = m.get('IntranetAddressHcStatus')

        if m.get('Ipv6Address') is not None:
            self.ipv_6address = m.get('Ipv6Address')

        if m.get('Ipv6AddressHcStatus') is not None:
            self.ipv_6address_hc_status = m.get('Ipv6AddressHcStatus')

        return self

class ListLoadBalancersResponseBodyLoadBalancersTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the instance.
        self.key = key
        # The tag value of the instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class ListLoadBalancersResponseBodyLoadBalancersModificationProtectionConfig(DaraModel):
    def __init__(
        self,
        reason: str = None,
        status: str = None,
    ):
        # The reason for enabling modification protection.
        # 
        # The value must be 2 to 128 characters in length and can contain letters, digits, periods (.), underscores (_), and hyphens (-). It must start with a letter.
        # 
        # This parameter is returned only when **Status** is set to **ConsoleProtection**.
        self.reason = reason
        # The modification protection status of the Application Load Balancing instance. Valid values:
        # 
        # - **NonProtection**: Modification protection is disabled. If **Reason** is configured, **Reason** is forcibly cleared.
        # 
        # - **ConsoleProtection**: Console modification protection is enabled. If **Reason** is configured, **Reason** takes effect.
        # 
        # > When this parameter is set to **ConsoleProtection**, modification protection is enabled. Users cannot modify the instance configuration in the load balancing console, but can invoke API operations to modify the instance configuration.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.reason is not None:
            result['Reason'] = self.reason

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class ListLoadBalancersResponseBodyLoadBalancersLoadBalancerOperationLocks(DaraModel):
    def __init__(
        self,
        lock_reason: str = None,
        lock_type: str = None,
    ):
        # The reason for the lock. This parameter is valid only when **LoadBalancerBussinessStatus** is set to **Abnormal**.
        self.lock_reason = lock_reason
        # The type of the lock. Valid values:
        # 
        # - **SecurityLocked**: Security lock.
        # 
        # - **RelatedResourceLocked**: Associated resource lock.
        # 
        # - **FinancialLocked**: Financial lock.
        # 
        # - **ResidualLocked**: Residual lock.
        self.lock_type = lock_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lock_reason is not None:
            result['LockReason'] = self.lock_reason

        if self.lock_type is not None:
            result['LockType'] = self.lock_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LockReason') is not None:
            self.lock_reason = m.get('LockReason')

        if m.get('LockType') is not None:
            self.lock_type = m.get('LockType')

        return self

class ListLoadBalancersResponseBodyLoadBalancersLoadBalancerBillingConfig(DaraModel):
    def __init__(
        self,
        pay_type: str = None,
    ):
        # The billing method. Valid values:
        # 
        # - **PostPay**: pay-as-you-go billing method.
        self.pay_type = pay_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        return self

class ListLoadBalancersResponseBodyLoadBalancersDeletionProtectionConfig(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        enabled_time: str = None,
    ):
        # The deletion protection status. Valid values:
        # 
        # - **true**: Enabled.
        # 
        # - **false**: Disabled.
        self.enabled = enabled
        # The time when deletion protection was enabled. The time is displayed in UTC and follows the ISO 8601 standard in the YYYY-MM-DDTHH:mm:ssZ format.
        self.enabled_time = enabled_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.enabled_time is not None:
            result['EnabledTime'] = self.enabled_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('EnabledTime') is not None:
            self.enabled_time = m.get('EnabledTime')

        return self

class ListLoadBalancersResponseBodyLoadBalancersAccessLogConfig(DaraModel):
    def __init__(
        self,
        log_project: str = None,
        log_store: str = None,
    ):
        # The log project.
        self.log_project = log_project
        # The log store.
        self.log_store = log_store

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.log_project is not None:
            result['LogProject'] = self.log_project

        if self.log_store is not None:
            result['LogStore'] = self.log_store

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LogProject') is not None:
            self.log_project = m.get('LogProject')

        if m.get('LogStore') is not None:
            self.log_store = m.get('LogStore')

        return self

