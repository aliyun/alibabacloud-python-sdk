# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class DescribeRCInstanceTypesResponseBody(DaraModel):
    def __init__(
        self,
        instance_types: main_models.DescribeRCInstanceTypesResponseBodyInstanceTypes = None,
        request_id: str = None,
    ):
        self.instance_types = instance_types
        self.request_id = request_id

    def validate(self):
        if self.instance_types:
            self.instance_types.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_types is not None:
            result['InstanceTypes'] = self.instance_types.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceTypes') is not None:
            temp_model = main_models.DescribeRCInstanceTypesResponseBodyInstanceTypes()
            self.instance_types = temp_model.from_map(m.get('InstanceTypes'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeRCInstanceTypesResponseBodyInstanceTypes(DaraModel):
    def __init__(
        self,
        instance_type: List[main_models.DescribeRCInstanceTypesResponseBodyInstanceTypesInstanceType] = None,
    ):
        self.instance_type = instance_type

    def validate(self):
        if self.instance_type:
            for v1 in self.instance_type:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['InstanceType'] = []
        if self.instance_type is not None:
            for k1 in self.instance_type:
                result['InstanceType'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.instance_type = []
        if m.get('InstanceType') is not None:
            for k1 in m.get('InstanceType'):
                temp_model = main_models.DescribeRCInstanceTypesResponseBodyInstanceTypesInstanceType()
                self.instance_type.append(temp_model.from_map(k1))

        return self

class DescribeRCInstanceTypesResponseBodyInstanceTypesInstanceType(DaraModel):
    def __init__(
        self,
        baseline_credit: int = None,
        cpu_core_count: int = None,
        disk_quantity: int = None,
        eni_ipv_6address_quantity: int = None,
        eni_private_ip_address_quantity: int = None,
        eni_quantity: int = None,
        eni_total_quantity: int = None,
        eni_trunk_supported: bool = None,
        eri_quantity: int = None,
        initial_credit: int = None,
        instance_bandwidth_rx: int = None,
        instance_bandwidth_tx: int = None,
        instance_category: str = None,
        instance_family_level: str = None,
        instance_pps_rx: int = None,
        instance_pps_tx: int = None,
        instance_type_family: str = None,
        instance_type_id: str = None,
        jumbo_frame_support: bool = None,
        local_storage_amount: int = None,
        local_storage_capacity: int = None,
        local_storage_category: str = None,
        maximum_queue_number_per_eni: int = None,
        memory_size: int = None,
        network_card_quantity: int = None,
        network_encryption_support: bool = None,
        nvme_support: str = None,
        primary_eni_queue_number: int = None,
        queue_pair_number: int = None,
        secondary_eni_queue_number: int = None,
        supported_boot_modes: main_models.DescribeRCInstanceTypesResponseBodyInstanceTypesInstanceTypeSupportedBootModes = None,
        total_eni_queue_quantity: int = None,
    ):
        self.baseline_credit = baseline_credit
        self.cpu_core_count = cpu_core_count
        self.disk_quantity = disk_quantity
        self.eni_ipv_6address_quantity = eni_ipv_6address_quantity
        self.eni_private_ip_address_quantity = eni_private_ip_address_quantity
        self.eni_quantity = eni_quantity
        self.eni_total_quantity = eni_total_quantity
        self.eni_trunk_supported = eni_trunk_supported
        self.eri_quantity = eri_quantity
        self.initial_credit = initial_credit
        self.instance_bandwidth_rx = instance_bandwidth_rx
        self.instance_bandwidth_tx = instance_bandwidth_tx
        self.instance_category = instance_category
        self.instance_family_level = instance_family_level
        self.instance_pps_rx = instance_pps_rx
        self.instance_pps_tx = instance_pps_tx
        self.instance_type_family = instance_type_family
        self.instance_type_id = instance_type_id
        self.jumbo_frame_support = jumbo_frame_support
        self.local_storage_amount = local_storage_amount
        self.local_storage_capacity = local_storage_capacity
        self.local_storage_category = local_storage_category
        self.maximum_queue_number_per_eni = maximum_queue_number_per_eni
        self.memory_size = memory_size
        self.network_card_quantity = network_card_quantity
        self.network_encryption_support = network_encryption_support
        self.nvme_support = nvme_support
        self.primary_eni_queue_number = primary_eni_queue_number
        self.queue_pair_number = queue_pair_number
        self.secondary_eni_queue_number = secondary_eni_queue_number
        self.supported_boot_modes = supported_boot_modes
        self.total_eni_queue_quantity = total_eni_queue_quantity

    def validate(self):
        if self.supported_boot_modes:
            self.supported_boot_modes.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.baseline_credit is not None:
            result['BaselineCredit'] = self.baseline_credit

        if self.cpu_core_count is not None:
            result['CpuCoreCount'] = self.cpu_core_count

        if self.disk_quantity is not None:
            result['DiskQuantity'] = self.disk_quantity

        if self.eni_ipv_6address_quantity is not None:
            result['EniIpv6AddressQuantity'] = self.eni_ipv_6address_quantity

        if self.eni_private_ip_address_quantity is not None:
            result['EniPrivateIpAddressQuantity'] = self.eni_private_ip_address_quantity

        if self.eni_quantity is not None:
            result['EniQuantity'] = self.eni_quantity

        if self.eni_total_quantity is not None:
            result['EniTotalQuantity'] = self.eni_total_quantity

        if self.eni_trunk_supported is not None:
            result['EniTrunkSupported'] = self.eni_trunk_supported

        if self.eri_quantity is not None:
            result['EriQuantity'] = self.eri_quantity

        if self.initial_credit is not None:
            result['InitialCredit'] = self.initial_credit

        if self.instance_bandwidth_rx is not None:
            result['InstanceBandwidthRx'] = self.instance_bandwidth_rx

        if self.instance_bandwidth_tx is not None:
            result['InstanceBandwidthTx'] = self.instance_bandwidth_tx

        if self.instance_category is not None:
            result['InstanceCategory'] = self.instance_category

        if self.instance_family_level is not None:
            result['InstanceFamilyLevel'] = self.instance_family_level

        if self.instance_pps_rx is not None:
            result['InstancePpsRx'] = self.instance_pps_rx

        if self.instance_pps_tx is not None:
            result['InstancePpsTx'] = self.instance_pps_tx

        if self.instance_type_family is not None:
            result['InstanceTypeFamily'] = self.instance_type_family

        if self.instance_type_id is not None:
            result['InstanceTypeId'] = self.instance_type_id

        if self.jumbo_frame_support is not None:
            result['JumboFrameSupport'] = self.jumbo_frame_support

        if self.local_storage_amount is not None:
            result['LocalStorageAmount'] = self.local_storage_amount

        if self.local_storage_capacity is not None:
            result['LocalStorageCapacity'] = self.local_storage_capacity

        if self.local_storage_category is not None:
            result['LocalStorageCategory'] = self.local_storage_category

        if self.maximum_queue_number_per_eni is not None:
            result['MaximumQueueNumberPerEni'] = self.maximum_queue_number_per_eni

        if self.memory_size is not None:
            result['MemorySize'] = self.memory_size

        if self.network_card_quantity is not None:
            result['NetworkCardQuantity'] = self.network_card_quantity

        if self.network_encryption_support is not None:
            result['NetworkEncryptionSupport'] = self.network_encryption_support

        if self.nvme_support is not None:
            result['NvmeSupport'] = self.nvme_support

        if self.primary_eni_queue_number is not None:
            result['PrimaryEniQueueNumber'] = self.primary_eni_queue_number

        if self.queue_pair_number is not None:
            result['QueuePairNumber'] = self.queue_pair_number

        if self.secondary_eni_queue_number is not None:
            result['SecondaryEniQueueNumber'] = self.secondary_eni_queue_number

        if self.supported_boot_modes is not None:
            result['SupportedBootModes'] = self.supported_boot_modes.to_map()

        if self.total_eni_queue_quantity is not None:
            result['TotalEniQueueQuantity'] = self.total_eni_queue_quantity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BaselineCredit') is not None:
            self.baseline_credit = m.get('BaselineCredit')

        if m.get('CpuCoreCount') is not None:
            self.cpu_core_count = m.get('CpuCoreCount')

        if m.get('DiskQuantity') is not None:
            self.disk_quantity = m.get('DiskQuantity')

        if m.get('EniIpv6AddressQuantity') is not None:
            self.eni_ipv_6address_quantity = m.get('EniIpv6AddressQuantity')

        if m.get('EniPrivateIpAddressQuantity') is not None:
            self.eni_private_ip_address_quantity = m.get('EniPrivateIpAddressQuantity')

        if m.get('EniQuantity') is not None:
            self.eni_quantity = m.get('EniQuantity')

        if m.get('EniTotalQuantity') is not None:
            self.eni_total_quantity = m.get('EniTotalQuantity')

        if m.get('EniTrunkSupported') is not None:
            self.eni_trunk_supported = m.get('EniTrunkSupported')

        if m.get('EriQuantity') is not None:
            self.eri_quantity = m.get('EriQuantity')

        if m.get('InitialCredit') is not None:
            self.initial_credit = m.get('InitialCredit')

        if m.get('InstanceBandwidthRx') is not None:
            self.instance_bandwidth_rx = m.get('InstanceBandwidthRx')

        if m.get('InstanceBandwidthTx') is not None:
            self.instance_bandwidth_tx = m.get('InstanceBandwidthTx')

        if m.get('InstanceCategory') is not None:
            self.instance_category = m.get('InstanceCategory')

        if m.get('InstanceFamilyLevel') is not None:
            self.instance_family_level = m.get('InstanceFamilyLevel')

        if m.get('InstancePpsRx') is not None:
            self.instance_pps_rx = m.get('InstancePpsRx')

        if m.get('InstancePpsTx') is not None:
            self.instance_pps_tx = m.get('InstancePpsTx')

        if m.get('InstanceTypeFamily') is not None:
            self.instance_type_family = m.get('InstanceTypeFamily')

        if m.get('InstanceTypeId') is not None:
            self.instance_type_id = m.get('InstanceTypeId')

        if m.get('JumboFrameSupport') is not None:
            self.jumbo_frame_support = m.get('JumboFrameSupport')

        if m.get('LocalStorageAmount') is not None:
            self.local_storage_amount = m.get('LocalStorageAmount')

        if m.get('LocalStorageCapacity') is not None:
            self.local_storage_capacity = m.get('LocalStorageCapacity')

        if m.get('LocalStorageCategory') is not None:
            self.local_storage_category = m.get('LocalStorageCategory')

        if m.get('MaximumQueueNumberPerEni') is not None:
            self.maximum_queue_number_per_eni = m.get('MaximumQueueNumberPerEni')

        if m.get('MemorySize') is not None:
            self.memory_size = m.get('MemorySize')

        if m.get('NetworkCardQuantity') is not None:
            self.network_card_quantity = m.get('NetworkCardQuantity')

        if m.get('NetworkEncryptionSupport') is not None:
            self.network_encryption_support = m.get('NetworkEncryptionSupport')

        if m.get('NvmeSupport') is not None:
            self.nvme_support = m.get('NvmeSupport')

        if m.get('PrimaryEniQueueNumber') is not None:
            self.primary_eni_queue_number = m.get('PrimaryEniQueueNumber')

        if m.get('QueuePairNumber') is not None:
            self.queue_pair_number = m.get('QueuePairNumber')

        if m.get('SecondaryEniQueueNumber') is not None:
            self.secondary_eni_queue_number = m.get('SecondaryEniQueueNumber')

        if m.get('SupportedBootModes') is not None:
            temp_model = main_models.DescribeRCInstanceTypesResponseBodyInstanceTypesInstanceTypeSupportedBootModes()
            self.supported_boot_modes = temp_model.from_map(m.get('SupportedBootModes'))

        if m.get('TotalEniQueueQuantity') is not None:
            self.total_eni_queue_quantity = m.get('TotalEniQueueQuantity')

        return self

class DescribeRCInstanceTypesResponseBodyInstanceTypesInstanceTypeSupportedBootModes(DaraModel):
    def __init__(
        self,
        supported_boot_mode: List[str] = None,
    ):
        self.supported_boot_mode = supported_boot_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.supported_boot_mode is not None:
            result['SupportedBootMode'] = self.supported_boot_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SupportedBootMode') is not None:
            self.supported_boot_mode = m.get('SupportedBootMode')

        return self

