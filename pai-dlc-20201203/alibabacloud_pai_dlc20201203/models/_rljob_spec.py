# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RLJobSpec(DaraModel):
    def __init__(
        self,
        image: str = None,
        pod_count: int = None,
        quota_id: str = None,
        resource_config: main_models.ResourceConfig = None,
        type: str = None,
    ):
        # The image used by the resource pool. Accepts a tag or a SHA-256 digest. If no recipe is specified and the required resource pool is provided, the image can be omitted and the default image configured by the platform for the resource pool is used. If there is no unique default image, it must be explicitly specified.
        self.image = image
        # The number of worker nodes for the resource entry. Default value: 1. The value must be a positive integer. Auxiliary nodes managed by the platform are not included.
        self.pod_count = pod_count
        # The resource pool quota ID. If omitted, the job-level ResourceId is used. Different resource pools can specify different quotas. When multiple quotas are used, each pool must explicitly specify a quota, and the quota of the train pool is the primary quota for the job. Each quota must be authorized in the job workspace and belong to the same VPC.
        self.quota_id = quota_id
        # The resource specifications for each pod. All values are strings. CPU and Memory must be positive values. If GPU is omitted, it indicates a CPU resource pool. If provided, it must be a positive integer. GPUType can be omitted and can be determined from the parsed job or quota information. If the quota has multiple GPU types and the target type is not yet determined, it must be explicitly specified. SharedMemory is optional. The final resource combination must also meet the topology constraints of the selected framework, entry point, and TrainerMode.
        # 
        # This parameter is required.
        self.resource_config = resource_config
        # The resource role. This parameter is required. Use the lowercase train or rollout. The value must be unique within JobSpecs. The rollout/train in the documentation indicates a choice between the two and is not a literal value that can be directly submitted.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.resource_config:
            self.resource_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image is not None:
            result['Image'] = self.image

        if self.pod_count is not None:
            result['PodCount'] = self.pod_count

        if self.quota_id is not None:
            result['QuotaId'] = self.quota_id

        if self.resource_config is not None:
            result['ResourceConfig'] = self.resource_config.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('PodCount') is not None:
            self.pod_count = m.get('PodCount')

        if m.get('QuotaId') is not None:
            self.quota_id = m.get('QuotaId')

        if m.get('ResourceConfig') is not None:
            temp_model = main_models.ResourceConfig()
            self.resource_config = temp_model.from_map(m.get('ResourceConfig'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

