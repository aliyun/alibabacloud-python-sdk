# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_aic20230930 import models as main_models
from darabonba.model import DaraModel

class DescribeJVSInstanceResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.DescribeJVSInstanceResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        pending_upgrade_count: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The response data object.
        self.data = data
        # The maximum number of results returned in the current request.
        self.max_results = max_results
        # The token that indicates the starting position for the current read operation. An empty value indicates that the read starts from the beginning.
        self.next_token = next_token
        # The number of pending upgrades.
        self.pending_upgrade_count = pending_upgrade_count
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.pending_upgrade_count is not None:
            result['PendingUpgradeCount'] = self.pending_upgrade_count

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.DescribeJVSInstanceResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PendingUpgradeCount') is not None:
            self.pending_upgrade_count = m.get('PendingUpgradeCount')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeJVSInstanceResponseBodyData(DaraModel):
    def __init__(
        self,
        agent_version: main_models.DescribeJVSInstanceResponseBodyDataAgentVersion = None,
        create_time: str = None,
        credit_config: List[main_models.DescribeJVSInstanceResponseBodyDataCreditConfig] = None,
        display_config: main_models.DescribeJVSInstanceResponseBodyDataDisplayConfig = None,
        expire_time: str = None,
        installed_skills: List[main_models.DescribeJVSInstanceResponseBodyDataInstalledSkills] = None,
        instance_id: str = None,
        instance_name: str = None,
        jvs_package_id: str = None,
        modify_time: str = None,
        status: str = None,
        used_credit: List[main_models.DescribeJVSInstanceResponseBodyDataUsedCredit] = None,
    ):
        # The AI Engine version and upgrade status.
        self.agent_version = agent_version
        # The creation time. The time is displayed in UTC and follows the ISO 8601 standard.
        self.create_time = create_time
        # The credit limit configuration. If multiple configurations are delivered, subsequent configurations overwrite previous ones.
        self.credit_config = credit_config
        # The complete saved display configuration of the node. If the configuration is modified but the node is not restarted, the latest saved value is returned, which may differ from the current running value. Historical values are returned as is. The DPI for VMs (instance groups) is not persisted to the database and is therefore empty.
        self.display_config = display_config
        # The expiration time. The time is displayed in UTC and follows the ISO 8601 standard.
        self.expire_time = expire_time
        # The list of skills installed on the instance.
        self.installed_skills = installed_skills
        # The instance ID.
        self.instance_id = instance_id
        # The instance name.
        self.instance_name = instance_name
        # This parameter is not supported.
        self.jvs_package_id = jvs_package_id
        # The modification time. The time is displayed in UTC and follows the ISO 8601 standard.
        self.modify_time = modify_time
        # The instance status.
        self.status = status
        # The used credits.
        self.used_credit = used_credit

    def validate(self):
        if self.agent_version:
            self.agent_version.validate()
        if self.credit_config:
            for v1 in self.credit_config:
                 if v1:
                    v1.validate()
        if self.display_config:
            self.display_config.validate()
        if self.installed_skills:
            for v1 in self.installed_skills:
                 if v1:
                    v1.validate()
        if self.used_credit:
            for v1 in self.used_credit:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version.to_map()

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        result['CreditConfig'] = []
        if self.credit_config is not None:
            for k1 in self.credit_config:
                result['CreditConfig'].append(k1.to_map() if k1 else None)

        if self.display_config is not None:
            result['DisplayConfig'] = self.display_config.to_map()

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        result['InstalledSkills'] = []
        if self.installed_skills is not None:
            for k1 in self.installed_skills:
                result['InstalledSkills'].append(k1.to_map() if k1 else None)

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.jvs_package_id is not None:
            result['JvsPackageId'] = self.jvs_package_id

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.status is not None:
            result['Status'] = self.status

        result['UsedCredit'] = []
        if self.used_credit is not None:
            for k1 in self.used_credit:
                result['UsedCredit'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentVersion') is not None:
            temp_model = main_models.DescribeJVSInstanceResponseBodyDataAgentVersion()
            self.agent_version = temp_model.from_map(m.get('AgentVersion'))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        self.credit_config = []
        if m.get('CreditConfig') is not None:
            for k1 in m.get('CreditConfig'):
                temp_model = main_models.DescribeJVSInstanceResponseBodyDataCreditConfig()
                self.credit_config.append(temp_model.from_map(k1))

        if m.get('DisplayConfig') is not None:
            temp_model = main_models.DescribeJVSInstanceResponseBodyDataDisplayConfig()
            self.display_config = temp_model.from_map(m.get('DisplayConfig'))

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        self.installed_skills = []
        if m.get('InstalledSkills') is not None:
            for k1 in m.get('InstalledSkills'):
                temp_model = main_models.DescribeJVSInstanceResponseBodyDataInstalledSkills()
                self.installed_skills.append(temp_model.from_map(k1))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('JvsPackageId') is not None:
            self.jvs_package_id = m.get('JvsPackageId')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.used_credit = []
        if m.get('UsedCredit') is not None:
            for k1 in m.get('UsedCredit'):
                temp_model = main_models.DescribeJVSInstanceResponseBodyDataUsedCredit()
                self.used_credit.append(temp_model.from_map(k1))

        return self

class DescribeJVSInstanceResponseBodyDataUsedCredit(DaraModel):
    def __init__(
        self,
        credit: int = None,
        limit_period: str = None,
    ):
        # The credit amount.
        self.credit = credit
        # The period to which the current credit belongs.
        self.limit_period = limit_period

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credit is not None:
            result['Credit'] = self.credit

        if self.limit_period is not None:
            result['LimitPeriod'] = self.limit_period

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Credit') is not None:
            self.credit = m.get('Credit')

        if m.get('LimitPeriod') is not None:
            self.limit_period = m.get('LimitPeriod')

        return self

class DescribeJVSInstanceResponseBodyDataInstalledSkills(DaraModel):
    def __init__(
        self,
        description: str = None,
        icon_url: str = None,
        installed_at: str = None,
        skill_id: str = None,
        skill_name: str = None,
        skill_type: str = None,
    ):
        # The skill description.
        self.description = description
        # The skill icon URL.
        self.icon_url = icon_url
        # The skill installation time.
        self.installed_at = installed_at
        # The skill ID.
        self.skill_id = skill_id
        # The skill name.
        self.skill_name = skill_name
        # The skill type.
        self.skill_type = skill_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.icon_url is not None:
            result['IconUrl'] = self.icon_url

        if self.installed_at is not None:
            result['InstalledAt'] = self.installed_at

        if self.skill_id is not None:
            result['SkillId'] = self.skill_id

        if self.skill_name is not None:
            result['SkillName'] = self.skill_name

        if self.skill_type is not None:
            result['SkillType'] = self.skill_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('IconUrl') is not None:
            self.icon_url = m.get('IconUrl')

        if m.get('InstalledAt') is not None:
            self.installed_at = m.get('InstalledAt')

        if m.get('SkillId') is not None:
            self.skill_id = m.get('SkillId')

        if m.get('SkillName') is not None:
            self.skill_name = m.get('SkillName')

        if m.get('SkillType') is not None:
            self.skill_type = m.get('SkillType')

        return self

class DescribeJVSInstanceResponseBodyDataDisplayConfig(DaraModel):
    def __init__(
        self,
        dpi: int = None,
        resolution_height: int = None,
        resolution_width: int = None,
    ):
        # The saved display density of the node, in DPI. The display density is not saved for VMs (instance groups) and is always null. For matrix (CPS) deployments, this value is null if it was never specified.
        self.dpi = dpi
        # The saved resolution height of the node, in pixels. For historical nodes where no display configuration was ever specified, this value is null.
        self.resolution_height = resolution_height
        # The saved resolution width of the node, in pixels. For historical nodes where no display configuration was ever specified, this value is null, which indicates the absence of a saved value and does not represent the current running value.
        self.resolution_width = resolution_width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dpi is not None:
            result['Dpi'] = self.dpi

        if self.resolution_height is not None:
            result['ResolutionHeight'] = self.resolution_height

        if self.resolution_width is not None:
            result['ResolutionWidth'] = self.resolution_width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Dpi') is not None:
            self.dpi = m.get('Dpi')

        if m.get('ResolutionHeight') is not None:
            self.resolution_height = m.get('ResolutionHeight')

        if m.get('ResolutionWidth') is not None:
            self.resolution_width = m.get('ResolutionWidth')

        return self

class DescribeJVSInstanceResponseBodyDataCreditConfig(DaraModel):
    def __init__(
        self,
        credit_limit: int = None,
        limit_period: str = None,
    ):
        # The credit limit.
        self.credit_limit = credit_limit
        # The limit period.
        self.limit_period = limit_period

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credit_limit is not None:
            result['CreditLimit'] = self.credit_limit

        if self.limit_period is not None:
            result['LimitPeriod'] = self.limit_period

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreditLimit') is not None:
            self.credit_limit = m.get('CreditLimit')

        if m.get('LimitPeriod') is not None:
            self.limit_period = m.get('LimitPeriod')

        return self

class DescribeJVSInstanceResponseBodyDataAgentVersion(DaraModel):
    def __init__(
        self,
        upgrade_status: str = None,
        version: str = None,
    ):
        # The AI Engine version upgrade status.
        self.upgrade_status = upgrade_status
        # The AI Engine version number.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.upgrade_status is not None:
            result['UpgradeStatus'] = self.upgrade_status

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UpgradeStatus') is not None:
            self.upgrade_status = m.get('UpgradeStatus')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

