# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeEvalDetailView(DaraModel):
    def __init__(
        self,
        command: str = None,
        detail_id: int = None,
        envs: Dict[str, str] = None,
        image: str = None,
        is_default_detail: bool = None,
        model: str = None,
        params_json: Dict[str, Any] = None,
        renderer: str = None,
        resource: main_models.RecipeResourceView = None,
        runtime_minutes: int = None,
    ):
        # The startup command for evaluation.
        self.command = command
        # The ID of the evaluation child table row, which always represents a specifically parsed row.
        self.detail_id = detail_id
        # The template environment variables of the evaluation child table. The data type is map<string,string>. The values are fully returned without masking. Therefore, do not store credentials in the template. Jobs with Mode=Eval use the values from this child table, which are independent of the training child table.
        self.envs = envs
        # The evaluation image with a fixed digest.
        self.image = image
        # Specifies whether the child table is explicitly published by the platform as a shared default evaluation child table. The parsing process first queries the default of the current workspace, and then falls back to the public default officially preset and published. A value of false indicates a private detail. Details in other empty workspaces are not automatically used as the public default. Inheritance still requires Resource Access Management (RAM) permissions for the current workspace.
        self.is_default_detail = is_default_detail
        # The name of the model to which the child table belongs.
        self.model = model
        # The default parameter layer of the framework, which returns the original JSON object.
        self.params_json = params_json
        # The configuration renderer. Valid value: hydra.
        self.renderer = renderer
        # The parsed evaluation resource pool.
        self.resource = resource
        # The estimated runtime in minutes. A value of 0 indicates that the template does not specify a limit, and no upper limit is set for the job runtime.
        self.runtime_minutes = runtime_minutes

    def validate(self):
        if self.resource:
            self.resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command

        if self.detail_id is not None:
            result['DetailId'] = self.detail_id

        if self.envs is not None:
            result['Envs'] = self.envs

        if self.image is not None:
            result['Image'] = self.image

        if self.is_default_detail is not None:
            result['IsDefaultDetail'] = self.is_default_detail

        if self.model is not None:
            result['Model'] = self.model

        if self.params_json is not None:
            result['ParamsJson'] = self.params_json

        if self.renderer is not None:
            result['Renderer'] = self.renderer

        if self.resource is not None:
            result['Resource'] = self.resource.to_map()

        if self.runtime_minutes is not None:
            result['RuntimeMinutes'] = self.runtime_minutes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('DetailId') is not None:
            self.detail_id = m.get('DetailId')

        if m.get('Envs') is not None:
            self.envs = m.get('Envs')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('IsDefaultDetail') is not None:
            self.is_default_detail = m.get('IsDefaultDetail')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('ParamsJson') is not None:
            self.params_json = m.get('ParamsJson')

        if m.get('Renderer') is not None:
            self.renderer = m.get('Renderer')

        if m.get('Resource') is not None:
            temp_model = main_models.RecipeResourceView()
            self.resource = temp_model.from_map(m.get('Resource'))

        if m.get('RuntimeMinutes') is not None:
            self.runtime_minutes = m.get('RuntimeMinutes')

        return self

