# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddMediaRequest(DaraModel):
    def __init__(
        self,
        cate_id: int = None,
        cover_url: str = None,
        description: str = None,
        file_url: str = None,
        input_unbind: bool = None,
        media_workflow_id: str = None,
        media_workflow_user_data: str = None,
        override_params: str = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        tags: str = None,
        title: str = None,
    ):
        # The ID of the category to which the media file belongs. The ID cannot be a negative number.
        self.cate_id = cate_id
        # The URL of the cover image. This is the storage address of the cover image that you want to set. You can obtain the URL by choosing **MPS Console** > **Workflows** > **Media Buckets** or **OSS Console** > **My Access Paths**.
        # 
        # - The URL cannot exceed 3,200 bytes in length.
        # - The URL must comply with RFC 2396 and be encoded in UTF-8 and URL-encoded. For more information, see [URL encoding](https://help.aliyun.com/document_detail/423796.html).
        self.cover_url = cover_url
        # The description.
        # 
        # - The description cannot exceed 1,024 bytes in length.
        # - The description must be encoded in UTF-8.
        self.description = description
        # The path of the input file. You can obtain the path from the MPS or OSS console. For detailed trigger rules, see **Workflow trigger matching rules** below.
        # 
        # - Only OSS HTTP URLs are supported. CDN URLs and HTTPS URLs are not supported.
        # - The URL cannot exceed 3,200 bytes in length.
        # - The URL must comply with RFC 2396 and be encoded in UTF-8 and URL-encoded. For more information, see [URL encoding](https://help.aliyun.com/document_detail/423796.html).
        # 
        # This parameter is required.
        self.file_url = file_url
        # Specifies whether to check whether the specified workflow supports the input path. We recommend that you set this parameter to true to avoid errors caused by incorrect paths. Valid values:
        # 
        # - **true**: checks the input path.
        # 
        # - **false**: does not check the input path.
        self.input_unbind = input_unbind
        # The ID of the media workflow. You can obtain the ID from the MPS console or by calling the [Add a media workflow](https://help.aliyun.com/document_detail/44437.html) operation.
        # > 
        # > - The task for this parameter is an [asynchronous task](https://help.aliyun.com/document_detail/3027615.html). After the task is submitted, it is not completed immediately but queued for asynchronous execution in the background.
        self.media_workflow_id = media_workflow_id
        # The custom user data of the media workflow.
        # 
        # - The data cannot exceed 1,024 bytes in length.
        # - The data must be encoded in UTF-8.
        self.media_workflow_user_data = media_workflow_user_data
        # The override parameters.
        # 
        # - Example 1: Override subtitles for HLS packaging: `{"WebVTTSubtitleOverrides",[{"RefActivityName":"subtitleNode","WebVTTSubtitleURL":"http://test.oss-cn-hangzhou.aliyuncs.com/example1.vtt"}]}`.
        # - Example 2: Override subtitles for DASH packaging: `{"subtitleTransNodeName":{"InputConfig":{"Format":"stl","InputFile":{"URL":"http://subtitleBucket.oss-cn-hangzhou.aliyuncs.com/package/example/CENG.stl"}}}}`.
        self.override_params = override_params
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The list of tags.
        # 
        # > In ApsaraVideo Media Processing, each tag of a media file is independent. You can search the Media Library to find all media files that have the same tag.
        # 
        # - Separate multiple tags with commas (,). You can specify up to 16 tags.
        # - A single tag cannot exceed 32 bytes in length.
        # 
        # - The tags must be encoded in UTF-8.
        self.tags = tags
        # The title of the media file.
        # 
        # - The title cannot exceed 128 bytes in length.
        # - The title must be encoded in UTF-8.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cate_id is not None:
            result['CateId'] = self.cate_id

        if self.cover_url is not None:
            result['CoverURL'] = self.cover_url

        if self.description is not None:
            result['Description'] = self.description

        if self.file_url is not None:
            result['FileURL'] = self.file_url

        if self.input_unbind is not None:
            result['InputUnbind'] = self.input_unbind

        if self.media_workflow_id is not None:
            result['MediaWorkflowId'] = self.media_workflow_id

        if self.media_workflow_user_data is not None:
            result['MediaWorkflowUserData'] = self.media_workflow_user_data

        if self.override_params is not None:
            result['OverrideParams'] = self.override_params

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CateId') is not None:
            self.cate_id = m.get('CateId')

        if m.get('CoverURL') is not None:
            self.cover_url = m.get('CoverURL')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FileURL') is not None:
            self.file_url = m.get('FileURL')

        if m.get('InputUnbind') is not None:
            self.input_unbind = m.get('InputUnbind')

        if m.get('MediaWorkflowId') is not None:
            self.media_workflow_id = m.get('MediaWorkflowId')

        if m.get('MediaWorkflowUserData') is not None:
            self.media_workflow_user_data = m.get('MediaWorkflowUserData')

        if m.get('OverrideParams') is not None:
            self.override_params = m.get('OverrideParams')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

