# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class UpdateModelRequestRateLimitRequest(DaraModel):
    def __init__(
        self,
        consumer_groups: List[main_models.UpdateModelRequestRateLimitRequestConsumerGroups] = None,
        consumers: List[main_models.UpdateModelRequestRateLimitRequestConsumers] = None,
        expected_revision: int = None,
        global_rpm: int = None,
    ):
        # The list of per-member quotas for consumer groups. Members in the same group are counted independently. Omitting this parameter or passing an empty array clears all RPM group rules for the model.
        self.consumer_groups = consumer_groups
        # The complete list of consumer quotas. Pass an empty array to clear the consumer quotas for the model.
        # 
        # This parameter is required.
        self.consumers = consumers
        # The revision returned by the last query. Set this parameter to 0 for the initial configuration.
        # 
        # This parameter is required.
        self.expected_revision = expected_revision
        # The global requests per minute (RPM) limit for the model within the instance. Omitting this parameter disables the global quota.
        self.global_rpm = global_rpm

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

        if self.global_rpm is not None:
            result['globalRpm'] = self.global_rpm

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.consumer_groups = []
        if m.get('consumerGroups') is not None:
            for k1 in m.get('consumerGroups'):
                temp_model = main_models.UpdateModelRequestRateLimitRequestConsumerGroups()
                self.consumer_groups.append(temp_model.from_map(k1))

        self.consumers = []
        if m.get('consumers') is not None:
            for k1 in m.get('consumers'):
                temp_model = main_models.UpdateModelRequestRateLimitRequestConsumers()
                self.consumers.append(temp_model.from_map(k1))

        if m.get('expectedRevision') is not None:
            self.expected_revision = m.get('expectedRevision')

        if m.get('globalRpm') is not None:
            self.global_rpm = m.get('globalRpm')

        return self

class UpdateModelRequestRateLimitRequestConsumers(DaraModel):
    def __init__(
        self,
        consumer_id: str = None,
        rpm: int = None,
    ):
        # The consumer ID.
        # 
        # This parameter is required.
        self.consumer_id = consumer_id
        # The requests per minute (RPM) limit for the consumer using the model.
        # 
        # This parameter is required.
        self.rpm = rpm

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_id is not None:
            result['consumerId'] = self.consumer_id

        if self.rpm is not None:
            result['rpm'] = self.rpm

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerId') is not None:
            self.consumer_id = m.get('consumerId')

        if m.get('rpm') is not None:
            self.rpm = m.get('rpm')

        return self

class UpdateModelRequestRateLimitRequestConsumerGroups(DaraModel):
    def __init__(
        self,
        consumer_group_id: str = None,
        rpm: int = None,
    ):
        # The consumer group ID. This parameter is required when submitting rules for the group.
        self.consumer_group_id = consumer_group_id
        # The requests per minute (RPM) limit for each member of the group using the model. This parameter is required when submitting rules for the group.
        self.rpm = rpm

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group_id is not None:
            result['consumerGroupId'] = self.consumer_group_id

        if self.rpm is not None:
            result['rpm'] = self.rpm

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerGroupId') is not None:
            self.consumer_group_id = m.get('consumerGroupId')

        if m.get('rpm') is not None:
            self.rpm = m.get('rpm')

        return self

