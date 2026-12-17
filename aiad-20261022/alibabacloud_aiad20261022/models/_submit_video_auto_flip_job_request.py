# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitVideoAutoFlipJobRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        media_id: str = None,
        output_height: int = None,
        output_width: int = None,
        user_data: str = None,
    ):
        # The client token for idempotent submission. Keep the same value for retries of the same logical request, and use a new value for a new request. Maximum of 128 characters.
        self.client_token = client_token
        # The media asset ID of the source video. The video must be accessible to the current caller and in the Normal state. The file size must be greater than 0 and not exceed the current media asset size limit of 5 GiB. URLs are not accepted. The value cannot be blank or contain control characters. The length is 1 to 128 characters.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The height of the output video in pixels. This parameter is required and must be a positive integer. No default value. This parameter is not limited to portrait orientation or a 9:16 aspect ratio. Minimum value: 1.
        # 
        # This parameter is required.
        self.output_height = output_height
        # The width of the output video in pixels. This parameter is required and must be a positive integer. No default value. Minimum value: 1.
        # 
        # This parameter is required.
        self.output_width = output_width
        # The custom data in the JSON object string format, which can be retrieved when you query the job. Omit NotifyAddress or leave it empty. Maximum of 8,192 characters.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.output_height is not None:
            result['OutputHeight'] = self.output_height

        if self.output_width is not None:
            result['OutputWidth'] = self.output_width

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('OutputHeight') is not None:
            self.output_height = m.get('OutputHeight')

        if m.get('OutputWidth') is not None:
            self.output_width = m.get('OutputWidth')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

