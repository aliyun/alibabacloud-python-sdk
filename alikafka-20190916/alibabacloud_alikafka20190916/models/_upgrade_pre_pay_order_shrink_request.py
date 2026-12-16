# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpgradePrePayOrderShrinkRequest(DaraModel):
    def __init__(
        self,
        confluent_config_shrink: str = None,
        disk_size: int = None,
        eip_max: int = None,
        eip_model: bool = None,
        instance_id: str = None,
        io_max: int = None,
        io_max_spec: str = None,
        paid_type: int = None,
        partition_num: int = None,
        region_id: str = None,
        spec_type: str = None,
        topic_quota: int = None,
    ):
        # The configurations of Confluent components.
        self.confluent_config_shrink = confluent_config_shrink
        # The disk capacity.
        # 
        # - The specified disk capacity must be greater than or equal to the current disk capacity of the instance.
        # 
        # - For the valid values, see [Billing](https://help.aliyun.com/document_detail/84737.html).
        # 
        # > If you upgrade a Confluent series instance, you do not need to specify this parameter. You must specify this parameter for subscription instances.
        self.disk_size = disk_size
        # The Internet traffic.
        # 
        # - The specified Internet traffic must be greater than or equal to the current Internet traffic of the instance.
        # 
        # - For the valid values, see [Billing](https://help.aliyun.com/document_detail/84737.html).
        # 
        # > - If **EipModel** is set to **true**, **EipMax** must be greater than 0.
        # > - If **EipModel** is set to **false**, **EipMax** must be set to **0**.
        self.eip_max = eip_max
        # Specifies whether to enable Internet access. Valid values:
        # 
        # - true: Enable Internet access.
        # 
        # - false: Disable Internet access.
        # 
        # > If you upgrade a Confluent series instance, you do not need to specify this parameter. You must specify this parameter for subscription instances.
        self.eip_model = eip_model
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The peak traffic (not recommended).
        # 
        # - The specified peak traffic must be greater than or equal to the current peak traffic of the instance.
        # 
        # - You must specify either the peak traffic or the traffic specification. If you specify both, the traffic specification takes precedence. We recommend that you specify only the traffic specification.
        # 
        # - For the valid values, see [Billing](https://help.aliyun.com/document_detail/84737.html).
        self.io_max = io_max
        # The traffic specification (recommended).
        # 
        # - The specified traffic specification must be greater than or equal to the current traffic specification of the instance.
        # 
        # - You must specify either the peak traffic or the traffic specification. If you specify both, the traffic specification takes precedence. We recommend that you specify only the traffic specification.
        # 
        # - For the valid values, see [Billing](https://help.aliyun.com/document_detail/84737.html).
        # 
        # > If you upgrade a Confluent series instance, you do not need to specify this parameter. You must specify this parameter for subscription instances.
        self.io_max_spec = io_max_spec
        # The billing method. Valid values:
        # 
        # - **0**: Subscription
        # 
        # - **4**: Subscription for Confluent series
        self.paid_type = paid_type
        # The number of partitions (recommended).
        # 
        # * You must specify either the number of partitions or the topic specification. We recommend that you specify only the number of partitions.
        # 
        # * If you specify both the number of partitions and the topic specification, the system verifies whether they are equivalent based on the legacy topic sales model. If they are not equivalent, the request fails. If they are equivalent, the purchase is based on the number of partitions.
        # 
        # * For the valid values, see [Billing](https://help.aliyun.com/document_detail/84737.html).
        # 
        # > If you upgrade a Confluent series instance, you do not need to specify this parameter. You must specify this parameter for subscription instances.
        self.partition_num = partition_num
        # The region ID of the instance.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The edition type.
        # 
        # Valid values for ApsaraMQ for Kafka instances:
        # 
        # - **normal**: Standard Edition (High Write)
        # 
        # - **professional**: Professional Edition (High Write)
        # 
        # - **professionalForHighRead**: Professional Edition (High Read)
        # 
        # Valid values for Confluent instances:
        # 
        # - **professional**: Professional Edition
        # 
        # - **enterprise**: Enterprise Edition
        # 
        # You cannot downgrade an instance from Professional Edition to Standard Edition. For more information about the preceding edition types, see [Billing](https://help.aliyun.com/document_detail/84737.html).
        self.spec_type = spec_type
        # The number of topics (not recommended).
        # 
        # - You must specify either the number of partitions or the topic specification. We recommend that you specify only the number of partitions.
        # 
        # - If you specify both the number of partitions and the topic specification, the system verifies whether they are equivalent based on the legacy topic sales model. If they are not equivalent, the request fails. If they are equivalent, the purchase is based on the number of partitions.
        # 
        # - The default value varies based on the traffic specification. If the number of topics exceeds the default value, you are charged extra fees.
        # 
        # - For the valid values, see [Billing](https://help.aliyun.com/document_detail/84737.html).
        self.topic_quota = topic_quota

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.confluent_config_shrink is not None:
            result['ConfluentConfig'] = self.confluent_config_shrink

        if self.disk_size is not None:
            result['DiskSize'] = self.disk_size

        if self.eip_max is not None:
            result['EipMax'] = self.eip_max

        if self.eip_model is not None:
            result['EipModel'] = self.eip_model

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.io_max is not None:
            result['IoMax'] = self.io_max

        if self.io_max_spec is not None:
            result['IoMaxSpec'] = self.io_max_spec

        if self.paid_type is not None:
            result['PaidType'] = self.paid_type

        if self.partition_num is not None:
            result['PartitionNum'] = self.partition_num

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.spec_type is not None:
            result['SpecType'] = self.spec_type

        if self.topic_quota is not None:
            result['TopicQuota'] = self.topic_quota

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfluentConfig') is not None:
            self.confluent_config_shrink = m.get('ConfluentConfig')

        if m.get('DiskSize') is not None:
            self.disk_size = m.get('DiskSize')

        if m.get('EipMax') is not None:
            self.eip_max = m.get('EipMax')

        if m.get('EipModel') is not None:
            self.eip_model = m.get('EipModel')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('IoMax') is not None:
            self.io_max = m.get('IoMax')

        if m.get('IoMaxSpec') is not None:
            self.io_max_spec = m.get('IoMaxSpec')

        if m.get('PaidType') is not None:
            self.paid_type = m.get('PaidType')

        if m.get('PartitionNum') is not None:
            self.partition_num = m.get('PartitionNum')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SpecType') is not None:
            self.spec_type = m.get('SpecType')

        if m.get('TopicQuota') is not None:
            self.topic_quota = m.get('TopicQuota')

        return self

