# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateC2paSignTaskRequest(DaraModel):
    def __init__(
        self,
        allow_overwrite: bool = None,
        bucket_name: str = None,
        bucket_region_id: str = None,
        cawg_credential_id: str = None,
        custom_assertions: str = None,
        file_url: str = None,
        ingredient_file_url: str = None,
        object_key: str = None,
        software_agent: str = None,
        source_type: str = None,
        target_bucket_name: str = None,
        target_bucket_region: str = None,
        target_object_key: str = None,
    ):
        # Specifies whether to allow overwriting when the target object already exists. This parameter is optional. The default value is false, which means the creation is rejected if the target object already exists. Set this parameter to true to allow overwriting existing objects, which supports in-place signing where the target object key can be the same as the source.
        self.allow_overwrite = allow_overwrite
        # The name of the user\"s OSS bucket where the source file is located. This parameter, together with BucketRegionId and ObjectKey, forms the bucket source. Either this parameter or FileUrl is required.
        self.bucket_name = bucket_name
        # The region ID of the user\"s OSS bucket where the source file is located. This parameter, together with BucketName and ObjectKey, forms the bucket source. Either this parameter or FileUrl is required. Example: cn-hangzhou.
        self.bucket_region_id = bucket_region_id
        # The ID of the certificate credential that the current account is authorized to use. This parameter is optional. When this parameter is specified, CAWG identity signing is enabled. If this parameter is left empty, standard C2PA signing is used.
        self.cawg_credential_id = cawg_credential_id
        # The list of custom assertions. This parameter is optional. Pass a JSON array character string. The original JSON text can be up to 4,096 UTF-8 bytes in length and contain up to 64 assertions. Each item must and can only contain label and data. data supports any JSON value. Objects and arrays can be nested up to 5 levels deep. JSON integers must be within the signed 64-bit range. The assertions are written into the manifest of the signature file and can be read and authenticated for integrity by label. For detailed formats, limits, and examples, refer to the supplementary description of request parameters.
        self.custom_assertions = custom_assertions
        # The absolute HTTP or HTTPS URL of signature file to be signed. The URL can be up to 4,096 characters in length and cannot contain URL user info. The URL path must end with a .jpg, .jpeg, .png, .mp4, .flac, .m4a, .mp3, or .wav file name. Signature file extension is case-insensitive. The URL query is not used for file name identification. The source URL must be accessible by the service and directly return an HTTP 200 status code. Redirection is not supported. The size of a single file cannot exceed 800 MiB.
        self.file_url = file_url
        # The complete HTTP or HTTPS URL of the ingredient that the service can directly download. This parameter is optional. If this parameter is omitted, left empty, or if the ingredient download fails or exceeds the size limit, the signing continues as if no external ingredient was provided.
        self.ingredient_file_url = ingredient_file_url
        # The object key of the source file in the user\"s OSS bucket. This parameter, together with BucketRegionId and BucketName, forms the bucket source. Either this parameter or FileUrl is required.
        self.object_key = object_key
        # The name of the software that generated or processed the content. This parameter is optional. The value can be up to 128 characters in length, such as Example Studio 1.0. This software information is written into the content credentials of the signature file and is independent of SourceType and CustomAssertions.
        self.software_agent = software_agent
        # The content source type. This parameter is optional. The value can be up to 128 characters in length. It supports 19 short names and their corresponding complete HTTP URIs, and is case-sensitive. Examples include digitalCapture and trainedAlgorithmicMedia. The source declaration is written into the content credentials of the signature file. If this parameter is not specified, no additional source type is declared. The service denies invalid values during the creation phase. For the complete enumeration and URIs, refer to the supplementary description of request parameters.
        self.source_type = source_type
        # The name of the user\"s OSS bucket to which the signing result is written. This parameter is optional. If this parameter is empty, the result is written to an internal bucket of the service and returned through SignedFileUrl.
        self.target_bucket_name = target_bucket_name
        # The region ID of the target user\"s OSS bucket to which the signing result is written. This parameter is optional. If this parameter is empty, the source BucketRegionId is reused for same-region writes. For cross-region writes, this parameter must be explicitly specified.
        self.target_bucket_region = target_bucket_region
        # The complete object key of the signing artifact written to the user\"s bucket. This parameter is optional and must be provided together with TargetBucketName. It must start with ai-deepsign-signed/ and be a complete object name with an extension, not a directory prefix. The server does not append the _signed suffix or a trailing slash.
        self.target_object_key = target_object_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_overwrite is not None:
            result['AllowOverwrite'] = self.allow_overwrite

        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.cawg_credential_id is not None:
            result['CawgCredentialId'] = self.cawg_credential_id

        if self.custom_assertions is not None:
            result['CustomAssertions'] = self.custom_assertions

        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.ingredient_file_url is not None:
            result['IngredientFileUrl'] = self.ingredient_file_url

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowOverwrite') is not None:
            self.allow_overwrite = m.get('AllowOverwrite')

        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('CawgCredentialId') is not None:
            self.cawg_credential_id = m.get('CawgCredentialId')

        if m.get('CustomAssertions') is not None:
            self.custom_assertions = m.get('CustomAssertions')

        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('IngredientFileUrl') is not None:
            self.ingredient_file_url = m.get('IngredientFileUrl')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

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

        return self

