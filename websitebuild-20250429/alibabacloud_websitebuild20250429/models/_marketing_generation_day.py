# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MarketingGenerationDay(DaraModel):
    def __init__(
        self,
        article_tasks: int = None,
        date: str = None,
        image_tasks: int = None,
        video_tasks: int = None,
    ):
        # The number of article generation tasks on the day.
        self.article_tasks = article_tasks
        # The statistical date. Format: yyyy-MM-dd.
        self.date = date
        # The number of image generation tasks on the day.
        self.image_tasks = image_tasks
        # The number of video generation tasks on the day.
        self.video_tasks = video_tasks

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.article_tasks is not None:
            result['ArticleTasks'] = self.article_tasks

        if self.date is not None:
            result['Date'] = self.date

        if self.image_tasks is not None:
            result['ImageTasks'] = self.image_tasks

        if self.video_tasks is not None:
            result['VideoTasks'] = self.video_tasks

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArticleTasks') is not None:
            self.article_tasks = m.get('ArticleTasks')

        if m.get('Date') is not None:
            self.date = m.get('Date')

        if m.get('ImageTasks') is not None:
            self.image_tasks = m.get('ImageTasks')

        if m.get('VideoTasks') is not None:
            self.video_tasks = m.get('VideoTasks')

        return self

