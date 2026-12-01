# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EnableSearchServerlessRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        scale_max: str = None,
        scale_min: str = None,
        serverless_rule_cpu_enlarge_threshold: int = None,
        serverless_rule_cpu_shrink_threshold: int = None,
        serverless_rule_mode: str = None,
    ):
        # The ID of the parent PolarDB primary cluster. This ID is used to locate the associated Search cluster and is not the Search cluster ID. This operation only manages Search and does not synchronize with DB Serverless.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The upper limit of additional elastic resources per Search node, in PCUs. This limit does not include the defined specifications. The value must be a non-negative number and a multiple of 0.5, not less than ScaleMin, and not greater than the TraditionalScaleMaxThreshold value returned by DescribeSearchServerlessConf. You must specify this parameter together with ScaleMin. If both are set to 0, the enabling operation is not performed.
        # 
        # This parameter is required.
        self.scale_max = scale_max
        # The lower limit of additional elastic resources per Search node, in PCUs. This limit does not include the defined specifications. The value must be a non-negative number and a multiple of 0.5, and cannot be greater than ScaleMax. You must specify this parameter together with ScaleMax. If both are set to 0, the enabling operation is not performed.
        # 
        # This parameter is required.
        self.scale_min = scale_min
        # The CPU scale-up threshold, in percentage. The value must be an integer from 0 to 100. The value must be at least 30 percentage points higher than the CPU scale-down threshold. If you do not specify this parameter, the default configurations of the Search enabling flow are used, and the default value is 80. The threshold is evaluated based on the elastic rule window and does not indicate that the scale-up is completed immediately after the threshold is reached.
        self.serverless_rule_cpu_enlarge_threshold = serverless_rule_cpu_enlarge_threshold
        # The CPU scale-down threshold, in percentage. The value must be an integer from 0 to 100. The value must be at least 30 percentage points lower than the CPU scale-up threshold. If you do not specify this parameter, the default configurations of the Search enabling flow are used, and the default value is 50. The threshold is evaluated based on the elastic rule window and does not indicate that the scale-down is completed immediately after the threshold is reached.
        self.serverless_rule_cpu_shrink_threshold = serverless_rule_cpu_shrink_threshold
        # The elastic sensitivity of Search. Valid values: normal (standard) and flexible (sensitive). If you do not specify this parameter, the default configurations of the Search enabling flow are used. This value is saved independently of the database and is not subject to automatic synchronization with the database.
        self.serverless_rule_mode = serverless_rule_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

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

        return self

