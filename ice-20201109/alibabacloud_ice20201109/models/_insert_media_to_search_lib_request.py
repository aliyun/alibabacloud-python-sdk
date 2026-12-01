# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class InsertMediaToSearchLibRequest(DaraModel):
    def __init__(
        self,
        images_input: str = None,
        input: str = None,
        media_id: str = None,
        media_type: str = None,
        msg_body: str = None,
        namespace: str = None,
        search_lib_name: str = None,
    ):
        # The information about the image set. This parameter is supported only in IP camera scenarios. The MediaType parameter must be set to video.
        self.images_input = images_input
        # The URL of the video, audio, or image file to be added to the library. Do not use temporary URLs, and ensure that the source file is accessible.
        # 
        # > Ensure that the file name is correct and the bucket is in the same region where the API is called. Otherwise, the file may not be found or the API call may fail.
        # > - OSS URL (recommended): oss://[bucket name]/[file path], such as oss://[example-bucket-****]/[object_path-****].
        # > - HTTP URL: a publicly downloadable URL, such as http://example-test-****.mp4.
        # 
        # This parameter is required.
        self.input = input
        # The ID of the media asset. The ID must be unique. If you do not specify this parameter, the system automatically generates an ID.
        self.media_id = media_id
        # The type of the media asset. Default value: video. Valid values:
        # - video: Video.
        # - image: Image.
        # - audio: Audio.
        self.media_type = media_type
        # The information about the media asset. The value is a JSON string. Supported fields:
        # - title: the title, of the String type.
        # - customFields: the custom fields, of the JSONObject type. This parameter cannot be modified. Supported sub-fields include intField1 of the Integer type, and strField1 and strField2 of the String type.
        self.msg_body = msg_body
        # The namespace.
        self.namespace = namespace
        # The name of the search library. You must call the CreateSearchLib operation to create the search library in advance.
        self.search_lib_name = search_lib_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.images_input is not None:
            result['ImagesInput'] = self.images_input

        if self.input is not None:
            result['Input'] = self.input

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.msg_body is not None:
            result['MsgBody'] = self.msg_body

        if self.namespace is not None:
            result['Namespace'] = self.namespace

        if self.search_lib_name is not None:
            result['SearchLibName'] = self.search_lib_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImagesInput') is not None:
            self.images_input = m.get('ImagesInput')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('MsgBody') is not None:
            self.msg_body = m.get('MsgBody')

        if m.get('Namespace') is not None:
            self.namespace = m.get('Namespace')

        if m.get('SearchLibName') is not None:
            self.search_lib_name = m.get('SearchLibName')

        return self

