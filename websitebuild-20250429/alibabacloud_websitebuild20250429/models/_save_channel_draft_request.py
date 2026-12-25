# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class SaveChannelDraftRequest(DaraModel):
    def __init__(
        self,
        adapted_content: str = None,
        adapted_title: str = None,
        channel_account_name: str = None,
        clear_cover_images: bool = None,
        cover_images: List[main_models.SaveChannelDraftRequestCoverImages] = None,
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
        self.cover_images = cover_images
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
        if self.cover_images:
            for v1 in self.cover_images:
                 if v1:
                    v1.validate()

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

        result['CoverImages'] = []
        if self.cover_images is not None:
            for k1 in self.cover_images:
                result['CoverImages'].append(k1.to_map() if k1 else None)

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

        self.cover_images = []
        if m.get('CoverImages') is not None:
            for k1 in m.get('CoverImages'):
                temp_model = main_models.SaveChannelDraftRequestCoverImages()
                self.cover_images.append(temp_model.from_map(k1))

        if m.get('DraftId') is not None:
            self.draft_id = m.get('DraftId')

        if m.get('ExpectedWebsiteDraftVersion') is not None:
            self.expected_website_draft_version = m.get('ExpectedWebsiteDraftVersion')

        if m.get('WebsiteId') is not None:
            self.website_id = m.get('WebsiteId')

        if m.get('WebsiteNavName') is not None:
            self.website_nav_name = m.get('WebsiteNavName')

        return self

class SaveChannelDraftRequestCoverImages(DaraModel):
    def __init__(
        self,
        image_url: str = None,
        material_file_id: str = None,
        sort_order: int = None,
    ):
        # The image URL.
        # 
        # This parameter is required.
        self.image_url = image_url
        # The file ID in the material center (optional).
        self.material_file_id = material_file_id
        # The ordinal number.
        # 
        # This parameter is required.
        self.sort_order = sort_order

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.material_file_id is not None:
            result['MaterialFileId'] = self.material_file_id

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('MaterialFileId') is not None:
            self.material_file_id = m.get('MaterialFileId')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        return self

