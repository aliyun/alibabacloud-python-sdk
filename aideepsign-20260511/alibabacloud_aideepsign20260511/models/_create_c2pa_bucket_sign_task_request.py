# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateC2paBucketSignTaskRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        custom_assertions: str = None,
        software_agent: str = None,
        source_prefix: str = None,
        source_type: str = None,
    ):
        # The name of the OSS bucket. The name must be 3 to 63 characters in length. Before you call this operation, you must authorize the service-linked role AliyunServiceRoleForAIDeepSign to read the source files, and access and write the signing results and reports.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The region of the OSS bucket. The value can be up to 64 characters in length and must match the actual region of the bucket. Example: cn-hangzhou.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The optional list of custom assertions. Pass a JSON array character string. The original JSON text can be up to 4,096 UTF-8 bytes in length and contain up to 64 assertions. Each item must and can only contain label and data. data supports any JSON value. Objects and arrays can be nested up to 5 levels deep, and JSON integers must be within the signed 64-bit range. The assertions are written into the manifest of the signature file and can be read and authenticated for integrity by label. Each file in the same batch uses the same set of assertions. The content saved during creation continues to be used after the task is paused and resumed. For detailed formats, limits, and examples, refer to the supplementary description of request parameters.
        self.custom_assertions = custom_assertions
        # The optional name of the software that generates or processes the content. The value can be up to 128 characters in length. Example: Example Studio 1.0. This software information is written into the content credential of the signature file. Each file in the same batch uses the value saved when the task is created. The original value is retained after the task is paused and resumed.
        self.software_agent = software_agent
        # The prefix of the objects to be processed. The prefix can be up to 1,023 UTF-8 bytes in length and must be ai-deepsign/ or its subdirectory. If the trailing / is missing, the service automatically appends it, and the completed prefix must also meet the length limit. The service recursively processes non-directory objects under this prefix and supports .jpg, .jpeg, .png, .mp4, .flac, .m4a, .mp3, and .wav extensions, which are case-insensitive. Scanning the root directory of the bucket is not allowed, and the prefix cannot overlap with the output prefix ai-deepsign-signed/.
        # 
        # This parameter is required.
        self.source_prefix = source_prefix
        # The optional content source type. The value can be up to 128 characters in length. It supports 19 short names and their corresponding full HTTP URIs, which are case-sensitive. Examples: digitalCapture and trainedAlgorithmicMedia. The source declaration is written into the content credential of the signature file. Each file in the same batch uses the value saved when the task is created. If this parameter is left empty, no additional declaration is made. The service denies invalid values during the creation phase. For the complete enumeration and URIs, refer to the supplementary description of request parameters.
        self.source_type = source_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.custom_assertions is not None:
            result['CustomAssertions'] = self.custom_assertions

        if self.software_agent is not None:
            result['SoftwareAgent'] = self.software_agent

        if self.source_prefix is not None:
            result['SourcePrefix'] = self.source_prefix

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('CustomAssertions') is not None:
            self.custom_assertions = m.get('CustomAssertions')

        if m.get('SoftwareAgent') is not None:
            self.software_agent = m.get('SoftwareAgent')

        if m.get('SourcePrefix') is not None:
            self.source_prefix = m.get('SourcePrefix')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        return self

