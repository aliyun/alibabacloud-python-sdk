# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDistributionShrinkRequest(DaraModel):
    def __init__(
        self,
        article_id: str = None,
        channels_shrink: str = None,
        client_token: str = None,
        expected_website_draft_version: int = None,
        take_over_website: bool = None,
        website_id: str = None,
    ):
        # The article ID.
        # 
        # This parameter is required.
        self.article_id = article_id
        # The list of selected channels.
        # 
        # This parameter is required.
        self.channels_shrink = channels_shrink
        # The website selection request token. Keep this value unchanged for retries of the same request. The length must be 1 to 128 characters.
        self.client_token = client_token
        # The expected website draft version. Set this parameter to 0 for the first request, and use the most recently retrieved value for subsequent requests.
        self.expected_website_draft_version = expected_website_draft_version
        # Specifies whether to explicitly take over the automatic delivery of this website, which requires manual submission.
        self.take_over_website = take_over_website
        # The target website ID for the current official website distribution. This does not change the ownership of the main draft, session, or plan.
        self.website_id = website_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.article_id is not None:
            result['ArticleId'] = self.article_id

        if self.channels_shrink is not None:
            result['Channels'] = self.channels_shrink

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.expected_website_draft_version is not None:
            result['ExpectedWebsiteDraftVersion'] = self.expected_website_draft_version

        if self.take_over_website is not None:
            result['TakeOverWebsite'] = self.take_over_website

        if self.website_id is not None:
            result['WebsiteId'] = self.website_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArticleId') is not None:
            self.article_id = m.get('ArticleId')

        if m.get('Channels') is not None:
            self.channels_shrink = m.get('Channels')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ExpectedWebsiteDraftVersion') is not None:
            self.expected_website_draft_version = m.get('ExpectedWebsiteDraftVersion')

        if m.get('TakeOverWebsite') is not None:
            self.take_over_website = m.get('TakeOverWebsite')

        if m.get('WebsiteId') is not None:
            self.website_id = m.get('WebsiteId')

        return self

