# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class CreateDecodeBlindWatermarkTaskRequest(DaraModel):
    def __init__(
        self,
        image_quality: int = None,
        model: str = None,
        notification: main_models.Notification = None,
        original_image_uri: str = None,
        project_name: str = None,
        source_uri: str = None,
        strength_level: str = None,
        target_uri: str = None,
        user_data: str = None,
        watermark_type: str = None,
    ):
        # A parameter from the legacy DecodeBlindWatermark operation. The quality of the output image. Valid values: 70 to 100. Default value: 90.
        # 
        # A higher quality value results in a larger image size and better watermark extraction quality.
        self.image_quality = image_quality
        # A parameter from the legacy DecodeBlindWatermark operation. The watermark algorithm model. Valid values: FFT, FFT_FULL, DWT, and DWT_IBG. Default value: FFT.
        # 
        # If this parameter is left empty, the new version is used. Otherwise, the legacy version is used.
        self.model = model
        # The message notification configuration. For more information, click Notification. For the format of asynchronous notification messages, see [Asynchronous notification message format](https://help.aliyun.com/document_detail/2743997.html).
        self.notification = notification
        # A parameter from the legacy DecodeBlindWatermark operation. The OSS URI of the image before the blind watermark is added.
        # 
        # You do not need to set this parameter when the Model parameter is set to DWT or DWT_IBG.
        # 
        # The OSS URL format is `oss://<bucket>/<object>`, where `<bucket>` is the name of the OSS bucket that resides in the same region as the current project, and `<object>` is the full path of the file including the file name extension.
        self.original_image_uri = original_image_uri
        # The name of the project. For more information, see [Create a project](https://help.aliyun.com/document_detail/478153.html).
        # >Notice: The project name must be the same as the one used when adding the blind watermark ([EncodeBlindWatermark](https://help.aliyun.com/document_detail/2743655.html)). Otherwise, the extraction fails.
        # 
        # This parameter is required.
        self.project_name = project_name
        # The OSS URL of the image.
        # 
        # The OSS URL format is `oss://<bucket>/<object>`, where `<bucket>` is the name of the OSS bucket that resides in the same region as the current project, and `<object>` is the full path of the file including the file name extension.
        # 
        # This parameter is required.
        self.source_uri = source_uri
        # The extraction level of the watermark, which controls the extraction precision. A higher level increases the processing time but improves the extraction quality. Valid values:
        # - low
        # - medium
        # - high
        self.strength_level = strength_level
        # A parameter from the legacy DecodeBlindWatermark operation. The OSS URI where the image is saved after the blind watermark is extracted.
        # 
        # The OSS URL format is `oss://<bucket>/<object>`, where `<bucket>` is the name of the OSS bucket that resides in the same region as the current project, and `<object>` is the full path of the file including the file name extension.
        self.target_uri = target_uri
        # The user-defined data. This data is returned in asynchronous message notifications to help you associate and process the notifications in your system. The maximum length is 2,048 bytes.
        self.user_data = user_data
        # The type of the embedded watermark. Valid values:
        # - text
        # 
        # Image watermarks are not supported. Therefore, you can only set this parameter to text.
        self.watermark_type = watermark_type

    def validate(self):
        if self.notification:
            self.notification.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_quality is not None:
            result['ImageQuality'] = self.image_quality

        if self.model is not None:
            result['Model'] = self.model

        if self.notification is not None:
            result['Notification'] = self.notification.to_map()

        if self.original_image_uri is not None:
            result['OriginalImageURI'] = self.original_image_uri

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.source_uri is not None:
            result['SourceURI'] = self.source_uri

        if self.strength_level is not None:
            result['StrengthLevel'] = self.strength_level

        if self.target_uri is not None:
            result['TargetURI'] = self.target_uri

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.watermark_type is not None:
            result['WatermarkType'] = self.watermark_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageQuality') is not None:
            self.image_quality = m.get('ImageQuality')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Notification') is not None:
            temp_model = main_models.Notification()
            self.notification = temp_model.from_map(m.get('Notification'))

        if m.get('OriginalImageURI') is not None:
            self.original_image_uri = m.get('OriginalImageURI')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('SourceURI') is not None:
            self.source_uri = m.get('SourceURI')

        if m.get('StrengthLevel') is not None:
            self.strength_level = m.get('StrengthLevel')

        if m.get('TargetURI') is not None:
            self.target_uri = m.get('TargetURI')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('WatermarkType') is not None:
            self.watermark_type = m.get('WatermarkType')

        return self

