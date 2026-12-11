# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateAgentRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        avatar_url: str = None,
        business_analysis: List[str] = None,
        business_logics: List[str] = None,
        connection_codes: List[str] = None,
        department_id: str = None,
        description: str = None,
        display_name: str = None,
        graph_name: str = None,
        job_description: str = None,
        linked_directories: List[str] = None,
        operating_object_name: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        primary_object_type: str = None,
        recommended_skills: List[str] = None,
        relation_object_types: List[str] = None,
        skills: List[str] = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. When using the application proxy identity, specify the proxied user through opsUserId or opsUserCode based on the application configuration.
        self.app_token = app_token
        # The custom avatar URL of the digital employee. If omitted, the default avatar is used.
        self.avatar_url = avatar_url
        # The list of business analysis references, such as business.analysis.customer_sales.
        self.business_analysis = business_analysis
        # The list of business logic references, such as business.logic.customer_status.
        self.business_logics = business_logics
        # The list of application connection codes to be bound. The connections must be within the configurable scope of the current tenant.
        self.connection_codes = connection_codes
        # The ID of a valid department in the current tenant, represented as a decimal string.
        self.department_id = department_id
        # The business description of the digital employee.
        self.description = description
        # The unique display name of the digital employee in the tenant, with a maximum of 100 characters.
        # 
        # This parameter is required.
        self.display_name = display_name
        # The technical name of the published graph. It can be omitted if no graph is bound, but must be provided when primaryObjectType is specified.
        self.graph_name = graph_name
        # The responsibilities or job description of the digital employee.
        self.job_description = job_description
        # The list of root directory IDs of the enterprise knowledge base to be bound. The directories must be within the configurable scope of the current tenant.
        self.linked_directories = linked_directories
        # The unique technical name of the digital employee in the tenant. It must start with a lowercase letter and can be followed by lowercase letters, digits, underscores, or hyphens, with a maximum of 100 characters. graph_schema_ is a reserved prefix for graphs.
        # 
        # This parameter is required.
        self.operating_object_name = operating_object_name
        # The user code of the proxied user in the tenant. Used only when the proxy identity type of the application is source_uid.
        self.ops_user_code = ops_user_code
        # The WinNexo user ID of the proxied user. Used only when the proxy identity type of the application is winnexo_uid.
        self.ops_user_id = ops_user_id
        # The technical name of the primary object type in the graph. It must be provided when associated object types, business logics, or business analyses are specified.
        self.primary_object_type = primary_object_type
        # The list of skill codes recommended for display, with a maximum of 6 items. The skills must be enabled and should be enterprise-public skills or skills already bound to the employee.
        self.recommended_skills = recommended_skills
        # The list of technical names for associated object types. An empty list follows the graph inference rules.
        self.relation_object_types = relation_object_types
        # The list of skill codes to be bound. The skills must be within the configurable scope of the current tenant.
        self.skills = skills
        # The ID of the target tenant. If omitted, the default tenant of the caller is used, and the caller must have access permissions for the tenant.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.avatar_url is not None:
            result['avatarUrl'] = self.avatar_url

        if self.business_analysis is not None:
            result['businessAnalysis'] = self.business_analysis

        if self.business_logics is not None:
            result['businessLogics'] = self.business_logics

        if self.connection_codes is not None:
            result['connectionCodes'] = self.connection_codes

        if self.department_id is not None:
            result['departmentId'] = self.department_id

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.job_description is not None:
            result['jobDescription'] = self.job_description

        if self.linked_directories is not None:
            result['linkedDirectories'] = self.linked_directories

        if self.operating_object_name is not None:
            result['operatingObjectName'] = self.operating_object_name

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.primary_object_type is not None:
            result['primaryObjectType'] = self.primary_object_type

        if self.recommended_skills is not None:
            result['recommendedSkills'] = self.recommended_skills

        if self.relation_object_types is not None:
            result['relationObjectTypes'] = self.relation_object_types

        if self.skills is not None:
            result['skills'] = self.skills

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('avatarUrl') is not None:
            self.avatar_url = m.get('avatarUrl')

        if m.get('businessAnalysis') is not None:
            self.business_analysis = m.get('businessAnalysis')

        if m.get('businessLogics') is not None:
            self.business_logics = m.get('businessLogics')

        if m.get('connectionCodes') is not None:
            self.connection_codes = m.get('connectionCodes')

        if m.get('departmentId') is not None:
            self.department_id = m.get('departmentId')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('jobDescription') is not None:
            self.job_description = m.get('jobDescription')

        if m.get('linkedDirectories') is not None:
            self.linked_directories = m.get('linkedDirectories')

        if m.get('operatingObjectName') is not None:
            self.operating_object_name = m.get('operatingObjectName')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('primaryObjectType') is not None:
            self.primary_object_type = m.get('primaryObjectType')

        if m.get('recommendedSkills') is not None:
            self.recommended_skills = m.get('recommendedSkills')

        if m.get('relationObjectTypes') is not None:
            self.relation_object_types = m.get('relationObjectTypes')

        if m.get('skills') is not None:
            self.skills = m.get('skills')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

