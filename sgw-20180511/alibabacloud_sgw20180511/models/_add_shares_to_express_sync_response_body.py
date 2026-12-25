# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddSharesToExpressSyncResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        mns_full_sync_delay: int = None,
        mns_inner_endpoint: str = None,
        mns_public_endpoint: str = None,
        mns_queues: str = None,
        mns_topic: str = None,
        request_id: str = None,
        success: bool = None,
        task_id: str = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The latency of the first full synchronization, in seconds.
        self.mns_full_sync_delay = mns_full_sync_delay
        # The internal endpoint of Simple Message Queue (formerly MNS) used by the express synchronization group.
        self.mns_inner_endpoint = mns_inner_endpoint
        # The public endpoint of Simple Message Queue (formerly MNS) used by the express synchronization group.
        self.mns_public_endpoint = mns_public_endpoint
        # The Simple Message Queue (formerly MNS) queues used by the express synchronization group.
        self.mns_queues = mns_queues
        # The Simple Message Queue (formerly MNS) topic used by the express synchronization group.
        self.mns_topic = mns_topic
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The ID of the task.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.mns_full_sync_delay is not None:
            result['MnsFullSyncDelay'] = self.mns_full_sync_delay

        if self.mns_inner_endpoint is not None:
            result['MnsInnerEndpoint'] = self.mns_inner_endpoint

        if self.mns_public_endpoint is not None:
            result['MnsPublicEndpoint'] = self.mns_public_endpoint

        if self.mns_queues is not None:
            result['MnsQueues'] = self.mns_queues

        if self.mns_topic is not None:
            result['MnsTopic'] = self.mns_topic

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('MnsFullSyncDelay') is not None:
            self.mns_full_sync_delay = m.get('MnsFullSyncDelay')

        if m.get('MnsInnerEndpoint') is not None:
            self.mns_inner_endpoint = m.get('MnsInnerEndpoint')

        if m.get('MnsPublicEndpoint') is not None:
            self.mns_public_endpoint = m.get('MnsPublicEndpoint')

        if m.get('MnsQueues') is not None:
            self.mns_queues = m.get('MnsQueues')

        if m.get('MnsTopic') is not None:
            self.mns_topic = m.get('MnsTopic')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

