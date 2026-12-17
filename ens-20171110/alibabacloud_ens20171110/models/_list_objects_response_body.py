# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ens20171110 import models as main_models
from darabonba.model import DaraModel

class ListObjectsResponseBody(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        common_prefixes: List[str] = None,
        contents: List[main_models.ListObjectsResponseBodyContents] = None,
        continuation_token: str = None,
        delimiter: str = None,
        encoding_type: str = None,
        is_truncated: bool = None,
        key_count: int = None,
        marker: str = None,
        max_keys: int = None,
        next_continuation_token: str = None,
        next_marker: str = None,
        prefix: str = None,
        request_id: str = None,
    ):
        # The name of the bucket.
        self.bucket_name = bucket_name
        # The common prefixes. If the Delimiter parameter is specified in the request, the response contains the CommonPrefixes element. This element indicates a collection of object names that share the same prefix up to the delimiter.
        self.common_prefixes = common_prefixes
        # The list of object metadata.
        self.contents = contents
        # The continuation token used for the current listing operation.
        self.continuation_token = continuation_token
        # The character used to group object names.
        self.delimiter = delimiter
        # The encoding type used in the response.
        self.encoding_type = encoding_type
        # Indicates whether the listing is truncated.
        # 
        # - **false**: The listing is not truncated.
        # 
        # - **true**: The listing is truncated.
        self.is_truncated = is_truncated
        # The number of keys returned in the current request.
        self.key_count = key_count
        # The starting point for the current listing.
        self.marker = marker
        # The maximum number of objects to list.
        self.max_keys = max_keys
        # The continuation token for the next listing.
        self.next_continuation_token = next_continuation_token
        # The starting point for the next listing.
        self.next_marker = next_marker
        # The prefix of the current query result.
        self.prefix = prefix
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.contents:
            for v1 in self.contents:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.common_prefixes is not None:
            result['CommonPrefixes'] = self.common_prefixes

        result['Contents'] = []
        if self.contents is not None:
            for k1 in self.contents:
                result['Contents'].append(k1.to_map() if k1 else None)

        if self.continuation_token is not None:
            result['ContinuationToken'] = self.continuation_token

        if self.delimiter is not None:
            result['Delimiter'] = self.delimiter

        if self.encoding_type is not None:
            result['EncodingType'] = self.encoding_type

        if self.is_truncated is not None:
            result['IsTruncated'] = self.is_truncated

        if self.key_count is not None:
            result['KeyCount'] = self.key_count

        if self.marker is not None:
            result['Marker'] = self.marker

        if self.max_keys is not None:
            result['MaxKeys'] = self.max_keys

        if self.next_continuation_token is not None:
            result['NextContinuationToken'] = self.next_continuation_token

        if self.next_marker is not None:
            result['NextMarker'] = self.next_marker

        if self.prefix is not None:
            result['Prefix'] = self.prefix

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('CommonPrefixes') is not None:
            self.common_prefixes = m.get('CommonPrefixes')

        self.contents = []
        if m.get('Contents') is not None:
            for k1 in m.get('Contents'):
                temp_model = main_models.ListObjectsResponseBodyContents()
                self.contents.append(temp_model.from_map(k1))

        if m.get('ContinuationToken') is not None:
            self.continuation_token = m.get('ContinuationToken')

        if m.get('Delimiter') is not None:
            self.delimiter = m.get('Delimiter')

        if m.get('EncodingType') is not None:
            self.encoding_type = m.get('EncodingType')

        if m.get('IsTruncated') is not None:
            self.is_truncated = m.get('IsTruncated')

        if m.get('KeyCount') is not None:
            self.key_count = m.get('KeyCount')

        if m.get('Marker') is not None:
            self.marker = m.get('Marker')

        if m.get('MaxKeys') is not None:
            self.max_keys = m.get('MaxKeys')

        if m.get('NextContinuationToken') is not None:
            self.next_continuation_token = m.get('NextContinuationToken')

        if m.get('NextMarker') is not None:
            self.next_marker = m.get('NextMarker')

        if m.get('Prefix') is not None:
            self.prefix = m.get('Prefix')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListObjectsResponseBodyContents(DaraModel):
    def __init__(
        self,
        etag: str = None,
        key: str = None,
        last_modified: str = None,
        size: int = None,
    ):
        # The ETag that is generated when the object is created to identify the object content.
        # 
        # - For an object created by a PutObject request, the ETag value is the MD5 hash of the object content.
        # 
        # - For an object created by other methods, the ETag value is the UUID of the object content.
        # 
        # - You can use the ETag value to check whether the object content has changed. Do not use the ETag value as the MD5 hash to verify data integrity.
        self.etag = etag
        # The name of the object.
        self.key = key
        # The time when the object was last modified.
        self.last_modified = last_modified
        # The size of the object in bytes.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.etag is not None:
            result['ETag'] = self.etag

        if self.key is not None:
            result['Key'] = self.key

        if self.last_modified is not None:
            result['LastModified'] = self.last_modified

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ETag') is not None:
            self.etag = m.get('ETag')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('LastModified') is not None:
            self.last_modified = m.get('LastModified')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

