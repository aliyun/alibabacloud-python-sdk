# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_dysmsapi20180501 import models as main_models
from darabonba.model import DaraModel

class SendRcsMessageRequest(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        content: main_models.SendRcsMessageRequestContent = None,
        extra: str = None,
        recipient: str = None,
    ):
        self.agent_id = agent_id
        self.content = content
        self.extra = extra
        self.recipient = recipient

    def validate(self):
        if self.content:
            self.content.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.content is not None:
            result['Content'] = self.content.to_map()

        if self.extra is not None:
            result['Extra'] = self.extra

        if self.recipient is not None:
            result['Recipient'] = self.recipient

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('Content') is not None:
            temp_model = main_models.SendRcsMessageRequestContent()
            self.content = temp_model.from_map(m.get('Content'))

        if m.get('Extra') is not None:
            self.extra = m.get('Extra')

        if m.get('Recipient') is not None:
            self.recipient = m.get('Recipient')

        return self

class SendRcsMessageRequestContent(DaraModel):
    def __init__(
        self,
        media: main_models.SendRcsMessageRequestContentMedia = None,
        rich_card: main_models.SendRcsMessageRequestContentRichCard = None,
        suggestions: List[main_models.SendRcsMessageRequestContentSuggestions] = None,
        text: str = None,
        type: str = None,
    ):
        self.media = media
        self.rich_card = rich_card
        self.suggestions = suggestions
        self.text = text
        self.type = type

    def validate(self):
        if self.media:
            self.media.validate()
        if self.rich_card:
            self.rich_card.validate()
        if self.suggestions:
            for v1 in self.suggestions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media.to_map()

        if self.rich_card is not None:
            result['RichCard'] = self.rich_card.to_map()

        result['Suggestions'] = []
        if self.suggestions is not None:
            for k1 in self.suggestions:
                result['Suggestions'].append(k1.to_map() if k1 else None)

        if self.text is not None:
            result['Text'] = self.text

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            temp_model = main_models.SendRcsMessageRequestContentMedia()
            self.media = temp_model.from_map(m.get('Media'))

        if m.get('RichCard') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCard()
            self.rich_card = temp_model.from_map(m.get('RichCard'))

        self.suggestions = []
        if m.get('Suggestions') is not None:
            for k1 in m.get('Suggestions'):
                temp_model = main_models.SendRcsMessageRequestContentSuggestions()
                self.suggestions.append(temp_model.from_map(k1))

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class SendRcsMessageRequestContentSuggestions(DaraModel):
    def __init__(
        self,
        action: main_models.SendRcsMessageRequestContentSuggestionsAction = None,
        reply: main_models.SendRcsMessageRequestContentSuggestionsReply = None,
        suggestion_display: str = None,
    ):
        self.action = action
        self.reply = reply
        self.suggestion_display = suggestion_display

    def validate(self):
        if self.action:
            self.action.validate()
        if self.reply:
            self.reply.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action.to_map()

        if self.reply is not None:
            result['Reply'] = self.reply.to_map()

        if self.suggestion_display is not None:
            result['SuggestionDisplay'] = self.suggestion_display

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            temp_model = main_models.SendRcsMessageRequestContentSuggestionsAction()
            self.action = temp_model.from_map(m.get('Action'))

        if m.get('Reply') is not None:
            temp_model = main_models.SendRcsMessageRequestContentSuggestionsReply()
            self.reply = temp_model.from_map(m.get('Reply'))

        if m.get('SuggestionDisplay') is not None:
            self.suggestion_display = m.get('SuggestionDisplay')

        return self

