# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class IntelligenceFeedbackRequest(DaraModel):
    def __init__(
        self,
        feedback_info: str = None,
        feedback_json: str = None,
        group_id: int = None,
        opportunity_id: str = None,
        opportunity_name: str = None,
        target_status: int = None,
    ):
        # The feedback information. This parameter is required when TargetStatus is set to 3 or 4.
        self.feedback_info = feedback_info
        # The structured feedback in JSON format.
        self.feedback_json = feedback_json
        # The ID of the intelligence group.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The ID of the associated opportunity.
        self.opportunity_id = opportunity_id
        # The name of the associated opportunity.
        self.opportunity_name = opportunity_name
        # The target status. Valid values: 2: following up, 3: no intention, 4: intention.
        # 
        # This parameter is required.
        self.target_status = target_status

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

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.opportunity_id is not None:
            result['OpportunityId'] = self.opportunity_id

        if self.opportunity_name is not None:
            result['OpportunityName'] = self.opportunity_name

        if self.target_status is not None:
            result['TargetStatus'] = self.target_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FeedbackInfo') is not None:
            self.feedback_info = m.get('FeedbackInfo')

        if m.get('FeedbackJson') is not None:
            self.feedback_json = m.get('FeedbackJson')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('OpportunityId') is not None:
            self.opportunity_id = m.get('OpportunityId')

        if m.get('OpportunityName') is not None:
            self.opportunity_name = m.get('OpportunityName')

        if m.get('TargetStatus') is not None:
            self.target_status = m.get('TargetStatus')

        return self

