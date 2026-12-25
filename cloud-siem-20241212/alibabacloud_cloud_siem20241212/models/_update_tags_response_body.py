# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cloud_siem20241212 import models as main_models
from darabonba.model import DaraModel

class UpdateTagsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        tag: main_models.UpdateTagsResponseBodyTag = None,
    ):
        # The reserved field for the number of entries per page. Pagination is not required for updating tags, so this field may be empty.
        self.max_results = max_results
        # The reserved token for the next page. Pagination is not required for updating tags, so this field may be empty.
        self.next_token = next_token
        # The unique identifier of the request, which can be used for troubleshooting.
        self.request_id = request_id
        # The response object for the tag update. The current API operation does not return the updated tag list. Use ListTags to query the tags.
        self.tag = tag

    def validate(self):
        if self.tag:
            self.tag.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.tag is not None:
            result['Tag'] = self.tag.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Tag') is not None:
            temp_model = main_models.UpdateTagsResponseBodyTag()
            self.tag = temp_model.from_map(m.get('Tag'))

        return self

class UpdateTagsResponseBodyTag(DaraModel):
    def __init__(
        self,
        tag: str = None,
    ):
        # The reserved field for the tag name. This field may be empty if the current update is successful.
        self.tag = tag

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag is not None:
            result['Tag'] = self.tag

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        return self