class SendRcsMessageRequestContentSuggestionsReply(DaraModel):
    def __init__(
        self,
        postback_data: str = None,
        text: str = None,
    ):
        self.postback_data = postback_data
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.postback_data is not None:
            result['PostbackData'] = self.postback_data

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PostbackData') is not None:
            self.postback_data = m.get('PostbackData')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class SendRcsMessageRequestContentSuggestionsAction(DaraModel):
    def __init__(
        self,
        create_calendar_event_action: main_models.SendRcsMessageRequestContentSuggestionsActionCreateCalendarEventAction = None,
        dial_action: main_models.SendRcsMessageRequestContentSuggestionsActionDialAction = None,
        fallback_url: str = None,
        open_url_action: main_models.SendRcsMessageRequestContentSuggestionsActionOpenUrlAction = None,
        postback_data: str = None,
        share_location_action: Dict[str, Any] = None,
        text: str = None,
        view_location_action: main_models.SendRcsMessageRequestContentSuggestionsActionViewLocationAction = None,
    ):
        self.create_calendar_event_action = create_calendar_event_action
        self.dial_action = dial_action
        self.fallback_url = fallback_url
        self.open_url_action = open_url_action
        self.postback_data = postback_data
        self.share_location_action = share_location_action
        self.text = text
        self.view_location_action = view_location_action

    def validate(self):
        if self.create_calendar_event_action:
            self.create_calendar_event_action.validate()
        if self.dial_action:
            self.dial_action.validate()
        if self.open_url_action:
            self.open_url_action.validate()
        if self.view_location_action:
            self.view_location_action.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_calendar_event_action is not None:
            result['CreateCalendarEventAction'] = self.create_calendar_event_action.to_map()

        if self.dial_action is not None:
            result['DialAction'] = self.dial_action.to_map()

        if self.fallback_url is not None:
            result['FallbackUrl'] = self.fallback_url

        if self.open_url_action is not None:
            result['OpenUrlAction'] = self.open_url_action.to_map()

        if self.postback_data is not None:
            result['PostbackData'] = self.postback_data

        if self.share_location_action is not None:
            result['ShareLocationAction'] = self.share_location_action

        if self.text is not None:
            result['Text'] = self.text

        if self.view_location_action is not None:
            result['ViewLocationAction'] = self.view_location_action.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateCalendarEventAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentSuggestionsActionCreateCalendarEventAction()
            self.create_calendar_event_action = temp_model.from_map(m.get('CreateCalendarEventAction'))

        if m.get('DialAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentSuggestionsActionDialAction()
            self.dial_action = temp_model.from_map(m.get('DialAction'))

        if m.get('FallbackUrl') is not None:
            self.fallback_url = m.get('FallbackUrl')

        if m.get('OpenUrlAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentSuggestionsActionOpenUrlAction()
            self.open_url_action = temp_model.from_map(m.get('OpenUrlAction'))

        if m.get('PostbackData') is not None:
            self.postback_data = m.get('PostbackData')

        if m.get('ShareLocationAction') is not None:
            self.share_location_action = m.get('ShareLocationAction')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('ViewLocationAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentSuggestionsActionViewLocationAction()
            self.view_location_action = temp_model.from_map(m.get('ViewLocationAction'))

        return self

class SendRcsMessageRequestContentSuggestionsActionViewLocationAction(DaraModel):
    def __init__(
        self,
        label: str = None,
        lat_long: main_models.SendRcsMessageRequestContentSuggestionsActionViewLocationActionLatLong = None,
        query: str = None,
    ):
        self.label = label
        self.lat_long = lat_long
        self.query = query

    def validate(self):
        if self.lat_long:
            self.lat_long.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.lat_long is not None:
            result['LatLong'] = self.lat_long.to_map()

        if self.query is not None:
            result['Query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('LatLong') is not None:
            temp_model = main_models.SendRcsMessageRequestContentSuggestionsActionViewLocationActionLatLong()
            self.lat_long = temp_model.from_map(m.get('LatLong'))

        if m.get('Query') is not None:
            self.query = m.get('Query')

        return self

class SendRcsMessageRequestContentSuggestionsActionViewLocationActionLatLong(DaraModel):
    def __init__(
        self,
        latitude: float = None,
        longitude: float = None,
    ):
        self.latitude = latitude
        self.longitude = longitude

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.latitude is not None:
            result['Latitude'] = self.latitude

        if self.longitude is not None:
            result['Longitude'] = self.longitude

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Latitude') is not None:
            self.latitude = m.get('Latitude')

        if m.get('Longitude') is not None:
            self.longitude = m.get('Longitude')

        return self

class SendRcsMessageRequestContentSuggestionsActionOpenUrlAction(DaraModel):
    def __init__(
        self,
        application: str = None,
        description: str = None,
        url: str = None,
        webview_view_mode: str = None,
    ):
        self.application = application
        self.description = description
        self.url = url
        self.webview_view_mode = webview_view_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application is not None:
            result['Application'] = self.application

        if self.description is not None:
            result['Description'] = self.description

        if self.url is not None:
            result['Url'] = self.url

        if self.webview_view_mode is not None:
            result['WebviewViewMode'] = self.webview_view_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Application') is not None:
            self.application = m.get('Application')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('WebviewViewMode') is not None:
            self.webview_view_mode = m.get('WebviewViewMode')

        return self

class SendRcsMessageRequestContentSuggestionsActionDialAction(DaraModel):
    def __init__(
        self,
        phone_number: str = None,
    ):
        self.phone_number = phone_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        return self

class SendRcsMessageRequestContentSuggestionsActionCreateCalendarEventAction(DaraModel):
    def __init__(
        self,
        description: str = None,
        end_time: int = None,
        start_time: int = None,
        title: str = None,
    ):
        self.description = description
        self.end_time = end_time
        self.start_time = start_time
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class SendRcsMessageRequestContentRichCard(DaraModel):
    def __init__(
        self,
        carousel_card: main_models.SendRcsMessageRequestContentRichCardCarouselCard = None,
        standalone_card: main_models.SendRcsMessageRequestContentRichCardStandaloneCard = None,
    ):
        self.carousel_card = carousel_card
        self.standalone_card = standalone_card

    def validate(self):
        if self.carousel_card:
            self.carousel_card.validate()
        if self.standalone_card:
            self.standalone_card.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.carousel_card is not None:
            result['CarouselCard'] = self.carousel_card.to_map()

        if self.standalone_card is not None:
            result['StandaloneCard'] = self.standalone_card.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CarouselCard') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCard()
            self.carousel_card = temp_model.from_map(m.get('CarouselCard'))

        if m.get('StandaloneCard') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCard()
            self.standalone_card = temp_model.from_map(m.get('StandaloneCard'))

        return self

class SendRcsMessageRequestContentRichCardStandaloneCard(DaraModel):
    def __init__(
        self,
        card_content: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContent = None,
        card_orientation: str = None,
        thumbnail_image_alignment: str = None,
    ):
        self.card_content = card_content
        self.card_orientation = card_orientation
        self.thumbnail_image_alignment = thumbnail_image_alignment

    def validate(self):
        if self.card_content:
            self.card_content.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.card_content is not None:
            result['CardContent'] = self.card_content.to_map()

        if self.card_orientation is not None:
            result['CardOrientation'] = self.card_orientation

        if self.thumbnail_image_alignment is not None:
            result['ThumbnailImageAlignment'] = self.thumbnail_image_alignment

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CardContent') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContent()
            self.card_content = temp_model.from_map(m.get('CardContent'))

        if m.get('CardOrientation') is not None:
            self.card_orientation = m.get('CardOrientation')

        if m.get('ThumbnailImageAlignment') is not None:
            self.thumbnail_image_alignment = m.get('ThumbnailImageAlignment')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContent(DaraModel):
    def __init__(
        self,
        description: str = None,
        media: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentMedia = None,
        suggestions: List[main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestions] = None,
        title: str = None,
    ):
        self.description = description
        self.media = media
        self.suggestions = suggestions
        self.title = title

    def validate(self):
        if self.media:
            self.media.validate()
        if self.suggestions:
            for v1 in self.suggestions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.media is not None:
            result['Media'] = self.media.to_map()

        result['Suggestions'] = []
        if self.suggestions is not None:
            for k1 in self.suggestions:
                result['Suggestions'].append(k1.to_map() if k1 else None)

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Media') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentMedia()
            self.media = temp_model.from_map(m.get('Media'))

        self.suggestions = []
        if m.get('Suggestions') is not None:
            for k1 in m.get('Suggestions'):
                temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestions()
                self.suggestions.append(temp_model.from_map(k1))

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestions(DaraModel):
    def __init__(
        self,
        action: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsAction = None,
        reply: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsReply = None,
        suggestion_display: str = None,
    ):
        self.action = action
        self.reply = reply
        self.suggestion_display = suggestion_display

    def validate(self):
        if self.action:
            self.action.validate()
        if self.reply:
            self.reply.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action.to_map()

        if self.reply is not None:
            result['Reply'] = self.reply.to_map()

        if self.suggestion_display is not None:
            result['SuggestionDisplay'] = self.suggestion_display

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsAction()
            self.action = temp_model.from_map(m.get('Action'))

        if m.get('Reply') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsReply()
            self.reply = temp_model.from_map(m.get('Reply'))

        if m.get('SuggestionDisplay') is not None:
            self.suggestion_display = m.get('SuggestionDisplay')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsReply(DaraModel):
    def __init__(
        self,
        postback_data: str = None,
        text: str = None,
    ):
        self.postback_data = postback_data
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.postback_data is not None:
            result['PostbackData'] = self.postback_data

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PostbackData') is not None:
            self.postback_data = m.get('PostbackData')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsAction(DaraModel):
    def __init__(
        self,
        create_calendar_event_action: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionCreateCalendarEventAction = None,
        dial_action: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionDialAction = None,
        fallback_url: str = None,
        open_url_action: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionOpenUrlAction = None,
        postback_data: str = None,
        share_location_action: Dict[str, Any] = None,
        text: str = None,
        view_location_action: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionViewLocationAction = None,
    ):
        self.create_calendar_event_action = create_calendar_event_action
        self.dial_action = dial_action
        self.fallback_url = fallback_url
        self.open_url_action = open_url_action
        self.postback_data = postback_data
        self.share_location_action = share_location_action
        self.text = text
        self.view_location_action = view_location_action

    def validate(self):
        if self.create_calendar_event_action:
            self.create_calendar_event_action.validate()
        if self.dial_action:
            self.dial_action.validate()
        if self.open_url_action:
            self.open_url_action.validate()
        if self.view_location_action:
            self.view_location_action.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_calendar_event_action is not None:
            result['CreateCalendarEventAction'] = self.create_calendar_event_action.to_map()

        if self.dial_action is not None:
            result['DialAction'] = self.dial_action.to_map()

        if self.fallback_url is not None:
            result['FallbackUrl'] = self.fallback_url

        if self.open_url_action is not None:
            result['OpenUrlAction'] = self.open_url_action.to_map()

        if self.postback_data is not None:
            result['PostbackData'] = self.postback_data

        if self.share_location_action is not None:
            result['ShareLocationAction'] = self.share_location_action

        if self.text is not None:
            result['Text'] = self.text

        if self.view_location_action is not None:
            result['ViewLocationAction'] = self.view_location_action.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateCalendarEventAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionCreateCalendarEventAction()
            self.create_calendar_event_action = temp_model.from_map(m.get('CreateCalendarEventAction'))

        if m.get('DialAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionDialAction()
            self.dial_action = temp_model.from_map(m.get('DialAction'))

        if m.get('FallbackUrl') is not None:
            self.fallback_url = m.get('FallbackUrl')

        if m.get('OpenUrlAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionOpenUrlAction()
            self.open_url_action = temp_model.from_map(m.get('OpenUrlAction'))

        if m.get('PostbackData') is not None:
            self.postback_data = m.get('PostbackData')

        if m.get('ShareLocationAction') is not None:
            self.share_location_action = m.get('ShareLocationAction')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('ViewLocationAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionViewLocationAction()
            self.view_location_action = temp_model.from_map(m.get('ViewLocationAction'))

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionViewLocationAction(DaraModel):
    def __init__(
        self,
        label: str = None,
        lat_long: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionViewLocationActionLatLong = None,
        query: str = None,
    ):
        self.label = label
        self.lat_long = lat_long
        self.query = query

    def validate(self):
        if self.lat_long:
            self.lat_long.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.lat_long is not None:
            result['LatLong'] = self.lat_long.to_map()

        if self.query is not None:
            result['Query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('LatLong') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionViewLocationActionLatLong()
            self.lat_long = temp_model.from_map(m.get('LatLong'))

        if m.get('Query') is not None:
            self.query = m.get('Query')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionViewLocationActionLatLong(DaraModel):
    def __init__(
        self,
        latitude: float = None,
        longitude: float = None,
    ):
        self.latitude = latitude
        self.longitude = longitude

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.latitude is not None:
            result['Latitude'] = self.latitude

        if self.longitude is not None:
            result['Longitude'] = self.longitude

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Latitude') is not None:
            self.latitude = m.get('Latitude')

        if m.get('Longitude') is not None:
            self.longitude = m.get('Longitude')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionOpenUrlAction(DaraModel):
    def __init__(
        self,
        application: str = None,
        description: str = None,
        url: str = None,
        webview_view_mode: str = None,
    ):
        self.application = application
        self.description = description
        self.url = url
        self.webview_view_mode = webview_view_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application is not None:
            result['Application'] = self.application

        if self.description is not None:
            result['Description'] = self.description

        if self.url is not None:
            result['Url'] = self.url

        if self.webview_view_mode is not None:
            result['WebviewViewMode'] = self.webview_view_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Application') is not None:
            self.application = m.get('Application')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('WebviewViewMode') is not None:
            self.webview_view_mode = m.get('WebviewViewMode')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionDialAction(DaraModel):
    def __init__(
        self,
        phone_number: str = None,
    ):
        self.phone_number = phone_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentSuggestionsActionCreateCalendarEventAction(DaraModel):
    def __init__(
        self,
        description: str = None,
        end_time: int = None,
        start_time: int = None,
        title: str = None,
    ):
        self.description = description
        self.end_time = end_time
        self.start_time = start_time
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentMedia(DaraModel):
    def __init__(
        self,
        content_info: main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentMediaContentInfo = None,
        height: str = None,
    ):
        self.content_info = content_info
        self.height = height

    def validate(self):
        if self.content_info:
            self.content_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_info is not None:
            result['ContentInfo'] = self.content_info.to_map()

        if self.height is not None:
            result['Height'] = self.height

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentInfo') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardStandaloneCardCardContentMediaContentInfo()
            self.content_info = temp_model.from_map(m.get('ContentInfo'))

        if m.get('Height') is not None:
            self.height = m.get('Height')

        return self

class SendRcsMessageRequestContentRichCardStandaloneCardCardContentMediaContentInfo(DaraModel):
    def __init__(
        self,
        file_url: str = None,
        thumbnail_url: str = None,
    ):
        self.file_url = file_url
        self.thumbnail_url = thumbnail_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.thumbnail_url is not None:
            result['ThumbnailUrl'] = self.thumbnail_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('ThumbnailUrl') is not None:
            self.thumbnail_url = m.get('ThumbnailUrl')

        return self

class SendRcsMessageRequestContentRichCardCarouselCard(DaraModel):
    def __init__(
        self,
        card_contents: List[main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContents] = None,
        card_width: str = None,
    ):
        self.card_contents = card_contents
        self.card_width = card_width

    def validate(self):
        if self.card_contents:
            for v1 in self.card_contents:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CardContents'] = []
        if self.card_contents is not None:
            for k1 in self.card_contents:
                result['CardContents'].append(k1.to_map() if k1 else None)

        if self.card_width is not None:
            result['CardWidth'] = self.card_width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.card_contents = []
        if m.get('CardContents') is not None:
            for k1 in m.get('CardContents'):
                temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContents()
                self.card_contents.append(temp_model.from_map(k1))

        if m.get('CardWidth') is not None:
            self.card_width = m.get('CardWidth')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContents(DaraModel):
    def __init__(
        self,
        description: str = None,
        media: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsMedia = None,
        suggestions: List[main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestions] = None,
        title: str = None,
    ):
        self.description = description
        self.media = media
        self.suggestions = suggestions
        self.title = title

    def validate(self):
        if self.media:
            self.media.validate()
        if self.suggestions:
            for v1 in self.suggestions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.media is not None:
            result['Media'] = self.media.to_map()

        result['Suggestions'] = []
        if self.suggestions is not None:
            for k1 in self.suggestions:
                result['Suggestions'].append(k1.to_map() if k1 else None)

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Media') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsMedia()
            self.media = temp_model.from_map(m.get('Media'))

        self.suggestions = []
        if m.get('Suggestions') is not None:
            for k1 in m.get('Suggestions'):
                temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestions()
                self.suggestions.append(temp_model.from_map(k1))

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestions(DaraModel):
    def __init__(
        self,
        action: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsAction = None,
        reply: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsReply = None,
        suggestion_display: str = None,
    ):
        self.action = action
        self.reply = reply
        self.suggestion_display = suggestion_display

    def validate(self):
        if self.action:
            self.action.validate()
        if self.reply:
            self.reply.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action.to_map()

        if self.reply is not None:
            result['Reply'] = self.reply.to_map()

        if self.suggestion_display is not None:
            result['SuggestionDisplay'] = self.suggestion_display

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsAction()
            self.action = temp_model.from_map(m.get('Action'))

        if m.get('Reply') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsReply()
            self.reply = temp_model.from_map(m.get('Reply'))

        if m.get('SuggestionDisplay') is not None:
            self.suggestion_display = m.get('SuggestionDisplay')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsReply(DaraModel):
    def __init__(
        self,
        postback_data: str = None,
        text: str = None,
    ):
        self.postback_data = postback_data
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.postback_data is not None:
            result['PostbackData'] = self.postback_data

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PostbackData') is not None:
            self.postback_data = m.get('PostbackData')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsAction(DaraModel):
    def __init__(
        self,
        create_calendar_event_action: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionCreateCalendarEventAction = None,
        dial_action: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionDialAction = None,
        fallback_url: str = None,
        open_url_action: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionOpenUrlAction = None,
        postback_data: str = None,
        share_location_action: Dict[str, Any] = None,
        text: str = None,
        view_location_action: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionViewLocationAction = None,
    ):
        self.create_calendar_event_action = create_calendar_event_action
        self.dial_action = dial_action
        self.fallback_url = fallback_url
        self.open_url_action = open_url_action
        self.postback_data = postback_data
        self.share_location_action = share_location_action
        self.text = text
        self.view_location_action = view_location_action

    def validate(self):
        if self.create_calendar_event_action:
            self.create_calendar_event_action.validate()
        if self.dial_action:
            self.dial_action.validate()
        if self.open_url_action:
            self.open_url_action.validate()
        if self.view_location_action:
            self.view_location_action.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_calendar_event_action is not None:
            result['CreateCalendarEventAction'] = self.create_calendar_event_action.to_map()

        if self.dial_action is not None:
            result['DialAction'] = self.dial_action.to_map()

        if self.fallback_url is not None:
            result['FallbackUrl'] = self.fallback_url

        if self.open_url_action is not None:
            result['OpenUrlAction'] = self.open_url_action.to_map()

        if self.postback_data is not None:
            result['PostbackData'] = self.postback_data

        if self.share_location_action is not None:
            result['ShareLocationAction'] = self.share_location_action

        if self.text is not None:
            result['Text'] = self.text

        if self.view_location_action is not None:
            result['ViewLocationAction'] = self.view_location_action.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateCalendarEventAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionCreateCalendarEventAction()
            self.create_calendar_event_action = temp_model.from_map(m.get('CreateCalendarEventAction'))

        if m.get('DialAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionDialAction()
            self.dial_action = temp_model.from_map(m.get('DialAction'))

        if m.get('FallbackUrl') is not None:
            self.fallback_url = m.get('FallbackUrl')

        if m.get('OpenUrlAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionOpenUrlAction()
            self.open_url_action = temp_model.from_map(m.get('OpenUrlAction'))

        if m.get('PostbackData') is not None:
            self.postback_data = m.get('PostbackData')

        if m.get('ShareLocationAction') is not None:
            self.share_location_action = m.get('ShareLocationAction')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('ViewLocationAction') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionViewLocationAction()
            self.view_location_action = temp_model.from_map(m.get('ViewLocationAction'))

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionViewLocationAction(DaraModel):
    def __init__(
        self,
        label: str = None,
        lat_long: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionViewLocationActionLatLong = None,
        query: str = None,
    ):
        self.label = label
        self.lat_long = lat_long
        self.query = query

    def validate(self):
        if self.lat_long:
            self.lat_long.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label is not None:
            result['Label'] = self.label

        if self.lat_long is not None:
            result['LatLong'] = self.lat_long.to_map()

        if self.query is not None:
            result['Query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('LatLong') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionViewLocationActionLatLong()
            self.lat_long = temp_model.from_map(m.get('LatLong'))

        if m.get('Query') is not None:
            self.query = m.get('Query')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionViewLocationActionLatLong(DaraModel):
    def __init__(
        self,
        latitude: float = None,
        longitude: float = None,
    ):
        self.latitude = latitude
        self.longitude = longitude

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.latitude is not None:
            result['Latitude'] = self.latitude

        if self.longitude is not None:
            result['Longitude'] = self.longitude

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Latitude') is not None:
            self.latitude = m.get('Latitude')

        if m.get('Longitude') is not None:
            self.longitude = m.get('Longitude')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionOpenUrlAction(DaraModel):
    def __init__(
        self,
        application: str = None,
        description: str = None,
        url: str = None,
        webview_view_mode: str = None,
    ):
        self.application = application
        self.description = description
        self.url = url
        self.webview_view_mode = webview_view_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application is not None:
            result['Application'] = self.application

        if self.description is not None:
            result['Description'] = self.description

        if self.url is not None:
            result['Url'] = self.url

        if self.webview_view_mode is not None:
            result['WebviewViewMode'] = self.webview_view_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Application') is not None:
            self.application = m.get('Application')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('WebviewViewMode') is not None:
            self.webview_view_mode = m.get('WebviewViewMode')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionDialAction(DaraModel):
    def __init__(
        self,
        phone_number: str = None,
    ):
        self.phone_number = phone_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsSuggestionsActionCreateCalendarEventAction(DaraModel):
    def __init__(
        self,
        description: str = None,
        end_time: int = None,
        start_time: int = None,
        title: str = None,
    ):
        self.description = description
        self.end_time = end_time
        self.start_time = start_time
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsMedia(DaraModel):
    def __init__(
        self,
        content_info: main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsMediaContentInfo = None,
        height: str = None,
    ):
        self.content_info = content_info
        self.height = height

    def validate(self):
        if self.content_info:
            self.content_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_info is not None:
            result['ContentInfo'] = self.content_info.to_map()

        if self.height is not None:
            result['Height'] = self.height

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentInfo') is not None:
            temp_model = main_models.SendRcsMessageRequestContentRichCardCarouselCardCardContentsMediaContentInfo()
            self.content_info = temp_model.from_map(m.get('ContentInfo'))

        if m.get('Height') is not None:
            self.height = m.get('Height')

        return self

class SendRcsMessageRequestContentRichCardCarouselCardCardContentsMediaContentInfo(DaraModel):
    def __init__(
        self,
        file_url: str = None,
        thumbnail_url: str = None,
    ):
        self.file_url = file_url
        self.thumbnail_url = thumbnail_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.thumbnail_url is not None:
            result['ThumbnailUrl'] = self.thumbnail_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('ThumbnailUrl') is not None:
            self.thumbnail_url = m.get('ThumbnailUrl')

        return self

class SendRcsMessageRequestContentMedia(DaraModel):
    def __init__(
        self,
        content_info: main_models.SendRcsMessageRequestContentMediaContentInfo = None,
        height: str = None,
    ):
        self.content_info = content_info
        self.height = height

    def validate(self):
        if self.content_info:
            self.content_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_info is not None:
            result['ContentInfo'] = self.content_info.to_map()

        if self.height is not None:
            result['Height'] = self.height

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentInfo') is not None:
            temp_model = main_models.SendRcsMessageRequestContentMediaContentInfo()
            self.content_info = temp_model.from_map(m.get('ContentInfo'))

        if m.get('Height') is not None:
            self.height = m.get('Height')

        return self

class SendRcsMessageRequestContentMediaContentInfo(DaraModel):
    def __init__(
        self,
        file_url: str = None,
        thumbnail_url: str = None,
    ):
        self.file_url = file_url
        self.thumbnail_url = thumbnail_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.thumbnail_url is not None:
            result['ThumbnailUrl'] = self.thumbnail_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('ThumbnailUrl') is not None:
            self.thumbnail_url = m.get('ThumbnailUrl')

        return self

