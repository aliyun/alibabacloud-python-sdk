# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class PipelineOssSource(DaraModel):
    def __init__(
        self,
        format: str = None,
        format_options: Dict[str, Any] = None,
        region: str = None,
        role_arn: str = None,
        uri: str = None,
    ):
        # The OSS data format. LeRobot identifies the data version from meta/info.json and supports v2.1 in the initial release. MCAP imports exact objects or directories.
        self.format = format
        # Optional. If omitted or set to {}, the default configurations are used.
        # 
        # The following example shows the structure of mcap_mapping, where the key is the camera view and the value is the MCAP topic path.
        # 
        # ```json
        # {
        #   "formatOptions": {
        #     "mcap_mapping": {
        #       "video_camera_right": "/example/camera/right",
        #       "video_camera_left": "/example/camera/left",
        #       "video_camera_head": "/example/camera/head"
        #     }
        #   }
        # }
        # ```
        self.format_options = format_options
        # The region where the OSS bucket is located.
        self.region = region
        # The ARN of the RAM role used to access OSS. The role must belong to the current authenticated account and have the required OSS access permissions for the target data.
        self.role_arn = role_arn
        # The OSS URI in the format of oss://<bucket>/<path>. LeRobot accepts package directories or parent directories, and the batch scope includes direct candidate packages in the first batch of OSS list results. MCAP accepts exact object keys ending with .mcap or directories ending with /, where directories match only direct .mcap objects.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.format is not None:
            result['format'] = self.format

        if self.format_options is not None:
            result['formatOptions'] = self.format_options

        if self.region is not None:
            result['region'] = self.region

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.uri is not None:
            result['uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('format') is not None:
            self.format = m.get('format')

        if m.get('formatOptions') is not None:
            self.format_options = m.get('formatOptions')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('uri') is not None:
            self.uri = m.get('uri')

        return self

