# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetResourceInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetResourceInfoResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The metadata of the resource.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code returned for an error response. The example indicates a parameter validation failure.
        self.http_code = http_code
        # The ID of the request. You can use the request ID to query request logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetResourceInfoResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetResourceInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        comment: str = None,
        content_md5: str = None,
        creation_time: int = None,
        display_name: str = None,
        last_modified_time: int = None,
        last_updator: str = None,
        name: str = None,
        owner: str = None,
        schema: str = None,
        size: int = None,
        type: str = None,
    ):
        # The comment of the resource.
        self.comment = comment
        # The MD5 digest of the file resource content.
        self.content_md5 = content_md5
        # The time when the resource was created. The value is a UNIX timestamp in milliseconds.
        self.creation_time = creation_time
        # The display name, which consists of the project name, schema name, and resource name.
        self.display_name = display_name
        # The time when the resource was last modified. The value is a UNIX timestamp in milliseconds.
        self.last_modified_time = last_modified_time
        # The account identifier of the user who last updated the resource.
        self.last_updator = last_updator
        # The name of the resource.
        self.name = name
        # The account identifier of the object owner.
        self.owner = owner
        # The name of the schema.
        self.schema = schema
        # The size of the resource, in bytes.
        self.size = size
        # The resource type. The example indicates a JAR resource.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['comment'] = self.comment

        if self.content_md5 is not None:
            result['contentMD5'] = self.content_md5

        if self.creation_time is not None:
            result['creationTime'] = self.creation_time

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time

        if self.last_updator is not None:
            result['lastUpdator'] = self.last_updator

        if self.name is not None:
            result['name'] = self.name

        if self.owner is not None:
            result['owner'] = self.owner

        if self.schema is not None:
            result['schema'] = self.schema

        if self.size is not None:
            result['size'] = self.size

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('contentMD5') is not None:
            self.content_md5 = m.get('contentMD5')

        if m.get('creationTime') is not None:
            self.creation_time = m.get('creationTime')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')

        if m.get('lastUpdator') is not None:
            self.last_updator = m.get('lastUpdator')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

