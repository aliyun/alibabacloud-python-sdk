# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListImagesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListImagesResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of images and cursor pagination information.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier for the API request. Provide this identifier when troubleshooting issues.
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
            temp_model = main_models.ListImagesResponseBodyData()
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

class ListImagesResponseBodyData(DaraModel):
    def __init__(
        self,
        data_list: List[main_models.ListImagesResponseBodyDataDataList] = None,
        marker: str = None,
        max_item: int = None,
    ):
        # The list of images that meet the query conditions.
        self.data_list = data_list
        # The pagination cursor for the next page.
        self.marker = marker
        # The maximum number of entries to return in this query.
        self.max_item = max_item

    def validate(self):
        if self.data_list:
            for v1 in self.data_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['dataList'] = []
        if self.data_list is not None:
            for k1 in self.data_list:
                result['dataList'].append(k1.to_map() if k1 else None)

        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_list = []
        if m.get('dataList') is not None:
            for k1 in m.get('dataList'):
                temp_model = main_models.ListImagesResponseBodyDataDataList()
                self.data_list.append(temp_model.from_map(k1))

        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        return self

class ListImagesResponseBodyDataDataList(DaraModel):
    def __init__(
        self,
        comment: str = None,
        create_time: int = None,
        label: str = None,
        name: str = None,
        repository: str = None,
        size: str = None,
        status: str = None,
        version: str = None,
    ):
        # The image description.
        self.comment = comment
        # The creation time of the custom image. The value is a UNIX timestamp in seconds. This field is omitted for built-in images.
        self.create_time = create_time
        # The label of the built-in image. This field is omitted for custom images.
        self.label = label
        # The name of the image.
        self.name = name
        # The source address of the custom image in Container Registry. The address includes the namespace, repository, and version tag.
        self.repository = repository
        # The size of the custom image. The value is a string that contains the numeric value and unit. This field is omitted for built-in images.
        self.size = size
        # The status of the custom image. Valid values: INITIALIZING (initializing), SUCCESS (normal), FAILED (failed), and DELETING (deleting). This field is omitted for built-in images.
        self.status = status
        # The version of the built-in image. For custom images, you can view the tag from the image source address.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['comment'] = self.comment

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.label is not None:
            result['label'] = self.label

        if self.name is not None:
            result['name'] = self.name

        if self.repository is not None:
            result['repository'] = self.repository

        if self.size is not None:
            result['size'] = self.size

        if self.status is not None:
            result['status'] = self.status

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('repository') is not None:
            self.repository = m.get('repository')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

