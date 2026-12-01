# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUploadMediaRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        entity_id: str = None,
        file_info: str = None,
        media_meta_data: str = None,
        post_process_config: str = None,
        upload_target_config: str = None,
        user_data: str = None,
    ):
        # The application ID. Default value: app-1000000.
        self.app_id = app_id
        # The entity ID. You can call the CreateEntity operation to create an entity and customize the dynamic metadata structure.
        self.entity_id = entity_id
        # The file information in JSON format. This parameter contains the following fields:
        # - Type (required): the file type. Valid values: video, image, audio, text, and other.
        # - Name (required): the file name without the file name extension.
        # - Size (optional): the file size.
        # - Ext (required): the file name extension.
        self.file_info = file_info
        # The metadata of the media asset to upload, in JSON format.
        # 
        # Title (required):
        # - The maximum length is 128 characters.
        # - UTF-8 encoded.
        # 
        # Description (optional):
        # - The maximum length is 1024 characters.
        # - UTF-8 encoded.
        # 
        # CateId (optional): the category ID.
        # 
        # Tags (optional): the tags.
        # 
        # BusinessType (required): the business type. Valid values:
        # - When Type = video:
        # opening: opening credits. ending: ending credits.
        # - When Type = image:
        #   default: default.
        #   cover: cover image.
        # - When Type = text:
        #   subtitles: subtitles.
        #   font: font.
        # - When Type = material:
        #   watermark: watermark.
        # - general: general-purpose.
        # 
        # CoverURL (optional): the cover URL.
        # 
        # DynamicMetaData: the dynamic metadata. The value is a string.
        self.media_meta_data = media_meta_data
        # Specifies the post-upload processing action when Type = video or audio.
        # 
        # ProcessType: set to Workflow.
        # 
        # > 
        # > - This parameter triggers an [asynchronous task](https://help.aliyun.com/document_detail/3027141.html). After submission, the task is not immediately completed and enters a background queue for asynchronous execution.
        self.post_process_config = post_process_config
        # The destination storage address.
        # 
        # - StorageType: only oss is supported.
        # - StorageLocation: only VOD storage is supported. User-owned OSS storage is not supported.
        self.upload_target_config = upload_target_config
        # The custom settings. The value is a JSON string that supports settings such as message callbacks.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.entity_id is not None:
            result['EntityId'] = self.entity_id

        if self.file_info is not None:
            result['FileInfo'] = self.file_info

        if self.media_meta_data is not None:
            result['MediaMetaData'] = self.media_meta_data

        if self.post_process_config is not None:
            result['PostProcessConfig'] = self.post_process_config

        if self.upload_target_config is not None:
            result['UploadTargetConfig'] = self.upload_target_config

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('EntityId') is not None:
            self.entity_id = m.get('EntityId')

        if m.get('FileInfo') is not None:
            self.file_info = m.get('FileInfo')

        if m.get('MediaMetaData') is not None:
            self.media_meta_data = m.get('MediaMetaData')

        if m.get('PostProcessConfig') is not None:
            self.post_process_config = m.get('PostProcessConfig')

        if m.get('UploadTargetConfig') is not None:
            self.upload_target_config = m.get('UploadTargetConfig')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

