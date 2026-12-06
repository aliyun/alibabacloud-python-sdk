# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MarketingContentTodo(DaraModel):
    def __init__(
        self,
        article_id: str = None,
        conversation_id: str = None,
        plan_id: str = None,
        project_id: str = None,
        reason: str = None,
        scheduled_at: str = None,
        social_status: str = None,
        title: str = None,
        topic_id: str = None,
        website_status: str = None,
    ):
        # The article ID.
        self.article_id = article_id
        # The article creation session ID.
        self.conversation_id = conversation_id
        # The content creation plan ID.
        self.plan_id = plan_id
        # The GEO project ID.
        self.project_id = project_id
        # The reason for adding the entry to the to-do list.
        self.reason = reason
        # The scheduled publication date of the entry in yyyy-MM-dd format.
        self.scheduled_at = scheduled_at
        # The distribution status of the social media channel.
        self.social_status = social_status
        # The web page or content title.
        self.title = title
        # The calendar topic ID.
        self.topic_id = topic_id
        # The distribution status of the official website channel.
        self.website_status = website_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.article_id is not None:
            result['ArticleId'] = self.article_id

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.plan_id is not None:
            result['PlanId'] = self.plan_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.reason is not None:
            result['Reason'] = self.reason

        if self.scheduled_at is not None:
            result['ScheduledAt'] = self.scheduled_at

        if self.social_status is not None:
            result['SocialStatus'] = self.social_status

        if self.title is not None:
            result['Title'] = self.title

        if self.topic_id is not None:
            result['TopicId'] = self.topic_id

        if self.website_status is not None:
            result['WebsiteStatus'] = self.website_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArticleId') is not None:
            self.article_id = m.get('ArticleId')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('PlanId') is not None:
            self.plan_id = m.get('PlanId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('ScheduledAt') is not None:
            self.scheduled_at = m.get('ScheduledAt')

        if m.get('SocialStatus') is not None:
            self.social_status = m.get('SocialStatus')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('TopicId') is not None:
            self.topic_id = m.get('TopicId')

        if m.get('WebsiteStatus') is not None:
            self.website_status = m.get('WebsiteStatus')

        return self

