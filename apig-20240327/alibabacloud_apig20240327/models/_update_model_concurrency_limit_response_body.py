# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class UpdateModelConcurrencyLimitResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateModelConcurrencyLimitResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The result code of the request. The value is Ok if the request is successful.
        self.code = code
        # The saved limits, version, and rule IDs of the current model.
        self.data = data
        # The cause of the error. This parameter can be omitted if the request is successful.
        self.message = message
        # The unique identifier of the request, which can be used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.UpdateModelConcurrencyLimitResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class UpdateModelConcurrencyLimitResponseBodyData(DaraModel):
    def __init__(
        self,
        applied_revision: int = None,
        consumer_group_rule_ids: Dict[str, str] = None,
        consumer_groups: List[main_models.UpdateModelConcurrencyLimitResponseBodyDataConsumerGroups] = None,
        consumer_rule_ids: Dict[str, str] = None,
        consumers: List[main_models.UpdateModelConcurrencyLimitResponseBodyDataConsumers] = None,
        gateway_id: str = None,
        global_concurrency: int = None,
        global_rule_id: str = None,
        model_id: str = None,
        revision: int = None,
    ):
        # The configuration version that was most recently delivered to the control plane successfully.
        self.applied_revision = applied_revision
        # The mapping from consumer group IDs to model throttling rule IDs.
        self.consumer_group_rule_ids = consumer_group_rule_ids
        # The list of per-member limits for consumer groups. Members of the same group are counted independently.
        self.consumer_groups = consumer_groups
        # The mapping from consumer IDs to model throttling rule IDs.
        self.consumer_rule_ids = consumer_rule_ids
        # The list of configured consumer limits for the model.
        self.consumers = consumers
        # The instance ID of the dedicated AI gateway.
        self.gateway_id = gateway_id
        # The maximum number of concurrent requests shared by all consumers for the model within the instance.
        self.global_concurrency = global_concurrency
        # The rule ID of the global limit for the model, which can be matched with the rule hits in the gateway throttling logs. This parameter is returned only when the global limit is configured.
        self.global_rule_id = global_rule_id
        # The actual model card ID, which starts with mc- or msc-, or the logical model ID, which starts with vm-.
        self.model_id = model_id
        # The saved version shared by the model TPM, RPM, and concurrency configurations. Pass this value as expectedRevision for subsequent modifications.
        self.revision = revision

    def validate(self):
        if self.consumer_groups:
            for v1 in self.consumer_groups:
                 if v1:
                    v1.validate()
        if self.consumers:
            for v1 in self.consumers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.applied_revision is not None:
            result['appliedRevision'] = self.applied_revision

        if self.consumer_group_rule_ids is not None:
            result['consumerGroupRuleIds'] = self.consumer_group_rule_ids

        result['consumerGroups'] = []
        if self.consumer_groups is not None:
            for k1 in self.consumer_groups:
                result['consumerGroups'].append(k1.to_map() if k1 else None)

        if self.consumer_rule_ids is not None:
            result['consumerRuleIds'] = self.consumer_rule_ids

        result['consumers'] = []
        if self.consumers is not None:
            for k1 in self.consumers:
                result['consumers'].append(k1.to_map() if k1 else None)

        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.global_concurrency is not None:
            result['globalConcurrency'] = self.global_concurrency

        if self.global_rule_id is not None:
            result['globalRuleId'] = self.global_rule_id

        if self.model_id is not None:
            result['modelId'] = self.model_id

        if self.revision is not None:
            result['revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appliedRevision') is not None:
            self.applied_revision = m.get('appliedRevision')

        if m.get('consumerGroupRuleIds') is not None:
            self.consumer_group_rule_ids = m.get('consumerGroupRuleIds')

        self.consumer_groups = []
        if m.get('consumerGroups') is not None:
            for k1 in m.get('consumerGroups'):
                temp_model = main_models.UpdateModelConcurrencyLimitResponseBodyDataConsumerGroups()
                self.consumer_groups.append(temp_model.from_map(k1))

        if m.get('consumerRuleIds') is not None:
            self.consumer_rule_ids = m.get('consumerRuleIds')

        self.consumers = []
        if m.get('consumers') is not None:
            for k1 in m.get('consumers'):
                temp_model = main_models.UpdateModelConcurrencyLimitResponseBodyDataConsumers()
                self.consumers.append(temp_model.from_map(k1))

        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('globalConcurrency') is not None:
            self.global_concurrency = m.get('globalConcurrency')

        if m.get('globalRuleId') is not None:
            self.global_rule_id = m.get('globalRuleId')

        if m.get('modelId') is not None:
            self.model_id = m.get('modelId')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        return self

class UpdateModelConcurrencyLimitResponseBodyDataConsumers(DaraModel):
    def __init__(
        self,
        concurrency: int = None,
        consumer_id: str = None,
    ):
        # The maximum number of concurrent requests for the consumer using the model.
        # 
        # This parameter is required.
        self.concurrency = concurrency
        # The consumer ID.
        # 
        # This parameter is required.
        self.consumer_id = consumer_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.concurrency is not None:
            result['concurrency'] = self.concurrency

        if self.consumer_id is not None:
            result['consumerId'] = self.consumer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('concurrency') is not None:
            self.concurrency = m.get('concurrency')

        if m.get('consumerId') is not None:
            self.consumer_id = m.get('consumerId')

        return self

class UpdateModelConcurrencyLimitResponseBodyDataConsumerGroups(DaraModel):
    def __init__(
        self,
        concurrency: int = None,
        consumer_group_id: str = None,
    ):
        # The maximum number of concurrent requests for each member of the group using the model. This parameter is required when submitting rules for the group.
        self.concurrency = concurrency
        # The consumer group ID. This parameter is required when submitting rules for the group.
        self.consumer_group_id = consumer_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.concurrency is not None:
            result['concurrency'] = self.concurrency

        if self.consumer_group_id is not None:
            result['consumerGroupId'] = self.consumer_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('concurrency') is not None:
            self.concurrency = m.get('concurrency')

        if m.get('consumerGroupId') is not None:
            self.consumer_group_id = m.get('consumerGroupId')

        return self

