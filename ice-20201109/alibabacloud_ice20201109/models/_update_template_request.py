# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateTemplateRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        cover_url: str = None,
        name: str = None,
        preview_media: str = None,
        related_mediaids: str = None,
        source: str = None,
        status: str = None,
        template_id: str = None,
    ):
        # The template configuration. For more information, see [Common template configuration details](https://help.aliyun.com/document_detail/456193.html).
        self.config = config
        # The URL of the template cover.
        self.cover_url = cover_url
        # The name of the cloud editing template.
        self.name = name
        # The ID of the preview video media asset.
        self.preview_media = preview_media
        # The media assets associated with the template, used by the common template editor.
        self.related_mediaids = related_mediaids
        # The update source. Default value: OpenAPI. Valid values:
        # - AliyunConsole: Created through the Alibaba Cloud Management Console.
        # - OpenAPI: Created through OpenAPI.
        # - WebSDK: Created through WebSDK.
        self.source = source
        # The template status. Valid values:
        # - Available: Normal.
        # - Created: Created but unavailable.
        # - Uploading: Uploading.
        # - Processing: Analyzing the advanced template.
        # - UploadFailed: Upload failed.
        # - ProcessFailed: Advanced template analysis failed.
        # 
        # > After an advanced template is created, it requires analysis time and its status is Processing. The template is unavailable during this period and can only be used when its status changes to Available. The analysis time depends on the template file size and typically ranges from 10 seconds to 5 minutes.
        self.status = status
        # The ID of the cloud editing template. You can obtain the ID from the [Intelligent Media Services console](https://ice.console.aliyun.com/production/template/list/common) or the response parameters of the [CreateTemplate](https://help.aliyun.com/document_detail/441161.html) operation.
        self.template_id = template_id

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

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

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

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

