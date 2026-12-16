# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFeedbackInfoRequest(DaraModel):
    def __init__(
        self,
        feedback_id: str = None,
        lang: str = None,
    ):
        # The ID of the feedback ticket.
        # > You can call the [ListFeedback](~~ListFeedback~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.feedback_id = feedback_id
        # The language of the request and response messages. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.feedback_id is not None:
            result['FeedbackId'] = self.feedback_id

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FeedbackId') is not None:
            self.feedback_id = m.get('FeedbackId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

