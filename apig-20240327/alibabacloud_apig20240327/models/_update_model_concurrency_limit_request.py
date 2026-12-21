# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class UpdateModelConcurrencyLimitRequest(DaraModel):
    def __init__(
        self,
        consumer_groups: List[main_models.UpdateModelConcurrencyLimitRequestConsumerGroups] = None,
        consumers: List[main_models.UpdateModelConcurrencyLimitRequestConsumers] = None,
        expected_revision: int = None,
        global_concurrency: int = None,
    ):
        # The list of per-member limits for consumer groups. Members of the same group are counted independently. If this parameter is omitted or an empty array is passed, all concurrency rules for the model are cleared.
        self.consumer_groups = consumer_groups
        # The complete list of consumer limits. Pass an empty array to clear the consumer limits for the model.
        # 
        # This parameter is required.
        self.consumers = consumers
        # The revision returned by the last query. Set this parameter to 0 for the first configuration.
        # 
        # This parameter is required.
        self.expected_revision = expected_revision
        # The maximum total number of concurrent requests for the model within the instance. If this parameter is omitted, the global limit is disabled.
        self.global_concurrency = global_concurrency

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
        result['consumerGroups'] = []
        if self.consumer_groups is not None:
            for k1 in self.consumer_groups:
                result['consumerGroups'].append(k1.to_map() if k1 else None)

        result['consumers'] = []
        if self.consumers is not None:
            for k1 in self.consumers:
                result['consumers'].append(k1.to_map() if k1 else None)

        if self.expected_revision is not None:
            result['expectedRevision'] = self.expected_revision

        if self.global_concurrency is not None:
            result['globalConcurrency'] = self.global_concurrency

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.consumer_groups = []
        if m.get('consumerGroups') is not None:
            for k1 in m.get('consumerGroups'):
                temp_model = main_models.UpdateModelConcurrencyLimitRequestConsumerGroups()
                self.consumer_groups.append(temp_model.from_map(k1))

        self.consumers = []
        if m.get('consumers') is not None:
            for k1 in m.get('consumers'):
                temp_model = main_models.UpdateModelConcurrencyLimitRequestConsumers()
                self.consumers.append(temp_model.from_map(k1))

        if m.get('expectedRevision') is not None:
            self.expected_revision = m.get('expectedRevision')

        if m.get('globalConcurrency') is not None:
            self.global_concurrency = m.get('globalConcurrency')

        return self

class UpdateModelConcurrencyLimitRequestConsumers(DaraModel):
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

class UpdateModelConcurrencyLimitRequestConsumerGroups(DaraModel):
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

