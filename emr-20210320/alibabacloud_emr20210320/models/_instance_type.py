# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class InstanceType(DaraModel):
    def __init__(
        self,
        cpu_architecture: str = None,
        cpu_core: int = None,
        instance_category: str = None,
        instance_type: str = None,
        instance_type_family: str = None,
        local_storage_amount: int = None,
        local_storage_capacity: int = None,
        modify_type: str = None,
        optimized: bool = None,
    ):
        # The CPU architecture. Valid values:
        # 
        # - X86: x86 architecture.
        # - ARM: ARM architecture.
        self.cpu_architecture = cpu_architecture
        # The number of vCPU cores.
        self.cpu_core = cpu_core
        # The instance type category. Valid values:
        # - General-purpose: General-purpose.
        # - Compute-optimized: Compute-optimized.
        # - Memory-optimized: Memory-optimized.
        # - Big data: Big data.
        # - Local SSDs: Local SSD.
        # - High Clock Speed: High frequency.
        # - Enhanced: Enhanced.
        # - Shared: Shared.
        # - Compute-optimized with GPU: GPU computing.
        # - Visual Compute-optimized: Visual compute-optimized.
        # - Heterogeneous Service: Heterogeneous service.
        # - Compute-optimized with FPGA: FPGA-accelerated compute-optimized.
        # - Compute-optimized with NPU: NPU-accelerated compute-optimized.
        # - ECS Bare Metal: Elastic Compute Service Bare Metal Server.
        # - Super Computing Cluster: Super Computing Cluster.
        self.instance_category = instance_category
        # The ECS instance type. For more information, see ECS [instance families](https://help.aliyun.com/document_detail/25378.html).
        self.instance_type = instance_type
        # The instance type family to which the instance type belongs. For valid values, see the ECS documentation [DescribeInstanceTypeFamilies](https://help.aliyun.com/document_detail/25621.html).
        self.instance_type_family = instance_type_family
        # The number of local disks attached to the instance.
        self.local_storage_amount = local_storage_amount
        # The capacity of a single local disk attached to the instance. Unit: GiB.
        self.local_storage_capacity = local_storage_capacity
        # The modification type of the instance type compared to the original instance type. A value of UPGRADE indicates an upgrade, and a value of DOWNGRADE indicates a downgrade.
        self.modify_type = modify_type
        # Specifies whether the instance type is I/O optimized. Valid values:
        # 
        # - true: I/O optimized.
        # - false: Not I/O optimized.
        self.optimized = optimized

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu_architecture is not None:
            result['CpuArchitecture'] = self.cpu_architecture

        if self.cpu_core is not None:
            result['CpuCore'] = self.cpu_core

        if self.instance_category is not None:
            result['InstanceCategory'] = self.instance_category

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.instance_type_family is not None:
            result['InstanceTypeFamily'] = self.instance_type_family

        if self.local_storage_amount is not None:
            result['LocalStorageAmount'] = self.local_storage_amount

        if self.local_storage_capacity is not None:
            result['LocalStorageCapacity'] = self.local_storage_capacity

        if self.modify_type is not None:
            result['ModifyType'] = self.modify_type

        if self.optimized is not None:
            result['Optimized'] = self.optimized

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CpuArchitecture') is not None:
            self.cpu_architecture = m.get('CpuArchitecture')

        if m.get('CpuCore') is not None:
            self.cpu_core = m.get('CpuCore')

        if m.get('InstanceCategory') is not None:
            self.instance_category = m.get('InstanceCategory')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('InstanceTypeFamily') is not None:
            self.instance_type_family = m.get('InstanceTypeFamily')

        if m.get('LocalStorageAmount') is not None:
            self.local_storage_amount = m.get('LocalStorageAmount')

        if m.get('LocalStorageCapacity') is not None:
            self.local_storage_capacity = m.get('LocalStorageCapacity')

        if m.get('ModifyType') is not None:
            self.modify_type = m.get('ModifyType')

        if m.get('Optimized') is not None:
            self.optimized = m.get('Optimized')

        return self

