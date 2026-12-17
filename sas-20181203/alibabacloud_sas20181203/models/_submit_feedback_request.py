# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class SubmitFeedbackRequest(DaraModel):
    def __init__(
        self,
        user_attachments: List[str] = None,
        user_content: str = None,
    ):
        # The list of keys for the uploaded attachments.
        self.user_attachments = user_attachments
        # The feedback content.
        # 
        # This parameter is required.
        self.user_content = user_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.user_attachments is not None:
            result['UserAttachments'] = self.user_attachments

        if self.user_content is not None:
            result['UserContent'] = self.user_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UserAttachments') is not None:
            self.user_attachments = m.get('UserAttachments')

        if m.get('UserContent') is not None:
            self.user_content = m.get('UserContent')

        return self

