# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitVideoSuperResolutionJobRequest(DaraModel):
    def __init__(
        self,
        algo_type: str = None,
        client_token: str = None,
        media_id: str = None,
        strength: str = None,
        target_resolution: int = None,
        user_data: str = None,
    ):
        # The algorithm tier. This parameter is case-sensitive. If this parameter is not specified or is set to null, the default value is standard. Valid values: standard and pro.
        self.algo_type = algo_type
        # The idempotence token. The token can be up to 128 characters in length and cannot contain control characters. Reuse the original value for retries. Even if other parameters change, the same token returns the task ID of the first submission. Use a new value when creating a new task.
        self.client_token = client_token
        # The media asset ID of the source video. The video must be accessible to the current caller and in the Normal state. The file size must be greater than 0 and not exceed the current media asset size limit of 5 GiB. URLs are not accepted. The value cannot be empty or contain control characters. The length must be 1 to 128 characters.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The enhancement strength. This parameter applies only when AlgoType is set to pro. If this parameter is omitted or set to null, the default value is mid. If AlgoType is set to standard, you must omit this parameter or set it to null. Valid values: low, mid, and high.
        self.strength = strength
        # The pixel count for the short side of the output video. The long side is scaled proportionally. If this parameter is not specified or is set to null, the default value is 1080. Valid values: 720, 1080, and 1440.
        self.target_resolution = target_resolution
        # The custom data. Serialize a JSON object into a string with a maximum length of 8,192 characters. You can retrieve this value when querying the task. This operation does not support callbacks. Omit NotifyAddress.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algo_type is not None:
            result['AlgoType'] = self.algo_type

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.strength is not None:
            result['Strength'] = self.strength

        if self.target_resolution is not None:
            result['TargetResolution'] = self.target_resolution

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlgoType') is not None:
            self.algo_type = m.get('AlgoType')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('Strength') is not None:
            self.strength = m.get('Strength')

        if m.get('TargetResolution') is not None:
            self.target_resolution = m.get('TargetResolution')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

