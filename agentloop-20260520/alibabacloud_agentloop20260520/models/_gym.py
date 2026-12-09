# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class Gym(DaraModel):
    def __init__(
        self,
        actions: List[main_models.GymAction] = None,
        assets: main_models.GymAssets = None,
        config: Dict[str, Any] = None,
        create_time: str = None,
        description: str = None,
        desired_state: str = None,
        display_name: str = None,
        gym_id: str = None,
        health_code: str = None,
        last_seen_at: str = None,
        max_concurrency: int = None,
        occupancy: str = None,
        occupied_by: str = None,
        runtime_info: Dict[str, Any] = None,
        status: str = None,
        type: str = None,
        update_time: str = None,
    ):
        # The list of recent gym action records in descending order of update time. This corresponds to InvokeGymAction. ListGyms omits the params and result fields of each action.
        self.actions = actions
        # The gym assets. This field is returned only when includeAssets is set to true in GetGym. The prompt and skill bodies share a 1.5 MiB budget.
        self.assets = assets
        # The type-specific extended configuration, merged by explicit subfields.
        self.config = config
        # The time when the resource was created in ISO 8601 format. The original value is retained upon the first binding.
        self.create_time = create_time
        # The description of the gym, which can be up to 512 characters in length.
        self.description = description
        # The desired O&M state. Valid values: active, draining, and disabled.
        self.desired_state = desired_state
        # The display name of the gym, which must be 1 to 128 characters in length.
        self.display_name = display_name
        # The gym ID, which is an immutable canonical lowercase UUIDv4 after creation.
        self.gym_id = gym_id
        # The health diagnostic code. This value is an empty string when the gym is healthy and ready.
        self.health_code = health_code
        # The time of the last heartbeat in ISO 8601 format. This field is omitted if the gym has not been registered for the first time.
        self.last_seen_at = last_seen_at
        # The maximum number of parallel items per run reported by the client gym.yaml file. This parameter is read-only. The value is 0 if the gym is not registered.
        self.max_concurrency = max_concurrency
        # The occupancy status. Valid values: idle, busy, and needs_restore.
        self.occupancy = occupancy
        # The identifier of the entity that currently occupies the gym, such as a run ID. This value is an empty string when the gym is idle.
        self.occupied_by = occupied_by
        # The read-only runtime and observation information interpreted by the gym type, such as the client version, resource metrics, and in-flight execution progress reported by local_gym. Unreported fields are omitted.
        self.runtime_info = runtime_info
        # The running status. Valid values: pending, online, degraded, and offline. If the gym is online but fails self-checks, the status converges to degraded.
        self.status = status
        # The type of the gym. This parameter is immutable after creation. The current valid value is local_gym.
        self.type = type
        # The time when the resource was last updated in ISO 8601 format.
        self.update_time = update_time

    def validate(self):
        if self.actions:
            for v1 in self.actions:
                 if v1:
                    v1.validate()
        if self.assets:
            self.assets.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['actions'] = []
        if self.actions is not None:
            for k1 in self.actions:
                result['actions'].append(k1.to_map() if k1 else None)

        if self.assets is not None:
            result['assets'] = self.assets.to_map()

        if self.config is not None:
            result['config'] = self.config

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.description is not None:
            result['description'] = self.description

        if self.desired_state is not None:
            result['desiredState'] = self.desired_state

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.gym_id is not None:
            result['gymId'] = self.gym_id

        if self.health_code is not None:
            result['healthCode'] = self.health_code

        if self.last_seen_at is not None:
            result['lastSeenAt'] = self.last_seen_at

        if self.max_concurrency is not None:
            result['maxConcurrency'] = self.max_concurrency

        if self.occupancy is not None:
            result['occupancy'] = self.occupancy

        if self.occupied_by is not None:
            result['occupiedBy'] = self.occupied_by

        if self.runtime_info is not None:
            result['runtimeInfo'] = self.runtime_info

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.actions = []
        if m.get('actions') is not None:
            for k1 in m.get('actions'):
                temp_model = main_models.GymAction()
                self.actions.append(temp_model.from_map(k1))

        if m.get('assets') is not None:
            temp_model = main_models.GymAssets()
            self.assets = temp_model.from_map(m.get('assets'))

        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('desiredState') is not None:
            self.desired_state = m.get('desiredState')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('gymId') is not None:
            self.gym_id = m.get('gymId')

        if m.get('healthCode') is not None:
            self.health_code = m.get('healthCode')

        if m.get('lastSeenAt') is not None:
            self.last_seen_at = m.get('lastSeenAt')

        if m.get('maxConcurrency') is not None:
            self.max_concurrency = m.get('maxConcurrency')

        if m.get('occupancy') is not None:
            self.occupancy = m.get('occupancy')

        if m.get('occupiedBy') is not None:
            self.occupied_by = m.get('occupiedBy')

        if m.get('runtimeInfo') is not None:
            self.runtime_info = m.get('runtimeInfo')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class GymAssets(DaraModel):
    def __init__(
        self,
        prompts: List[main_models.GymAsset] = None,
        skills: List[main_models.GymAsset] = None,
        truncated: bool = None,
    ):
        # The prompt snapshot entries.
        self.prompts = prompts
        # The skill snapshot entries.
        self.skills = skills
        # Specifies whether the snapshot or returned asset content is truncated.
        self.truncated = truncated

    def validate(self):
        if self.prompts:
            for v1 in self.prompts:
                 if v1:
                    v1.validate()
        if self.skills:
            for v1 in self.skills:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['prompts'] = []
        if self.prompts is not None:
            for k1 in self.prompts:
                result['prompts'].append(k1.to_map() if k1 else None)

        result['skills'] = []
        if self.skills is not None:
            for k1 in self.skills:
                result['skills'].append(k1.to_map() if k1 else None)

        if self.truncated is not None:
            result['truncated'] = self.truncated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.prompts = []
        if m.get('prompts') is not None:
            for k1 in m.get('prompts'):
                temp_model = main_models.GymAsset()
                self.prompts.append(temp_model.from_map(k1))

        self.skills = []
        if m.get('skills') is not None:
            for k1 in m.get('skills'):
                temp_model = main_models.GymAsset()
                self.skills.append(temp_model.from_map(k1))

        if m.get('truncated') is not None:
            self.truncated = m.get('truncated')

        return self

