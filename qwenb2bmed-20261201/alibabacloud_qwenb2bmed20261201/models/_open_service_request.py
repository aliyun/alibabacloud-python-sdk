# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OpenServiceRequest(DaraModel):
    def __init__(
        self,
        open_benefits: bool = None,
        tenant_name: str = None,
    ):
        # 必填 JSON 布尔值。false 只验证本次调用，成功返回 TEST_OK；true 提交服务开通申请。
        # 
        # This parameter is required.
        self.open_benefits = open_benefits
        # 仅无 X-GW 请求头的阿里云主账号自助开通和探测可传。须为非空白字符串，原始长度最多 128 个 UTF-16 代码单元，不能包含控制字符；保存时去除首尾普通空格。医疗首次建户省略时使用“医疗 Agent ”加主账号 UID。已有自助租户或重复开通沿用已有名称；探测仅校验。携带 X-GW 签名的旧版请求传此字段会返回 HTTP 400。
        self.tenant_name = tenant_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.open_benefits is not None:
            result['openBenefits'] = self.open_benefits

        if self.tenant_name is not None:
            result['tenantName'] = self.tenant_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('openBenefits') is not None:
            self.open_benefits = m.get('openBenefits')

        if m.get('tenantName') is not None:
            self.tenant_name = m.get('tenantName')

        return self

