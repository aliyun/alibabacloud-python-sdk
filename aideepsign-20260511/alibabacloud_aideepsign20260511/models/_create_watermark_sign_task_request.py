# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateWatermarkSignTaskRequest(DaraModel):
    def __init__(
        self,
        allow_overwrite: bool = None,
        client_token: str = None,
        custom_assertions: str = None,
        file_type: str = None,
        file_url: str = None,
        ingredient_file_url: str = None,
        level: str = None,
        reserved: str = None,
        software_agent: str = None,
        source_type: str = None,
        target_bucket_name: str = None,
        target_bucket_region: str = None,
        target_object_key: str = None,
        watermark_content: str = None,
    ):
        # Optional. Specifies whether to allow overwriting when the target object already exists. Default value: false. If set to false, the creation is rejected when the target object exists. If set to true, existing objects can be overwritten, which supports in-place signing where the target object key can be the same as the source.
        self.allow_overwrite = allow_overwrite
        # The idempotency parameter.
        self.client_token = client_token
        # Optional. The custom C2PA assertions in the JSON array string format. You can specify up to 64 assertions, and each assertion cannot exceed 4,096 bytes.
        self.custom_assertions = custom_assertions
        # The file type. Valid values:
        # - image: Image.
        # - video: Video.
        # - audio: Audio.
        # 
        # This parameter is required.
        self.file_type = file_type
        # The URL of the file to be processed. The file can be an image, video, or audio file. Only HTTP and HTTPS protocols are supported. The source file extension is validated based on the intersection of C2PA signing capabilities and watermark level capabilities. For images, only .jpg, .jpeg, and .png are supported. For videos, only .mp4 is supported, with a duration of up to 10 minutes and a size of up to 100 MB. For audio, only .flac, .m4a, .mp3, and .wav are supported.
        self.file_url = file_url
        # Optional. The complete HTTP or HTTPS URL of the external C2PA ingredient that the service can directly download. If this parameter is omitted, left empty, or if the ingredient download fails or exceeds the size limit, the signing process continues without the external ingredient.
        self.ingredient_file_url = ingredient_file_url
        # The watermark embedding strength. Valid values: 0 to 3. Default value: 2. A higher strength indicates better robustness but lower visual quality.
        # 
        # This parameter is required.
        self.level = level
        # The extended parameters in the "key:value" string format. Supported keys:
        # 
        # * embed_frame_step (integer ≥ 1): The frame sampling interval. A value of N indicates that a watermark is embedded in one out of every N frames. Default value: 1, which means watermarks are embedded in all frames.
        # 
        # Precautions:
        # 
        # 1. embed_frame_step is valid only for videos. If it is passed for non-video files, an InvalidParam error is returned.
        # 2. Unknown keys are ignored. If the key-value format is invalid, an InvalidParam error is returned. This parameter is not required for extraction.
        self.reserved = reserved
        # Optional. The name of the software that generated the content, used for C2PA tracing.
        self.software_agent = software_agent
        # Optional. The content source type for C2PA tracing. Maximum length: 128 characters. It supports 19 short names and their corresponding complete HTTP URIs, and is case-sensitive. Examples: digitalCapture and trainedAlgorithmicMedia. The source declaration is written into the content credentials of the signature file. If this parameter is not specified, no additional declaration is made. The service will deny invalid values during the creation phase. For the complete enumeration and URIs, refer to the supplementary description of request parameters.
        self.source_type = source_type
        # Optional. The name of the user\"s OSS bucket to which the signing result is written. If this parameter is left empty, the result is written to an internal bucket of the service and returned through SignedFileUrl.
        self.target_bucket_name = target_bucket_name
        # The region ID of the user\"s OSS bucket. This parameter is required when TargetBucketName is not empty. Example: cn-hangzhou.
        self.target_bucket_region = target_bucket_region
        # Optional. The complete object key of the signing result written to the user\"s bucket. This parameter must be provided together with TargetBucketName. It must start with ai-deepsign-signed/ and be a complete object name with an extension, not a directory prefix. The server does not append the _signed suffix or a trailing slash.
        self.target_object_key = target_object_key
        # The watermark content.
        # 
        # This parameter is required.
        self.watermark_content = watermark_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_overwrite is not None:
            result['AllowOverwrite'] = self.allow_overwrite

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.custom_assertions is not None:
            result['CustomAssertions'] = self.custom_assertions

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.ingredient_file_url is not None:
            result['IngredientFileUrl'] = self.ingredient_file_url

        if self.level is not None:
            result['Level'] = self.level

        if self.reserved is not None:
            result['Reserved'] = self.reserved

        if self.software_agent is not None:
            result['SoftwareAgent'] = self.software_agent

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.target_bucket_name is not None:
            result['TargetBucketName'] = self.target_bucket_name

        if self.target_bucket_region is not None:
            result['TargetBucketRegion'] = self.target_bucket_region

        if self.target_object_key is not None:
            result['TargetObjectKey'] = self.target_object_key

        if self.watermark_content is not None:
            result['WatermarkContent'] = self.watermark_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowOverwrite') is not None:
            self.allow_overwrite = m.get('AllowOverwrite')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CustomAssertions') is not None:
            self.custom_assertions = m.get('CustomAssertions')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('IngredientFileUrl') is not None:
            self.ingredient_file_url = m.get('IngredientFileUrl')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Reserved') is not None:
            self.reserved = m.get('Reserved')

        if m.get('SoftwareAgent') is not None:
            self.software_agent = m.get('SoftwareAgent')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('TargetBucketName') is not None:
            self.target_bucket_name = m.get('TargetBucketName')

        if m.get('TargetBucketRegion') is not None:
            self.target_bucket_region = m.get('TargetBucketRegion')

        if m.get('TargetObjectKey') is not None:
            self.target_object_key = m.get('TargetObjectKey')

        if m.get('WatermarkContent') is not None:
            self.watermark_content = m.get('WatermarkContent')

        return self

