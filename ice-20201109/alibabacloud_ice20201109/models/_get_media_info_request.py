# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMediaInfoRequest(DaraModel):
    def __init__(
        self,
        auth_timeout: int = None,
        input_url: str = None,
        media_id: str = None,
        output_type: str = None,
        return_detailed_info: str = None,
    ):
        # The expiration time of the returned file signature, in seconds.
        self.auth_timeout = auth_timeout
        # The URL of the media asset to be queried in the corresponding system. The media asset must be registered in the IMS content library and attached to an IMS media ID before use.
        # 
        # - OSS URLs: Two formats are supported:
        # 
        # http(s)://example-bucket.oss-cn-shanghai.aliyuncs.com/example.mp4 or
        # 
        # oss://example-bucket/example.mp4. In this format, the default OSS region is the same as the service registration area.
        self.input_url = input_url
        # The IMS media asset ID. If this parameter is empty, InputURL must be specified.
        self.media_id = media_id
        # The type of the media asset file URL returned in the response. Valid values:
        # 
        # - oss: Returns an OSS URL. This is the default value.
        # 
        # - cdn: Returns a CDN URL. A CDN URL is returned only when the media asset is imported from ApsaraVideo VOD and an accelerated domain name is configured in ApsaraVideo VOD.
        self.output_type = output_type
        # Specifies whether to return detailed information for the corresponding media asset fields. Supported fields:
        # 
        # AiRoughData.StandardSmartTagJob: Specifies whether to return detailed tagging results if the media asset has been submitted for tag analysis.
        # 
        # - Default value: false. The task result is returned as a URL.
        # 
        # - true: The task result is returned as text.
        self.return_detailed_info = return_detailed_info

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_timeout is not None:
            result['AuthTimeout'] = self.auth_timeout

        if self.input_url is not None:
            result['InputURL'] = self.input_url

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.output_type is not None:
            result['OutputType'] = self.output_type

        if self.return_detailed_info is not None:
            result['ReturnDetailedInfo'] = self.return_detailed_info

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthTimeout') is not None:
            self.auth_timeout = m.get('AuthTimeout')

        if m.get('InputURL') is not None:
            self.input_url = m.get('InputURL')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('OutputType') is not None:
            self.output_type = m.get('OutputType')

        if m.get('ReturnDetailedInfo') is not None:
            self.return_detailed_info = m.get('ReturnDetailedInfo')

        return self

