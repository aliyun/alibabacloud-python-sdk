# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAgentSessionRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_token: str = None,
        env: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        session_id: str = None,
        tenant_id: str = None,
    ):
        # CodeAgent 应用标识；不传时默认为 winexo
        self.app_id = app_id
        # 平台应用 Token（控制台签发）。传入后将以 opsUserId 或 opsUserCode 指定的用户身份执行
        self.app_token = app_token
        # CodeAgent 运行环境标识；不传时由后端读取 CodeAgent 默认环境
        self.env = env
        # 代理用户标识值，与应用凭证配置的标识对应（winnexo_uid、source_uid 或用户属性编码）；与 opsUserId 任选其一传递，同时传递时以 opsUserId 为准
        self.ops_user_code = ops_user_code
        # 代理用户标识值，与应用凭证配置的标识对应（winnexo_uid、source_uid 或用户属性编码）；与 opsUserCode 任选其一传递，同时传递时以 opsUserId 为准
        self.ops_user_id = ops_user_id
        # 要删除沙箱资源的 CodeAgent Session ID
        # 
        # This parameter is required.
        self.session_id = session_id
        # 租户ID，公共参数，缺省时使用调用方默认租户；后端固定使用鉴权身份中的租户，调用方不能跨租户删除
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['appId'] = self.app_id

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.env is not None:
            result['env'] = self.env

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appId') is not None:
            self.app_id = m.get('appId')

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('env') is not None:
            self.env = m.get('env')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

