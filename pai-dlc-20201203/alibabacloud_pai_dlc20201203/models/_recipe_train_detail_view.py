# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeTrainDetailView(DaraModel):
    def __init__(
        self,
        command: str = None,
        detail_id: int = None,
        envs: Dict[str, str] = None,
        image: str = None,
        inference_image: str = None,
        inference_params_json: Dict[str, Any] = None,
        inference_resource: main_models.RecipeResourceView = None,
        is_default_detail: bool = None,
        model: str = None,
        renderer: str = None,
        runtime_minutes: int = None,
        save_interval_steps_default: int = None,
        train_resource: main_models.RecipeResourceView = None,
        trainer_mode: str = None,
        training_params_json: Dict[str, Any] = None,
    ):
        # The training startup command.
        self.command = command
        # The ID of the training child table row, which is always the specifically parsed row.
        self.detail_id = detail_id
        # The template environment variables of the training child table, in map<string,string> format. The values are fully echoed without masking, so credentials must not be stored in the template. An empty value indicates that the template does not set environment variables. When a job is created, these variables are merged with the requested Envs by key, and the requested values take precedence for identical keys.
        self.envs = envs
        # The training image with a fixed digest.
        self.image = image
        # The inference-side rollout image with a fixed digest. This image is consumed by created jobs only when TrainerMode is set to SeparateAsync. An empty value indicates that the template does not provide an inference-side image.
        self.inference_image = inference_image
        # The default parameter layer of the inference-side framework, which echoes the original JSON object. This layer participates in merging and overrides TrainingParamsJson only when TrainerMode is set to SeparateAsync. In other modes, it is echoed but does not take effect.
        self.inference_params_json = inference_params_json
        # The parsed inference-side resource pool of the inference type. This pool is consumed by created jobs only when TrainerMode is set to SeparateAsync. An empty value indicates that the template does not provide inference-side resources.
        self.inference_resource = inference_resource
        # Specifies whether the training child table is explicitly published by the platform as a shared default. The parsing process first checks the default of the current workspace, and then falls back to the public default published by official presets. A value of false indicates a private detail. Details in other empty workspaces are not automatically used as public defaults. Inheritance still requires RAM permissions for the current workspace.
        self.is_default_detail = is_default_detail
        # The name of the model to which the child table belongs.
        self.model = model
        # The configuration renderer. Valid value: hydra.
        self.renderer = renderer
        # The estimated runtime in minutes. A value of 0 indicates that the template does not specify a runtime, and no upper limit is set for the job runtime.
        self.runtime_minutes = runtime_minutes
        # The default checkpoint save interval in steps. A value of -1 indicates that checkpoints are not saved.
        self.save_interval_steps_default = save_interval_steps_default
        # The parsed training-side resource pool.
        self.train_resource = train_resource
        # The training and inference execution mode. Valid values: Sync, ColocateAsync, and SeparateAsync.
        self.trainer_mode = trainer_mode
        # The default parameter layer of the training-side framework, which echoes the original JSON object.
        self.training_params_json = training_params_json

    def validate(self):
        if self.inference_resource:
            self.inference_resource.validate()
        if self.train_resource:
            self.train_resource.validate()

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

        if self.inference_image is not None:
            result['InferenceImage'] = self.inference_image

        if self.inference_params_json is not None:
            result['InferenceParamsJson'] = self.inference_params_json

        if self.inference_resource is not None:
            result['InferenceResource'] = self.inference_resource.to_map()

        if self.is_default_detail is not None:
            result['IsDefaultDetail'] = self.is_default_detail

        if self.model is not None:
            result['Model'] = self.model

        if self.renderer is not None:
            result['Renderer'] = self.renderer

        if self.runtime_minutes is not None:
            result['RuntimeMinutes'] = self.runtime_minutes

        if self.save_interval_steps_default is not None:
            result['SaveIntervalStepsDefault'] = self.save_interval_steps_default

        if self.train_resource is not None:
            result['TrainResource'] = self.train_resource.to_map()

        if self.trainer_mode is not None:
            result['TrainerMode'] = self.trainer_mode

        if self.training_params_json is not None:
            result['TrainingParamsJson'] = self.training_params_json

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

        if m.get('InferenceImage') is not None:
            self.inference_image = m.get('InferenceImage')

        if m.get('InferenceParamsJson') is not None:
            self.inference_params_json = m.get('InferenceParamsJson')

        if m.get('InferenceResource') is not None:
            temp_model = main_models.RecipeResourceView()
            self.inference_resource = temp_model.from_map(m.get('InferenceResource'))

        if m.get('IsDefaultDetail') is not None:
            self.is_default_detail = m.get('IsDefaultDetail')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Renderer') is not None:
            self.renderer = m.get('Renderer')

        if m.get('RuntimeMinutes') is not None:
            self.runtime_minutes = m.get('RuntimeMinutes')

        if m.get('SaveIntervalStepsDefault') is not None:
            self.save_interval_steps_default = m.get('SaveIntervalStepsDefault')

        if m.get('TrainResource') is not None:
            temp_model = main_models.RecipeResourceView()
            self.train_resource = temp_model.from_map(m.get('TrainResource'))

        if m.get('TrainerMode') is not None:
            self.trainer_mode = m.get('TrainerMode')

        if m.get('TrainingParamsJson') is not None:
            self.training_params_json = m.get('TrainingParamsJson')

        return self

