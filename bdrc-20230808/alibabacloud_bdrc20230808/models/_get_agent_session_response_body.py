# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_bdrc20230808 import models as main_models
from darabonba.model import DaraModel

class GetAgentSessionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAgentSessionResponseBodyData = None,
        request_id: str = None,
    ):
        # The session details.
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
            temp_model = main_models.GetAgentSessionResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAgentSessionResponseBodyData(DaraModel):
    def __init__(
        self,
        archived_time: int = None,
        created_time: int = None,
        last_message_time: int = None,
        session_id: str = None,
        title: str = None,
    ):
        # The archiving time in epoch seconds. A value of 0 indicates that the session is not archived.
        self.archived_time = archived_time
        # The creation time in epoch seconds.
        self.created_time = created_time
        # The last message time in epoch seconds.
        self.last_message_time = last_message_time
        # The session ID.
        self.session_id = session_id
        # The session title.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.archived_time is not None:
            result['ArchivedTime'] = self.archived_time

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.last_message_time is not None:
            result['LastMessageTime'] = self.last_message_time

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArchivedTime') is not None:
            self.archived_time = m.get('ArchivedTime')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('LastMessageTime') is not None:
            self.last_message_time = m.get('LastMessageTime')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

