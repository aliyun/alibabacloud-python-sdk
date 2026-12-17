# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteMediaConvertTemplateGroupRequest(DaraModel):
    def __init__(
        self,
        force_del_group: str = None,
        transcode_template_group_id: str = None,
        transcode_template_id_list: str = None,
    ):
        # Specifies whether to delete the entire transcoding template group. Valid values: **true**: deletes the entire transcoding template group. This is the default value. **false**: deletes only the transcoding templates specified in **TranscodeTemplateIdList**.
        self.force_del_group = force_del_group
        # The ID of the transcoding template group. Only letters, digits, underscores (_), and hyphens (-) are supported.
        # 
        # This parameter is required.
        self.transcode_template_group_id = transcode_template_group_id
        # The list of IDs of the transcoding templates to be deleted. Separate multiple IDs with commas (,). A maximum of 20 IDs are supported. This parameter is required when **ForceDelGroup** is set to **false**.
        self.transcode_template_id_list = transcode_template_id_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.force_del_group is not None:
            result['ForceDelGroup'] = self.force_del_group

        if self.transcode_template_group_id is not None:
            result['TranscodeTemplateGroupId'] = self.transcode_template_group_id

        if self.transcode_template_id_list is not None:
            result['TranscodeTemplateIdList'] = self.transcode_template_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ForceDelGroup') is not None:
            self.force_del_group = m.get('ForceDelGroup')

        if m.get('TranscodeTemplateGroupId') is not None:
            self.transcode_template_group_id = m.get('TranscodeTemplateGroupId')

        if m.get('TranscodeTemplateIdList') is not None:
            self.transcode_template_id_list = m.get('TranscodeTemplateIdList')

        return self

