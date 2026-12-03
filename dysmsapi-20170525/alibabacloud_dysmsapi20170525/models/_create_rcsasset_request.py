# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRCSAssetRequest(DaraModel):
    def __init__(
        self,
        asset_file_oss_key: str = None,
        asset_file_type: int = None,
        sign_name: str = None,
        thumbnail_file_oss_key: str = None,
    ):
        # The OSS key of the asset file. After you obtain the OSS configurations by calling the GetOSSInfoForUploadFile operation and upload the file directly to OSS, pass the returned ossKey value. This parameter is required and can be up to 512 characters in length.
        # 
        # For more information about how to upload a file to OSS and obtain the AssetFileOssKey, see [Upload files to OSS](https://www.alibabacloud.com/help/en/sms/upload-files-through-oss).
        # 
        # This parameter is required.
        self.asset_file_oss_key = asset_file_oss_key
        # The type of the asset file. This parameter is required. Valid values:
        # 
        # - **1**: Image. Supported formats include JPG, JPEG, PNG, BMP, and GIF. The maximum size is 20 MB.
        # - **2**: Audio. Supported formats include AMR, MP3, M4A, and AAC. The maximum size is 20 MB.
        # - **3**: Video. Supported formats include 3GP, MP4, and WEBM. The maximum size is 20 MB.
        # 
        # This parameter is required.
        self.asset_file_type = asset_file_type
        # The signature name. This parameter is required and can be up to 128 characters in length.
        # 
        # This parameter is required.
        self.sign_name = sign_name
        # The OSS key of the thumbnail file. This parameter is optional for images, but required for audio and video files. Supported formats include JPG, JPEG, PNG, and BMP. The maximum size is 64 KB. The value can be up to 512 characters in length.
        # 
        # This parameter is required.
        self.thumbnail_file_oss_key = thumbnail_file_oss_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_file_oss_key is not None:
            result['AssetFileOssKey'] = self.asset_file_oss_key

        if self.asset_file_type is not None:
            result['AssetFileType'] = self.asset_file_type

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.thumbnail_file_oss_key is not None:
            result['ThumbnailFileOssKey'] = self.thumbnail_file_oss_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetFileOssKey') is not None:
            self.asset_file_oss_key = m.get('AssetFileOssKey')

        if m.get('AssetFileType') is not None:
            self.asset_file_type = m.get('AssetFileType')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('ThumbnailFileOssKey') is not None:
            self.thumbnail_file_oss_key = m.get('ThumbnailFileOssKey')

        return self

