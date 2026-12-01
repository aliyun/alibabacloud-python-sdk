# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddTemplateRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        cover_url: str = None,
        name: str = None,
        preview_media: str = None,
        related_mediaids: str = None,
        source: str = None,
        status: str = None,
        type: str = None,
    ):
        # - The Config of a common template is an encapsulation based on the cloud editing timeline. A custom template Config provides more flexibility. If you have specific requirements, familiarize yourself with the Config structure and customize the template. For more information, see [Config details for common templates](https://help.aliyun.com/document_detail/456193.html).
        # - For more template Config examples, see [Common Config examples for common templates](https://help.aliyun.com/document_detail/451634.html).
        # - For the Config configuration of a one-click video generation template, see [Metric description of configuration parameters for one-click video generation templates](https://help.aliyun.com/document_detail/2878274.html).
        self.config = config
        # The template cover.
        self.cover_url = cover_url
        # The custom template name.
        self.name = name
        # The media ID of the template preview video.
        self.preview_media = preview_media
        # The materials associated with the template, used by the common template editor.
        self.related_mediaids = related_mediaids
        # The template creation source. Valid values:
        # - OpenAPI: Created through OpenAPI.
        # - AliyunConsole: Created in the Alibaba Cloud Management Console.
        # - WebSDK: Created through WebSDK.
        self.source = source
        # The template status. Valid values:
        # - Available: Normal.
        # - Created: Created but unavailable.
        # - Uploading: Uploading.
        # - Processing: The advanced template is being analyzed.
        # - UploadFailed: Upload failed.
        # - ProcessFailed: Advanced template analysis failed.
        self.status = status
        # The templatetype. Valid values:  
        # - Timeline: common template. Created based on the timeline of a video clip project, where multiple materials are spliced across multiple layers. It supports effects such as text-and-image-to-video conversion, photo albums, opening and ending credits, and default watermarks.
        # - VETemplate: advanced template. Created based on Adobe After Effects (AE) effects to achieve advanced media effects with complex animation styles.
        # - BatchEditing: one-click video generation template. Supports configuring parameters such as sticker watermarks, background music, background images, voiceover subtitle styles, title subtitle styles, and output resolution. These parameters are automatically applied when a one-click video generation node is committed.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.cover_url is not None:
            result['CoverUrl'] = self.cover_url

        if self.name is not None:
            result['Name'] = self.name

        if self.preview_media is not None:
            result['PreviewMedia'] = self.preview_media

        if self.related_mediaids is not None:
            result['RelatedMediaids'] = self.related_mediaids

        if self.source is not None:
            result['Source'] = self.source

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('CoverUrl') is not None:
            self.cover_url = m.get('CoverUrl')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PreviewMedia') is not None:
            self.preview_media = m.get('PreviewMedia')

        if m.get('RelatedMediaids') is not None:
            self.related_mediaids = m.get('RelatedMediaids')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

