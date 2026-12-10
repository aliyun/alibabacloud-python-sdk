# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class ItemsEngineConfigsValue(DaraModel):
    def __init__(
        self,
        command_preview: str = None,
        direct_command: str = None,
        model_params: Dict[str, Any] = None,
    ):
        # The preview of the complete startup command generated for the current model based on the selected specification and inference engine. This is for display purposes only. DirectCommand is submitted only when the user explicitly overrides the command.
        self.command_preview = command_preview
        # The explicitly overridden model startup command. This parameter is empty if not configured.
        self.direct_command = direct_command
        # The default model parameters for the inference engine. The case of business keys and the value types of nested JSON are preserved.
        self.model_params = model_params

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command_preview is not None:
            result['CommandPreview'] = self.command_preview

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.model_params is not None:
            result['ModelParams'] = self.model_params

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CommandPreview') is not None:
            self.command_preview = m.get('CommandPreview')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('ModelParams') is not None:
            self.model_params = m.get('ModelParams')

        return self

