# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddTemplateRequest(DaraModel):
    def __init__(
        self,
        audio: str = None,
        container: str = None,
        mux_config: str = None,
        name: str = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        trans_config: str = None,
        video: str = None,
    ):
        # The audio stream configurations. The value is a JSON object. For more information, see [Audio details](https://help.aliyun.com/document_detail/29253.html).
        # 
        # > If you do not configure the Audio parameter, the transcoded output does not include the audio stream. To retain the audio stream, you must configure this parameter.
        self.audio = audio
        # The container. The value is a JSON object that contains the Format parameter, which specifies the container format. If you do not configure the Container parameter, the default output format is MP4. To use other formats, you must configure this parameter. For more information, see [Container details](https://help.aliyun.com/document_detail/29253.html).
        # 
        # - Default value: MP4.
        # 
        # - Video transcoding supports FLV, MP4, HLS (M3U8+TS), and MPEG-DASH (MPD+fMP4).
        # 
        # > If the container format is FLV, the video codec cannot be set to H.265.
        # 
        # - Audio transcoding supports MP3, MP4, OGG, FLAC, and M4A.
        # 
        # - Images support GIF and WebP.
        # 
        # > If the container format is GIF, the video codec can only be set to GIF. If the container format is WebP, the video codec can only be set to WebP.
        self.container = container
        # The segment configurations. The value is a JSON object. For more information, see [MuxConfig details](https://help.aliyun.com/document_detail/29253.html). If you do not configure the MuxConfig parameter, the transcoded output is not segmented. To segment the output, you must configure this parameter.
        self.mux_config = mux_config
        # The name of the template. The maximum length is 128 bytes.
        # 
        # This parameter is required.
        self.name = name
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The general transcoding configurations. The value is a JSON object. For more information, see [TransConfig details](https://help.aliyun.com/document_detail/29253.html). If you do not configure the TransConfig parameter, all transcoding configurations use default values. If the default values do not meet your transcoding requirements, you must configure this parameter as needed.
        self.trans_config = trans_config
        # The video stream configurations. The value is a JSON object. For more information, see [Video details](https://help.aliyun.com/document_detail/29253.html).
        # 
        # > If you do not configure the Video parameter, the transcoded output does not include the video stream. To retain the video stream, you must configure this parameter.
        self.video = video

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio is not None:
            result['Audio'] = self.audio

        if self.container is not None:
            result['Container'] = self.container

        if self.mux_config is not None:
            result['MuxConfig'] = self.mux_config

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.trans_config is not None:
            result['TransConfig'] = self.trans_config

        if self.video is not None:
            result['Video'] = self.video

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Audio') is not None:
            self.audio = m.get('Audio')

        if m.get('Container') is not None:
            self.container = m.get('Container')

        if m.get('MuxConfig') is not None:
            self.mux_config = m.get('MuxConfig')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('TransConfig') is not None:
            self.trans_config = m.get('TransConfig')

        if m.get('Video') is not None:
            self.video = m.get('Video')

        return self

