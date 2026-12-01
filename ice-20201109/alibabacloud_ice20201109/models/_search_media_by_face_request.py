# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SearchMediaByFaceRequest(DaraModel):
    def __init__(
        self,
        custom_filters: str = None,
        entity_id: str = None,
        face_search_token: str = None,
        media_type: str = None,
        namespace: str = None,
        page_no: int = None,
        page_size: int = None,
        person_image_url: str = None,
        search_lib_name: str = None,
        utc_create: str = None,
    ):
        # The custom filters. The value is a JSON string. Supported fields include the integer field intField1 and the string fields strField1 and strField2. You can select at most one match type for the same field. Filters for different fields are combined by using the AND operator.
        # - Exact match, such as {"intField1":12,"strField1":"abc"}.
        # - Multi-value match, such as {"intField1":[12,13],"strField1":["abc","cd"]}.
        # - Range match, such as {"intField1":{"gte":12,"lte":13}}.
        self.custom_filters = custom_filters
        # The entity ID.
        self.entity_id = entity_id
        # This parameter is used to determine whether the paginated results are returned under the same search conditions. It is used in conjunction with the FaceSearchToken parameter in the [exact search operation](https://help.aliyun.com/document_detail/612891.html).
        # 
        # This parameter is required.
        self.face_search_token = face_search_token
        # The media asset type. Valid values:
        # - image: Image.
        # - video: Video.
        self.media_type = media_type
        # The namespace.
        self.namespace = namespace
        # The current page number. Default value: 1.
        self.page_no = page_no
        # The number of entries to return on each page. Default value: 10. Maximum value: 50.
        self.page_size = page_size
        # The URL of the face image.
        # 
        # This parameter is required.
        self.person_image_url = person_image_url
        # The name of the search library.
        self.search_lib_name = search_lib_name
        # The creation time. The value is a timestamp in milliseconds. gte indicates greater than or equal to, and lte indicates less than or equal to.
        # - Range match, such as {"gte":1761205662998,"lte":1771205662998}.
        self.utc_create = utc_create

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_filters is not None:
            result['CustomFilters'] = self.custom_filters

        if self.entity_id is not None:
            result['EntityId'] = self.entity_id

        if self.face_search_token is not None:
            result['FaceSearchToken'] = self.face_search_token

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.namespace is not None:
            result['Namespace'] = self.namespace

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.person_image_url is not None:
            result['PersonImageUrl'] = self.person_image_url

        if self.search_lib_name is not None:
            result['SearchLibName'] = self.search_lib_name

        if self.utc_create is not None:
            result['UtcCreate'] = self.utc_create

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomFilters') is not None:
            self.custom_filters = m.get('CustomFilters')

        if m.get('EntityId') is not None:
            self.entity_id = m.get('EntityId')

        if m.get('FaceSearchToken') is not None:
            self.face_search_token = m.get('FaceSearchToken')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Namespace') is not None:
            self.namespace = m.get('Namespace')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PersonImageUrl') is not None:
            self.person_image_url = m.get('PersonImageUrl')

        if m.get('SearchLibName') is not None:
            self.search_lib_name = m.get('SearchLibName')

        if m.get('UtcCreate') is not None:
            self.utc_create = m.get('UtcCreate')

        return self

