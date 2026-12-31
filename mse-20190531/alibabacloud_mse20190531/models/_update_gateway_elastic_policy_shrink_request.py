# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateGatewayElasticPolicyShrinkRequest(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        elastic: bool = None,
        elastic_type: str = None,
        enable_scale_time_policy_list_shrink: str = None,
        gateway_unique_id: str = None,
        load_warning_threshold: bool = None,
        max_replica: int = None,
        time_policy_list_shrink: str = None,
    ):
        # The language of the response. A value of zh indicates Chinese, and a value of en indicates English. Default value: zh.
        self.accept_language = accept_language
        # Specifies whether to enable auto scaling. This parameter is required. A value of true indicates that auto scaling is enabled or the policy is updated. A value of false indicates shutdown. After auto scaling is disabled, no automatic release is performed on existing elastic nodes, and they continue to incur charges.
        self.elastic = elastic
        # The scaling method. This parameter is required when auto scaling is enabled. CronHPA indicates time-based scaling, and AutoHPA indicates load-based scaling.
        self.elastic_type = elastic_type
        # The time periods during which automatic scale-in is allowed daily. This parameter is required when you use AutoHPA. You can configure 1 to 3 non-overlapping time periods, which cannot cover the entire day. Automatic scale-out is still allowed outside these time periods.
        self.enable_scale_time_policy_list_shrink = enable_scale_time_policy_list_shrink
        # The unique ID of the target gateway. This parameter is required. You can view the ID in the cloud-native gateway list in the MSE console.
        self.gateway_unique_id = gateway_unique_id
        # Specifies the load watermark for scaling when you use AutoHPA. A value of true indicates that the warning watermark is used. A value of false indicates that the safe watermark is used.
        self.load_warning_threshold = load_warning_threshold
        # The maximum total number of nodes for the gateway when scaling based on load watermarks, including fixed nodes. This parameter is required when you use AutoHPA. The value must be greater than the number of fixed nodes. The default upper limit is twice the number of fixed nodes.
        self.max_replica = max_replica
        # The scheduled scaling policy executed daily based on UTC+8. This parameter is required when you use CronHPA. You can configure Settings for 1 to 3 time periods. Each period must be at least 2 hours long and can span across days. Time periods cannot overlap, and the start and end times cannot be duplicated. Commit the complete list of time periods when you update the policy.
        self.time_policy_list_shrink = time_policy_list_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accept_language is not None:
            result['AcceptLanguage'] = self.accept_language

        if self.elastic is not None:
            result['Elastic'] = self.elastic

        if self.elastic_type is not None:
            result['ElasticType'] = self.elastic_type

        if self.enable_scale_time_policy_list_shrink is not None:
            result['EnableScaleTimePolicyList'] = self.enable_scale_time_policy_list_shrink

        if self.gateway_unique_id is not None:
            result['GatewayUniqueId'] = self.gateway_unique_id

        if self.load_warning_threshold is not None:
            result['LoadWarningThreshold'] = self.load_warning_threshold

        if self.max_replica is not None:
            result['MaxReplica'] = self.max_replica

        if self.time_policy_list_shrink is not None:
            result['TimePolicyList'] = self.time_policy_list_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        if m.get('Elastic') is not None:
            self.elastic = m.get('Elastic')

        if m.get('ElasticType') is not None:
            self.elastic_type = m.get('ElasticType')

        if m.get('EnableScaleTimePolicyList') is not None:
            self.enable_scale_time_policy_list_shrink = m.get('EnableScaleTimePolicyList')

        if m.get('GatewayUniqueId') is not None:
            self.gateway_unique_id = m.get('GatewayUniqueId')

        if m.get('LoadWarningThreshold') is not None:
            self.load_warning_threshold = m.get('LoadWarningThreshold')

        if m.get('MaxReplica') is not None:
            self.max_replica = m.get('MaxReplica')

        if m.get('TimePolicyList') is not None:
            self.time_policy_list_shrink = m.get('TimePolicyList')

        return self

