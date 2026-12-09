# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_bdrc20230808 import models as main_models
from darabonba.model import DaraModel

class GetBdrcAgentServiceResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetBdrcAgentServiceResponseBodyData = None,
        request_id: str = None,
    ):
        # The activation information of the Agent service.
        self.data = data
        # The unique ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetBdrcAgentServiceResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetBdrcAgentServiceResponseBodyData(DaraModel):
    def __init__(
        self,
        open_time: int = None,
        service_status: str = None,
    ):
        # The activation time of the service. The value is a UNIX timestamp in seconds.
        self.open_time = open_time
        # The activation status of the service. Valid values:
        # - NOT_OPEN: Not activated.
        # - OPENED: Activated.
        # - CEASED: Suspending.
        # - CLOSED: Closed.
        self.service_status = service_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.open_time is not None:
            result['OpenTime'] = self.open_time

        if self.service_status is not None:
            result['ServiceStatus'] = self.service_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OpenTime') is not None:
            self.open_time = m.get('OpenTime')

        if m.get('ServiceStatus') is not None:
            self.service_status = m.get('ServiceStatus')

        return self

