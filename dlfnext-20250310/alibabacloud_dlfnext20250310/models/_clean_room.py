# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class CleanRoom(DaraModel):
    def __init__(
        self,
        allowed_runtimes: List[str] = None,
        caller_alias: str = None,
        caller_can_execute: bool = None,
        caller_can_manage: bool = None,
        caller_status: str = None,
        clean_room_id: str = None,
        clean_room_name: str = None,
        collaborators: List[main_models.CleanRoomCollaborator] = None,
        comment: str = None,
        created_at: int = None,
        created_by: str = None,
        output_destinations: List[main_models.CleanRoomOutputDestination] = None,
        owner: str = None,
        owner_tenant_id: int = None,
        status: str = None,
        updated_at: int = None,
        updated_by: str = None,
    ):
        # 该 Clean Room 允许使用的计算运行时类型列表，创建后不可修改，当前支持 MANAGED_SANDBOX。
        self.allowed_runtimes = allowed_runtimes
        # 当前调用方所属账号在该 Clean Room 中的参与方别名。
        self.caller_alias = caller_alias
        # 当前调用方是否拥有该 Clean Room 的分析运行权限（EXECUTE_CLEAN_ROOM_TASK），仅 GetCleanRoom 和 UpdateCleanRoom 返回。
        self.caller_can_execute = caller_can_execute
        # 当前调用方是否拥有该 Clean Room 的管理权限（主账号或具备租户管理权限的调用方返回 true），仅 GetCleanRoom 和 UpdateCleanRoom 返回。
        self.caller_can_manage = caller_can_manage
        # 当前调用方所属账号在该 Clean Room 中的成员状态，取值：INVITED（待接受邀请）、JOINED（已加入）。
        self.caller_status = caller_status
        # Clean Room 唯一标识，由服务端生成，格式为 cr- 加 UUID。
        self.clean_room_id = clean_room_id
        # Clean Room 名称，在创建者账号内唯一，创建后不可修改。
        self.clean_room_name = clean_room_name
        # Clean Room 内全部参与方信息（含创建者与被邀请方），仅 GetCleanRoom 和 UpdateCleanRoom 返回。
        self.collaborators = collaborators
        # Clean Room 备注信息，最长 256 个字符。
        self.comment = comment
        # Clean Room 创建时间，Unix 毫秒时间戳。
        self.created_at = created_at
        # 创建该 Clean Room 的调用方主体 ARN。
        self.created_by = created_by
        # 由空间创建者配置的分析结果输出目标列表，仅向已加入（JOINED）参与方在 GetCleanRoom 和 UpdateCleanRoom 中返回。
        self.output_destinations = output_destinations
        # 创建该 Clean Room 的阿里云主体 ARN。
        self.owner = owner
        # 创建该 Clean Room 的阿里云主账号 ID。
        self.owner_tenant_id = owner_tenant_id
        # Clean Room 当前状态，取值：ACTIVE（正常运行）。
        self.status = status
        # Clean Room 最近一次更新时间，Unix 毫秒时间戳。
        self.updated_at = updated_at
        # 最近一次更新该 Clean Room 的调用方主体 ARN。
        self.updated_by = updated_by

    def validate(self):
        if self.collaborators:
            for v1 in self.collaborators:
                 if v1:
                    v1.validate()
        if self.output_destinations:
            for v1 in self.output_destinations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allowed_runtimes is not None:
            result['allowedRuntimes'] = self.allowed_runtimes

        if self.caller_alias is not None:
            result['callerAlias'] = self.caller_alias

        if self.caller_can_execute is not None:
            result['callerCanExecute'] = self.caller_can_execute

        if self.caller_can_manage is not None:
            result['callerCanManage'] = self.caller_can_manage

        if self.caller_status is not None:
            result['callerStatus'] = self.caller_status

        if self.clean_room_id is not None:
            result['cleanRoomId'] = self.clean_room_id

        if self.clean_room_name is not None:
            result['cleanRoomName'] = self.clean_room_name

        result['collaborators'] = []
        if self.collaborators is not None:
            for k1 in self.collaborators:
                result['collaborators'].append(k1.to_map() if k1 else None)

        if self.comment is not None:
            result['comment'] = self.comment

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        result['outputDestinations'] = []
        if self.output_destinations is not None:
            for k1 in self.output_destinations:
                result['outputDestinations'].append(k1.to_map() if k1 else None)

        if self.owner is not None:
            result['owner'] = self.owner

        if self.owner_tenant_id is not None:
            result['ownerTenantId'] = self.owner_tenant_id

        if self.status is not None:
            result['status'] = self.status

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.updated_by is not None:
            result['updatedBy'] = self.updated_by

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowedRuntimes') is not None:
            self.allowed_runtimes = m.get('allowedRuntimes')

        if m.get('callerAlias') is not None:
            self.caller_alias = m.get('callerAlias')

        if m.get('callerCanExecute') is not None:
            self.caller_can_execute = m.get('callerCanExecute')

        if m.get('callerCanManage') is not None:
            self.caller_can_manage = m.get('callerCanManage')

        if m.get('callerStatus') is not None:
            self.caller_status = m.get('callerStatus')

        if m.get('cleanRoomId') is not None:
            self.clean_room_id = m.get('cleanRoomId')

        if m.get('cleanRoomName') is not None:
            self.clean_room_name = m.get('cleanRoomName')

        self.collaborators = []
        if m.get('collaborators') is not None:
            for k1 in m.get('collaborators'):
                temp_model = main_models.CleanRoomCollaborator()
                self.collaborators.append(temp_model.from_map(k1))

        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        self.output_destinations = []
        if m.get('outputDestinations') is not None:
            for k1 in m.get('outputDestinations'):
                temp_model = main_models.CleanRoomOutputDestination()
                self.output_destinations.append(temp_model.from_map(k1))

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('ownerTenantId') is not None:
            self.owner_tenant_id = m.get('ownerTenantId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('updatedBy') is not None:
            self.updated_by = m.get('updatedBy')

        return self

