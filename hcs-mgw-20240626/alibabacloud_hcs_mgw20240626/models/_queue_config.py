# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueueConfig(DaraModel):
    def __init__(
        self,
        queue_access_id: str = None,
        queue_access_key: str = None,
        queue_domain: str = None,
        queue_name: str = None,
        queue_region: str = None,
        queue_type: str = None,
    ):
        # The access key for the message queue.
        self.queue_access_id = queue_access_id
        # The access key for the message queue.
        self.queue_access_key = queue_access_key
        # The access domain name of the message queue.
        self.queue_domain = queue_domain
        # The name of the message queue.
        self.queue_name = queue_name
        # The region where the message queue is located.
        self.queue_region = queue_region
        # The message queue type. The value is aws_sqs for an S3 source and aliyun_smq for an OSS source.
        self.queue_type = queue_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.queue_access_id is not None:
            result['QueueAccessId'] = self.queue_access_id

        if self.queue_access_key is not None:
            result['QueueAccessKey'] = self.queue_access_key

        if self.queue_domain is not None:
            result['QueueDomain'] = self.queue_domain

        if self.queue_name is not None:
            result['QueueName'] = self.queue_name

        if self.queue_region is not None:
            result['QueueRegion'] = self.queue_region

        if self.queue_type is not None:
            result['QueueType'] = self.queue_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('QueueAccessId') is not None:
            self.queue_access_id = m.get('QueueAccessId')

        if m.get('QueueAccessKey') is not None:
            self.queue_access_key = m.get('QueueAccessKey')

        if m.get('QueueDomain') is not None:
            self.queue_domain = m.get('QueueDomain')

        if m.get('QueueName') is not None:
            self.queue_name = m.get('QueueName')

        if m.get('QueueRegion') is not None:
            self.queue_region = m.get('QueueRegion')

        if m.get('QueueType') is not None:
            self.queue_type = m.get('QueueType')

        return self

