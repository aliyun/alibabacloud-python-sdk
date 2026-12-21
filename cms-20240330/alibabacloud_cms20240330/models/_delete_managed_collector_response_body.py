# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteManagedCollectorResponseBody(DaraModel):
    def __init__(
        self,
        collector_id: str = None,
        request_id: str = None,
        revision: int = None,
        status: str = None,
    ):
        # The instance identity of the managed Collector. This value is returned by the create operation. Use the same instance identity for query, update, and delete operations.
        self.collector_id = collector_id
        # The unique ID of the request, which is used to locate server-side requests and troubleshoot issues.
        self.request_id = request_id
        # The revision number of the instance, which indicates the instance change revision accepted by the control plane. When you update the instance, pass the current value obtained from the query to expectedVersion.
        self.revision = revision
        # Instance status of the instance. Valid values: Creating, Running, Updating, Failed, Deleting, and Deleted. Instance status after the operation is accepted does not indicate that the asynchronous deployment or cleanup is complete.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.collector_id is not None:
            result['collectorId'] = self.collector_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.revision is not None:
            result['revision'] = self.revision

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('collectorId') is not None:
            self.collector_id = m.get('collectorId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

