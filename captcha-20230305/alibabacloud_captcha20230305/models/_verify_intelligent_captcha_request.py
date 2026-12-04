# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class VerifyIntelligentCaptchaRequest(DaraModel):
    def __init__(
        self,
        captcha_verify_param: str = None,
        scene_id: str = None,
    ):
        # The verification parameter passed from the client.
        self.captcha_verify_param = captcha_verify_param
        # The scene ID.
        self.scene_id = scene_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.captcha_verify_param is not None:
            result['CaptchaVerifyParam'] = self.captcha_verify_param

        if self.scene_id is not None:
            result['SceneId'] = self.scene_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaptchaVerifyParam') is not None:
            self.captcha_verify_param = m.get('CaptchaVerifyParam')

        if m.get('SceneId') is not None:
            self.scene_id = m.get('SceneId')

        return self

