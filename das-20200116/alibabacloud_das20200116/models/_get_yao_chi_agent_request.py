# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetYaoChiAgentRequest(DaraModel):
    def __init__(
        self,
        extra_info: str = None,
        image_keys: str = None,
        query: str = None,
        session_id: str = None,
        source: str = None,
    ):
        # The additional information, which is a JSON string. This parameter is optional.
        self.extra_info = extra_info
        # The paths of multimodal resources, such as OSS paths. This parameter is optional and required for multimodal interaction. Separate multiple paths with commas.
        self.image_keys = image_keys
        # The natural language description of the query.
        # 
        # This parameter is required.
        self.query = query
        # The session ID, which is a UUID string. This parameter is optional. If this parameter is not specified, a new session is created. To maintain context in a conversation, keep the same session ID.
        self.session_id = session_id
        # The source cloud service. This parameter is optional. It specifies the cloud service to which the Q&A belongs. If this parameter is not specified, the default value is yaochi.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extra_info is not None:
            result['ExtraInfo'] = self.extra_info

        if self.image_keys is not None:
            result['ImageKeys'] = self.image_keys

        if self.query is not None:
            result['Query'] = self.query

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExtraInfo') is not None:
            self.extra_info = m.get('ExtraInfo')

        if m.get('ImageKeys') is not None:
            self.image_keys = m.get('ImageKeys')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

