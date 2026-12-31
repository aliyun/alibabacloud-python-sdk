# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_mse20190531 import models as main_models
from darabonba.model import DaraModel

class UpdateGatewayElasticPolicyRequest(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        elastic: bool = None,
        elastic_type: str = None,
        enable_scale_time_policy_list: List[main_models.UpdateGatewayElasticPolicyRequestEnableScaleTimePolicyList] = None,
        gateway_unique_id: str = None,
        load_warning_threshold: bool = None,
        max_replica: int = None,
        time_policy_list: List[main_models.UpdateGatewayElasticPolicyRequestTimePolicyList] = None,
    ):
        # The language of the response. A value of zh indicates Chinese, and a value of en indicates English. Default value: zh.
        self.accept_language = accept_language
        # Specifies whether to enable auto scaling. This parameter is required. A value of true indicates that auto scaling is enabled or the policy is updated. A value of false indicates shutdown. After auto scaling is disabled, no automatic release is performed on existing elastic nodes, and they continue to incur charges.
        self.elastic = elastic
        # The scaling method. This parameter is required when auto scaling is enabled. CronHPA indicates time-based scaling, and AutoHPA indicates load-based scaling.
        self.elastic_type = elastic_type
        # The time periods during which automatic scale-in is allowed daily. This parameter is required when you use AutoHPA. You can configure 1 to 3 non-overlapping time periods, which cannot cover the entire day. Automatic scale-out is still allowed outside these time periods.
        self.enable_scale_time_policy_list = enable_scale_time_policy_list
        # The unique ID of the target gateway. This parameter is required. You can view the ID in the cloud-native gateway list in the MSE console.
        self.gateway_unique_id = gateway_unique_id
        # Specifies the load watermark for scaling when you use AutoHPA. A value of true indicates that the warning watermark is used. A value of false indicates that the safe watermark is used.
        self.load_warning_threshold = load_warning_threshold
        # The maximum total number of nodes for the gateway when scaling based on load watermarks, including fixed nodes. This parameter is required when you use AutoHPA. The value must be greater than the number of fixed nodes. The default upper limit is twice the number of fixed nodes.
        self.max_replica = max_replica
        # The scheduled scaling policy executed daily based on UTC+8. This parameter is required when you use CronHPA. You can configure Settings for 1 to 3 time periods. Each period must be at least 2 hours long and can span across days. Time periods cannot overlap, and the start and end times cannot be duplicated. Commit the complete list of time periods when you update the policy.
        self.time_policy_list = time_policy_list

    def validate(self):
        if self.enable_scale_time_policy_list:
            for v1 in self.enable_scale_time_policy_list:
                 if v1:
                    v1.validate()
        if self.time_policy_list:
            for v1 in self.time_policy_list:
                 if v1:
                    v1.validate()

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

        result['EnableScaleTimePolicyList'] = []
        if self.enable_scale_time_policy_list is not None:
            for k1 in self.enable_scale_time_policy_list:
                result['EnableScaleTimePolicyList'].append(k1.to_map() if k1 else None)

        if self.gateway_unique_id is not None:
            result['GatewayUniqueId'] = self.gateway_unique_id

        if self.load_warning_threshold is not None:
            result['LoadWarningThreshold'] = self.load_warning_threshold

        if self.max_replica is not None:
            result['MaxReplica'] = self.max_replica

        result['TimePolicyList'] = []
        if self.time_policy_list is not None:
            for k1 in self.time_policy_list:
                result['TimePolicyList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        if m.get('Elastic') is not None:
            self.elastic = m.get('Elastic')

        if m.get('ElasticType') is not None:
            self.elastic_type = m.get('ElasticType')

        self.enable_scale_time_policy_list = []
        if m.get('EnableScaleTimePolicyList') is not None:
            for k1 in m.get('EnableScaleTimePolicyList'):
                temp_model = main_models.UpdateGatewayElasticPolicyRequestEnableScaleTimePolicyList()
                self.enable_scale_time_policy_list.append(temp_model.from_map(k1))

        if m.get('GatewayUniqueId') is not None:
            self.gateway_unique_id = m.get('GatewayUniqueId')

        if m.get('LoadWarningThreshold') is not None:
            self.load_warning_threshold = m.get('LoadWarningThreshold')

        if m.get('MaxReplica') is not None:
            self.max_replica = m.get('MaxReplica')

        self.time_policy_list = []
        if m.get('TimePolicyList') is not None:
            for k1 in m.get('TimePolicyList'):
                temp_model = main_models.UpdateGatewayElasticPolicyRequestTimePolicyList()
                self.time_policy_list.append(temp_model.from_map(k1))

        return self

class UpdateGatewayElasticPolicyRequestTimePolicyList(DaraModel):
    def __init__(
        self,
        desired_replica: int = None,
        end_time: str = None,
        start_time: str = None,
    ):
        # The target total number of nodes for the gateway during the time period, including fixed nodes. The value must be greater than the number of fixed nodes. The default upper limit is twice the number of fixed nodes. For example, if the gateway has 10 fixed nodes, setting this parameter to 20 indicates that 10 elastic nodes are added.
        self.desired_replica = desired_replica
        # The end time for scheduled scale-out, based on UTC+8. The format is HH:mm in the 24-hour clock system. If the end time is earlier than the start time, it indicates that the period ends on the next day. After the time period ends, the gateway is scaled in to the fixed number of nodes.
        self.end_time = end_time
        # The start time for scheduled scale-out, based on UTC+8. The format is HH:mm in the 24-hour clock system.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.desired_replica is not None:
            result['DesiredReplica'] = self.desired_replica

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DesiredReplica') is not None:
            self.desired_replica = m.get('DesiredReplica')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class UpdateGatewayElasticPolicyRequestEnableScaleTimePolicyList(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        start_time: str = None,
    ):
        # The end time for allowed automatic scale-in, based on UTC+8. The format is HH:mm in the 24-hour clock system. If the end time is earlier than the start time, it indicates that the period ends on the next day.
        self.end_time = end_time
        # The start time for allowed automatic scale-in, based on UTC+8. The format is HH:mm in the 24-hour clock system.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

