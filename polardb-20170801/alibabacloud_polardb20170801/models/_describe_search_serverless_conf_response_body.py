# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSearchServerlessConfResponseBody(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        dbsearch_cluster_id: str = None,
        request_id: str = None,
        scale_max: str = None,
        scale_min: str = None,
        serverless_rule_cpu_enlarge_threshold: int = None,
        serverless_rule_cpu_shrink_threshold: int = None,
        serverless_rule_mode: str = None,
        switchs: str = None,
        traditional_scale_max_threshold: str = None,
    ):
        # The ID of the PolarDB primary cluster to which the Search cluster belongs. This corresponds to the DBClusterId parameter in the request.
        self.dbcluster_id = dbcluster_id
        # The ID of the Search cluster queried through the association with the PolarDB primary cluster.
        self.dbsearch_cluster_id = dbsearch_cluster_id
        # The unique identifier of the request, which is used to locate the request. This is not a background task ID.
        self.request_id = request_id
        # The upper limit of additional elastic PCUs per node, in PCUs. This value does not include defined specifications. If the feature is enabled, this value indicates the current saved upper limit of additional elastic PCUs. If the feature is disabled, this value indicates the maximum allowed additional elastic PCUs for the instance, which serves as a reference for enabling the feature. A non-zero value does not indicate that the feature is enabled. Use TraditionalScaleMaxThreshold to validate the upper limit setting during modification.
        self.scale_max = scale_max
        # The lower limit of additional elastic PCUs per node, in PCUs. This value does not include defined specifications. If the feature is enabled, this value indicates the current saved lower limit of additional elastic PCUs. If the feature is disabled, this value is 0. You cannot determine whether the feature is enabled based solely on this value.
        self.scale_min = scale_min
        # The current saved CPU scale-up threshold of Search, in percentage. This field may not be returned if the feature is disabled.
        self.serverless_rule_cpu_enlarge_threshold = serverless_rule_cpu_enlarge_threshold
        # The current saved CPU scale-down threshold of Search, in percentage. This field may not be returned if the feature is disabled.
        self.serverless_rule_cpu_shrink_threshold = serverless_rule_cpu_shrink_threshold
        # The current saved elastic sensitivity of Search. Valid values: normal: Standard. flexible: Sensitive. This field may not be returned if the feature is disabled.
        self.serverless_rule_mode = serverless_rule_mode
        # The enabling status of Search Serverless. A value of 1 indicates that the feature is enabled. A value of 0 indicates that the feature is disabled or not enabled. This field does not indicate the current PCU usage or the execution status of background tasks.
        self.switchs = switchs
        # The maximum allowed additional elastic PCUs for the current instance, in PCUs. This value does not include defined specifications. This value is returned regardless of whether the feature is enabled or disabled. It is used to validate ScaleMax and does not represent the current configuration value or actual usage. The value is dynamically determined based on global configurations, customer UID policies, and instance configurations. Instance configurations have the highest priority.
        self.traditional_scale_max_threshold = traditional_scale_max_threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbsearch_cluster_id is not None:
            result['DBSearchClusterId'] = self.dbsearch_cluster_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scale_max is not None:
            result['ScaleMax'] = self.scale_max

        if self.scale_min is not None:
            result['ScaleMin'] = self.scale_min

        if self.serverless_rule_cpu_enlarge_threshold is not None:
            result['ServerlessRuleCpuEnlargeThreshold'] = self.serverless_rule_cpu_enlarge_threshold

        if self.serverless_rule_cpu_shrink_threshold is not None:
            result['ServerlessRuleCpuShrinkThreshold'] = self.serverless_rule_cpu_shrink_threshold

        if self.serverless_rule_mode is not None:
            result['ServerlessRuleMode'] = self.serverless_rule_mode

        if self.switchs is not None:
            result['Switchs'] = self.switchs

        if self.traditional_scale_max_threshold is not None:
            result['TraditionalScaleMaxThreshold'] = self.traditional_scale_max_threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBSearchClusterId') is not None:
            self.dbsearch_cluster_id = m.get('DBSearchClusterId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ScaleMax') is not None:
            self.scale_max = m.get('ScaleMax')

        if m.get('ScaleMin') is not None:
            self.scale_min = m.get('ScaleMin')

        if m.get('ServerlessRuleCpuEnlargeThreshold') is not None:
            self.serverless_rule_cpu_enlarge_threshold = m.get('ServerlessRuleCpuEnlargeThreshold')

        if m.get('ServerlessRuleCpuShrinkThreshold') is not None:
            self.serverless_rule_cpu_shrink_threshold = m.get('ServerlessRuleCpuShrinkThreshold')

        if m.get('ServerlessRuleMode') is not None:
            self.serverless_rule_mode = m.get('ServerlessRuleMode')

        if m.get('Switchs') is not None:
            self.switchs = m.get('Switchs')

        if m.get('TraditionalScaleMaxThreshold') is not None:
            self.traditional_scale_max_threshold = m.get('TraditionalScaleMaxThreshold')

        return self

