# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListObjectsRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        continuation_token: str = None,
        encoding_type: str = None,
        marker: str = None,
        max_keys: int = None,
        prefix: str = None,
        start_after: str = None,
    ):
        # The name of the bucket.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The continuation token used for listing objects. If the maximum number of objects to return is reached and the listing is not complete, the response includes NextContinuationToken as the continuation token for the next listing.
        self.continuation_token = continuation_token
        # The encoding type of object names in the response. Only URL encoding is supported.
        self.encoding_type = encoding_type
        # The starting point for listing objects. Objects are returned in alphabetical order starting from the marker. The marker is used to paginate results. The length of this parameter must be less than 1,024 bytes. If the marker does not exist in the list during a conditional query, the listing starts from the next object in alphabetical order after the marker.
        self.marker = marker
        # The maximum number of objects to list. Valid values: 0 to 1000. Default value: 100.
        self.max_keys = max_keys
        # The prefix that returned objects must match. When you query objects by prefix, the returned object names still include the prefix. The length of this parameter must be less than 1,000 bytes.
        self.prefix = prefix
        # The starting point for listing objects. Objects are returned in alphabetical order starting from the specified start-after value. The start-after value is used to paginate results. The length of this parameter must be less than 1,000 bytes. If the start-after value does not exist in the list during a conditional query, the listing starts from the next object in alphabetical order after the start-after value.
        self.start_after = start_after

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.continuation_token is not None:
            result['ContinuationToken'] = self.continuation_token

        if self.encoding_type is not None:
            result['EncodingType'] = self.encoding_type

        if self.marker is not None:
            result['Marker'] = self.marker

        if self.max_keys is not None:
            result['MaxKeys'] = self.max_keys

        if self.prefix is not None:
            result['Prefix'] = self.prefix

        if self.start_after is not None:
            result['StartAfter'] = self.start_after

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('ContinuationToken') is not None:
            self.continuation_token = m.get('ContinuationToken')

        if m.get('EncodingType') is not None:
            self.encoding_type = m.get('EncodingType')

        if m.get('Marker') is not None:
            self.marker = m.get('Marker')

        if m.get('MaxKeys') is not None:
            self.max_keys = m.get('MaxKeys')

        if m.get('Prefix') is not None:
            self.prefix = m.get('Prefix')

        if m.get('StartAfter') is not None:
            self.start_after = m.get('StartAfter')

        return self

