# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SaveChannelDraftShrinkRequest(DaraModel):
    def __init__(
        self,
        adapted_content: str = None,
        adapted_title: str = None,
        channel_account_name: str = None,
        clear_cover_images: bool = None,
        cover_images_shrink: str = None,
        draft_id: str = None,
        expected_website_draft_version: int = None,
        website_id: str = None,
        website_nav_name: str = None,
    ):
        # The channel content (outside China only).
        self.adapted_content = adapted_content
        # The channel title.
        self.adapted_title = adapted_title
        # The display name of the publishing account. An empty value does not overwrite the original value. Maximum length: 256 characters.
        self.channel_account_name = channel_account_name
        # Specifies whether to clear all channel cover images. If you set this parameter to true, you cannot specify a non-empty cover image list at the same time.
        self.clear_cover_images = clear_cover_images
        # The collection of channel cover images. This parameter fully overwrites the existing cover images.
        self.cover_images_shrink = cover_images_shrink
        # The ID of the channel draft.
        # 
        # This parameter is required.
        self.draft_id = draft_id
        # The expected version of the website draft. Set this parameter to 0 for the initial request, and use the most recently retrieved value for subsequent requests.
        self.expected_website_draft_version = expected_website_draft_version
        # The ID of the target website corresponding to the current website draft.
        self.website_id = website_id
        # The name of the article column in Wanxiaozhi 1.0. This parameter is required only when the article column is not enabled for the website.
        self.website_nav_name = website_nav_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.adapted_content is not None:
            result['AdaptedContent'] = self.adapted_content

        if self.adapted_title is not None:
            result['AdaptedTitle'] = self.adapted_title

        if self.channel_account_name is not None:
            result['ChannelAccountName'] = self.channel_account_name

        if self.clear_cover_images is not None:
            result['ClearCoverImages'] = self.clear_cover_images

        if self.cover_images_shrink is not None:
            result['CoverImages'] = self.cover_images_shrink

        if self.draft_id is not None:
            result['DraftId'] = self.draft_id

        if self.expected_website_draft_version is not None:
            result['ExpectedWebsiteDraftVersion'] = self.expected_website_draft_version

        if self.website_id is not None:
            result['WebsiteId'] = self.website_id

        if self.website_nav_name is not None:
            result['WebsiteNavName'] = self.website_nav_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdaptedContent') is not None:
            self.adapted_content = m.get('AdaptedContent')

        if m.get('AdaptedTitle') is not None:
            self.adapted_title = m.get('AdaptedTitle')

        if m.get('ChannelAccountName') is not None:
            self.channel_account_name = m.get('ChannelAccountName')

        if m.get('ClearCoverImages') is not None:
            self.clear_cover_images = m.get('ClearCoverImages')

        if m.get('CoverImages') is not None:
            self.cover_images_shrink = m.get('CoverImages')

        if m.get('DraftId') is not None:
            self.draft_id = m.get('DraftId')

        if m.get('ExpectedWebsiteDraftVersion') is not None:
            self.expected_website_draft_version = m.get('ExpectedWebsiteDraftVersion')

        if m.get('WebsiteId') is not None:
            self.website_id = m.get('WebsiteId')

        if m.get('WebsiteNavName') is not None:
            self.website_nav_name = m.get('WebsiteNavName')

        return self

