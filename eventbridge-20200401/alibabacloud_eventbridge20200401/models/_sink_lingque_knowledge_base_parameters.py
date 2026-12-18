# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class SinkLingqueKnowledgeBaseParameters(DaraModel):
    def __init__(
        self,
        agent_key: str = None,
        category_id: int = None,
        config: str = None,
        end_date: str = None,
        role_name: str = None,
        start_date: str = None,
        tag_ids: List[int] = None,
    ):
        # The AgentKey of the Chatbot workspace, used to identify the workspace to which the target knowledge base belongs. You must obtain the AgentKey after your account is added to the whitelist by Chatbot. You can view the AgentKey in the Chatbot console.
        # 
        # This parameter is required.
        self.agent_key = agent_key
        # The category ID of the Chatbot knowledge base. The category must belong to the workspace specified by AgentKey. You can view the category ID in the Chatbot console. If the category ID does not exist or belongs to a different workspace, the Cat.NotFound.CatNotFound error is returned.
        # 
        # This parameter is required.
        self.category_id = category_id
        # The document parsing and chunking configuration. This is a JSON string that follows the same format as the Config parameter of the Chatbot CreateDoc operation. If this parameter is not specified, the default parsing and chunking policy of Chatbot is used.
        self.config = config
        # The effective end time of the document. The time must be in UTC and in the same format as StartDate. If this parameter is not specified, the effective end time is not set or modified.
        self.end_date = end_date
        # The name of the Resource Access Management (RAM) role that EventBridge is authorized to assume under your account to access the Chatbot knowledge base. You must create the role in the RAM console and set the trusted service to Event Bus.
        # 
        # This parameter is required.
        self.role_name = role_name
        # The effective start time of the document. The time must be in UTC and in the yyyy-MM-dd\"T\"HH:mm:ss\"Z\" format. If this parameter is not specified, the effective start time is not set or modified.
        self.start_date = start_date
        # The list of tag IDs. This parameter follows the same format as the TagIds parameter (List<Long>) of the Chatbot CreateDoc or SyncDoc operation. If a specified tag does not exist, the Gtag.NotFound.Tag error is returned.
        self.tag_ids = tag_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_key is not None:
            result['AgentKey'] = self.agent_key

        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.config is not None:
            result['Config'] = self.config

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.role_name is not None:
            result['RoleName'] = self.role_name

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.tag_ids is not None:
            result['TagIds'] = self.tag_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentKey') is not None:
            self.agent_key = m.get('AgentKey')

        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('RoleName') is not None:
            self.role_name = m.get('RoleName')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('TagIds') is not None:
            self.tag_ids = m.get('TagIds')

        return self

