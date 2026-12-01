# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RegisterMediaInfoRequest(DaraModel):
    def __init__(
        self,
        business_type: str = None,
        cate_id: int = None,
        client_token: str = None,
        cover_url: str = None,
        description: str = None,
        input_url: str = None,
        media_tags: str = None,
        media_type: str = None,
        overwrite: bool = None,
        reference_id: str = None,
        register_config: str = None,
        smart_tag_template_id: str = None,
        title: str = None,
        user_data: str = None,
        workflow_id: str = None,
    ):
        # The business type of the media asset. Valid values:
        # 
        # - subtitles
        # - font
        # - watermark
        # - opening
        # - ending
        # - general
        self.business_type = business_type
        # The category ID.
        self.cate_id = cate_id
        # The client token. A 32-character UUID that ensures the idempotence of the request.
        self.client_token = client_token
        # The cover image URL.
        # 
        # - Maximum length: 128 bytes.
        # 
        # - UTF-8 encoded.
        self.cover_url = cover_url
        # The content description.
        # 
        # - Maximum length: 1024 bytes.
        # 
        # - UTF-8 encoded.
        self.description = description
        # The URL of the media asset to be registered in the corresponding system. Once registered, this URL cannot be changed and is attached to the IMS mediaId.
        # 
        # - OSS URL. Two formats are supported:
        #  
        # http(s)://example-bucket.oss-cn-shanghai.aliyuncs.com/example.mp4
        # 
        # oss://example-bucket/example.mp4
        #  (This format assumes by default that the OSS region is the same as the service registration area.)
        # 
        # - VOD media asset:
        # 
        # vod://\*\*\*20b48fb04483915d4f2cd8ac****
        # 
        # This parameter is required.
        self.input_url = input_url
        # The tags.
        # 
        # - Maximum number of tags: 16.
        # 
        # - Separate multiple tags with commas.
        # 
        # - Maximum length of a single tag: 32 bytes.
        # 
        # - UTF-8 encoded.
        self.media_tags = media_tags
        # The media type of the media asset. Valid values:
        # 
        # - image
        # - video
        # - audio
        # - text
        # 
        # When the value is "text", the businessType must be set to "subtitles" or "font".
        # 
        # Specify this field as needed. When the InputURL field is an OSS URL, the media type can also be automatically determined based on the file name extension (only for image, video, and audio file extensions). For the mapping between file extensions and media types, see [File formats](https://help.aliyun.com/document_detail/466207.html).
        self.media_type = media_type
        # Specifies whether to overwrite an existing registered media asset. Default value: false.
        # 
        # - true: If the inputUrl is already registered, the existing media asset is deleted and a new media asset is registered.
        # 
        # - false: If the inputUrl is already registered, the new media asset is not registered. Duplicate inputUrl values are not supported.
        self.overwrite = overwrite
        # The custom ID. Only lowercase letters, uppercase letters, digits, hyphens (-), and underscores (_) are supported. The length must be 6 to 64 characters. The ID must be unique for each user.
        self.reference_id = reference_id
        # The registration configuration.
        # 
        # By default, a sprite image is generated for the media asset. To disable this, set the NeedSprite field to false.
        # 
        # By default, a snapshot is generated. To disable this, set the NeedSnapshot field to false.
        # 
        # To specify the time for the cover image, configure CoverConfig, which contains the following field:
        # - StartTime: The time in seconds at which the cover image is captured from the media asset. Up to four decimal places are supported.
        # 
        # After media asset registration, to import the media asset into a custom search library, configure SearchLibName. For information about how to create and use a custom search library, see [Use a custom search library](~~2796619#dd34d8c740yj9~~).
        self.register_config = register_config
        # The intelligent tagging template. Valid values:
        # - S00000101-300080: A system template that includes NLP content understanding.
        # - S00000103-000001: A system template that includes NLP content understanding and all [tagging capabilities](~~2804526#93b27f536airj~~).
        # - S00000103-000002: A system template that includes all [tagging capabilities](~~2804526#93b27f536airj~~) but does not include NLP content understanding.
        # 
        # For more information about tagging capabilities, see the documentation.
        # 
        # After this field is configured, an intelligent tagging analysis task is automatically initiated upon media asset registration. For billing information, see [Billing of Smart Tag Standard Edition](https://help.aliyun.com/document_detail/600262.html).
        self.smart_tag_template_id = smart_tag_template_id
        # The title. If not provided, a default title is automatically generated based on the date.
        # 
        # - Maximum length: 128 bytes.
        # 
        # - UTF-8 encoded.
        self.title = title
        # The user data. Custom callback URL configuration is supported. For configuration instructions, see [Configure a callback upon editing completion](https://help.aliyun.com/document_detail/451631.html).
        # 
        # - Maximum length: 1024 bytes.
        # 
        # - UTF-8 encoded.
        # 
        # - Json format.
        self.user_data = user_data
        # The workflow ID.
        self.workflow_id = workflow_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_type is not None:
            result['BusinessType'] = self.business_type

        if self.cate_id is not None:
            result['CateId'] = self.cate_id

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.cover_url is not None:
            result['CoverURL'] = self.cover_url

        if self.description is not None:
            result['Description'] = self.description

        if self.input_url is not None:
            result['InputURL'] = self.input_url

        if self.media_tags is not None:
            result['MediaTags'] = self.media_tags

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.overwrite is not None:
            result['Overwrite'] = self.overwrite

        if self.reference_id is not None:
            result['ReferenceId'] = self.reference_id

        if self.register_config is not None:
            result['RegisterConfig'] = self.register_config

        if self.smart_tag_template_id is not None:
            result['SmartTagTemplateId'] = self.smart_tag_template_id

        if self.title is not None:
            result['Title'] = self.title

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.workflow_id is not None:
            result['WorkflowId'] = self.workflow_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessType') is not None:
            self.business_type = m.get('BusinessType')

        if m.get('CateId') is not None:
            self.cate_id = m.get('CateId')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CoverURL') is not None:
            self.cover_url = m.get('CoverURL')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('InputURL') is not None:
            self.input_url = m.get('InputURL')

        if m.get('MediaTags') is not None:
            self.media_tags = m.get('MediaTags')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Overwrite') is not None:
            self.overwrite = m.get('Overwrite')

        if m.get('ReferenceId') is not None:
            self.reference_id = m.get('ReferenceId')

        if m.get('RegisterConfig') is not None:
            self.register_config = m.get('RegisterConfig')

        if m.get('SmartTagTemplateId') is not None:
            self.smart_tag_template_id = m.get('SmartTagTemplateId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('WorkflowId') is not None:
            self.workflow_id = m.get('WorkflowId')

        return self

