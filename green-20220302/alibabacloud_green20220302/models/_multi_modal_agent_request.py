# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MultiModalAgentRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        service_parameters: str = None,
    ):
        # The unique identifier of the whiteboard application. To obtain the whiteboard application ID, refer to [CreateApp](https://help.aliyun.com/document_detail/204234.html). This parameter is actually required. If it is not provided, the API returns a 408 error: no permission(service is invalid:null).
        self.app_id = app_id
        # The parameter set required by the moderation service. The taskId parameter specifies the ID of the detection task to query. You can specify only one taskId at a time.
        self.service_parameters = service_parameters

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['AppID'] = self.app_id

        if self.service_parameters is not None:
            result['ServiceParameters'] = self.service_parameters

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppID') is not None:
            self.app_id = m.get('AppID')

        if m.get('ServiceParameters') is not None:
            self.service_parameters = m.get('ServiceParameters')

        return self

