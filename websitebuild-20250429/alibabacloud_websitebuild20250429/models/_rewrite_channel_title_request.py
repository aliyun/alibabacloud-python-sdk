# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RewriteChannelTitleRequest(DaraModel):
    def __init__(
        self,
        draft_id: str = None,
        expected_website_draft_version: int = None,
        user_requirement: str = None,
        website_id: str = None,
    ):
        # The channel draft ID.
        # 
        # This parameter is required.
        self.draft_id = draft_id
        # The expected version of the website draft. Set this parameter to 0 for the first request and use the most recently retrieved value for subsequent requests.
        self.expected_website_draft_version = expected_website_draft_version
        # The custom requirement specified by the user. This parameter is optional and accepts free text.
        self.user_requirement = user_requirement
        # The ID of the target website corresponding to the current website draft.
        self.website_id = website_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.draft_id is not None:
            result['DraftId'] = self.draft_id

        if self.expected_website_draft_version is not None:
            result['ExpectedWebsiteDraftVersion'] = self.expected_website_draft_version

        if self.user_requirement is not None:
            result['UserRequirement'] = self.user_requirement

        if self.website_id is not None:
            result['WebsiteId'] = self.website_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DraftId') is not None:
            self.draft_id = m.get('DraftId')

        if m.get('ExpectedWebsiteDraftVersion') is not None:
            self.expected_website_draft_version = m.get('ExpectedWebsiteDraftVersion')

        if m.get('UserRequirement') is not None:
            self.user_requirement = m.get('UserRequirement')

        if m.get('WebsiteId') is not None:
            self.website_id = m.get('WebsiteId')

        return self

