# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class LeadsSubmitFeedbackRequest(DaraModel):
    def __init__(
        self,
        feedback_info: str = None,
        feedback_json: str = None,
        leads_id: int = None,
        leads_status: int = None,
        no_intention_reason: str = None,
    ):
        # The feedback information. This parameter is required when NoIntentionReason is set to other.
        self.feedback_info = feedback_info
        # The structured feedback JSON.
        self.feedback_json = feedback_json
        # The lead ID.
        # 
        # This parameter is required.
        self.leads_id = leads_id
        # The target lead status. Valid values: 2: Following up. 3: No interest. 4: Interested.
        # 
        # This parameter is required.
        self.leads_status = leads_status
        # The reason for no interest. This parameter is required when LeadsStatus is set to 3. Valid values:
        # - refuse: The customer explicitly refuses contact.
        # - competitor: The customer already uses a competitor.
        # - closed: The customer\"s business is closed.
        # - unreachable: The customer cannot be reached.
        # - other: Other reasons.
        self.no_intention_reason = no_intention_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.feedback_info is not None:
            result['FeedbackInfo'] = self.feedback_info

        if self.feedback_json is not None:
            result['FeedbackJson'] = self.feedback_json

        if self.leads_id is not None:
            result['LeadsId'] = self.leads_id

        if self.leads_status is not None:
            result['LeadsStatus'] = self.leads_status

        if self.no_intention_reason is not None:
            result['NoIntentionReason'] = self.no_intention_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FeedbackInfo') is not None:
            self.feedback_info = m.get('FeedbackInfo')

        if m.get('FeedbackJson') is not None:
            self.feedback_json = m.get('FeedbackJson')

        if m.get('LeadsId') is not None:
            self.leads_id = m.get('LeadsId')

        if m.get('LeadsStatus') is not None:
            self.leads_status = m.get('LeadsStatus')

        if m.get('NoIntentionReason') is not None:
            self.no_intention_reason = m.get('NoIntentionReason')

        return self

