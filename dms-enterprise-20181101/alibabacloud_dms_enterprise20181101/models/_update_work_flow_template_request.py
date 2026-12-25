# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateWorkFlowTemplateRequest(DaraModel):
    def __init__(
        self,
        comment: str = None,
        node_id_list: str = None,
        template_id: int = None,
        template_name: str = None,
    ):
        # The description of the approval template.
        # 
        # This parameter is required.
        self.comment = comment
        # The IDs of the approval nodes. Separate multiple node IDs with commas. You can call ListWorkflowNode to obtain the node IDs.
        # 
        # This parameter is required.
        self.node_id_list = node_id_list
        # The ID of the approval template.
        # 
        # This parameter is required.
        self.template_id = template_id
        # The name of the approval template.
        # 
        # This parameter is required.
        self.template_name = template_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.node_id_list is not None:
            result['NodeIdList'] = self.node_id_list

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('NodeIdList') is not None:
            self.node_id_list = m.get('NodeIdList')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        return self

