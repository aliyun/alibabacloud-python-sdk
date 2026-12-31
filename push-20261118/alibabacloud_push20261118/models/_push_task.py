# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_push20261118 import models as main_models
from darabonba.model import DaraModel

class PushTask(DaraModel):
    def __init__(
        self,
        action: str = None,
        message: main_models.PushTaskMessage = None,
        notification: main_models.PushTaskNotification = None,
        options: main_models.PushTaskOptions = None,
        target: main_models.PushTaskTarget = None,
    ):
        # 推送任务的执行方式。取值：PUSH_IMMEDIATELY（立即推送）、SCHEDULED_PUSH（定时推送）、CREATE_CONTINUOUS_PUSH（创建持续推送任务）、CONTINUOUS_PUSH（持续推送追加目标）。
        self.action = action
        # 应用内透传消息配置，送达终端后由客户端 SDK 回调应用逻辑，系统不自动弹出通知栏。
        self.message = message
        # 系统通知栏展示文案及 iOS、Android 各平台扩展参数。
        self.notification = notification
        # 推送通道范围、定时与过期时间及批次号配置。
        self.options = options
        # 推送目标设备或人群的筛选条件。
        self.target = target

    def validate(self):
        if self.message:
            self.message.validate()
        if self.notification:
            self.notification.validate()
        if self.options:
            self.options.validate()
        if self.target:
            self.target.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        if self.message is not None:
            result['Message'] = self.message.to_map()

        if self.notification is not None:
            result['Notification'] = self.notification.to_map()

        if self.options is not None:
            result['Options'] = self.options.to_map()

        if self.target is not None:
            result['Target'] = self.target.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        if m.get('Message') is not None:
            temp_model = main_models.PushTaskMessage()
            self.message = temp_model.from_map(m.get('Message'))

        if m.get('Notification') is not None:
            temp_model = main_models.PushTaskNotification()
            self.notification = temp_model.from_map(m.get('Notification'))

        if m.get('Options') is not None:
            temp_model = main_models.PushTaskOptions()
            self.options = temp_model.from_map(m.get('Options'))

        if m.get('Target') is not None:
            temp_model = main_models.PushTaskTarget()
            self.target = temp_model.from_map(m.get('Target'))

        return self

class PushTaskTarget(DaraModel):
    def __init__(
        self,
        platform: str = None,
        type: str = None,
        value: str = None,
    ):
        # 目标设备的操作系统平台，支持 ANDROID、IOS、ALL。
        self.platform = platform
        # 目标维度类型，支持 DEVICE（按设备）、ACCOUNT（按账号）、TAG（按标签）、ALL（全量设备）、FILE（按上传文件，当前支持 DEVICE,<fileKey>）等。
        self.type = type
        # 目标匹配值。DEVICE 或 ACCOUNT 时为英文逗号分隔标识列表；TAG 时为标签条件；FILE 时为 DEVICE,<fileKey>；ALL 时可留空。
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.platform is not None:
            result['Platform'] = self.platform

        if self.type is not None:
            result['Type'] = self.type

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class PushTaskOptions(DaraModel):
    def __init__(
        self,
        expire_time: str = None,
        job_key: str = None,
        message_id: int = None,
        push_time: str = None,
        trim: bool = None,
        use_channels: str = None,
    ):
        # 推送任务与离线缓存消息的绝对过期时间，支持 UTC ISO-8601 时间格式或毫秒时间戳字符串。
        self.expire_time = expire_time
        # 调用方自定义的业务任务批次追踪标识。
        self.job_key = job_key
        # 可选的自定义正整数消息标识，未指定时由服务端自动生成。
        self.message_id = message_id
        # 定时推送任务的计划触发时间，支持 UTC ISO-8601 时间格式或毫秒时间戳字符串。
        self.push_time = push_time
        # 当通知内容超出厂商或 APNs 字节上限时是否自动截断正文。
        self.trim = trim
        # 限定允许使用的推送通道，多个通道以英文逗号分隔，如 FCM,HUAWEI,APNS,LINK。
        self.use_channels = use_channels

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.job_key is not None:
            result['JobKey'] = self.job_key

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.push_time is not None:
            result['PushTime'] = self.push_time

        if self.trim is not None:
            result['Trim'] = self.trim

        if self.use_channels is not None:
            result['UseChannels'] = self.use_channels

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('JobKey') is not None:
            self.job_key = m.get('JobKey')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('PushTime') is not None:
            self.push_time = m.get('PushTime')

        if m.get('Trim') is not None:
            self.trim = m.get('Trim')

        if m.get('UseChannels') is not None:
            self.use_channels = m.get('UseChannels')

        return self

class PushTaskNotification(DaraModel):
    def __init__(
        self,
        android: main_models.PushTaskNotificationAndroid = None,
        body: str = None,
        ios: main_models.PushTaskNotificationIos = None,
        title: str = None,
    ):
        # Android 平台通知栏展示样式、角标及各通道行为配置。
        self.android = android
        # 客户端系统通知栏展示的正文内容。
        self.body = body
        # iOS 平台（APNs）通知栏样式、角标、静默推送与实时活动配置。
        self.ios = ios
        # 客户端系统通知栏展示的主标题。
        self.title = title

    def validate(self):
        if self.android:
            self.android.validate()
        if self.ios:
            self.ios.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.android is not None:
            result['Android'] = self.android.to_map()

        if self.body is not None:
            result['Body'] = self.body

        if self.ios is not None:
            result['Ios'] = self.ios.to_map()

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Android') is not None:
            temp_model = main_models.PushTaskNotificationAndroid()
            self.android = temp_model.from_map(m.get('Android'))

        if m.get('Body') is not None:
            self.body = m.get('Body')

        if m.get('Ios') is not None:
            temp_model = main_models.PushTaskNotificationIos()
            self.ios = temp_model.from_map(m.get('Ios'))

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class PushTaskNotificationIos(DaraModel):
    def __init__(
        self,
        apns_env: str = None,
        badge: int = None,
        badge_auto_increment: bool = None,
        category: str = None,
        collapse_id: str = None,
        ext_parameters: str = None,
        interruption_level: str = None,
        live_activity: main_models.PushTaskNotificationIosLiveActivity = None,
        music: str = None,
        mutable: bool = None,
        relevance_score: float = None,
        silent: bool = None,
        subtitle: str = None,
        thread_id: str = None,
    ):
        # iOS 推送目标环境，支持 PRODUCT（生产环境）与 DEV（沙箱开发环境）。
        self.apns_env = apns_env
        # 设置 iOS 应用图标右上角显示的固定角标数值，0 表示清除角标。
        self.badge = badge
        # 是否由服务端自动对该设备的角标计数加 1。
        self.badge_auto_increment = badge_auto_increment
        # 关联客户端注册的 UNNotificationCategory 标识，用于展示快捷交互按钮。
        self.category = category
        # 对应 APNs apns-collapse-id 请求头，相同标识的新通知会替换通知栏中的旧通知。
        self.collapse_id = collapse_id
        # 随 APNs 载荷下发给客户端的自定义键值对，格式为 JSON 对象字符串。
        self.ext_parameters = ext_parameters
        # iOS 15 及以上通知中断级别，支持 passive、active、time-sensitive、critical。
        self.interruption_level = interruption_level
        # iOS 锁屏与灵动岛实时活动（Live Activity）推送配置。
        self.live_activity = live_activity
        # iOS 通知到达时播放的提示音文件名，默认系统提示音填 default。
        self.music = music
        # 是否开启 Notification Service Extension（mutable-content=1）以支持客户端富媒体处理。
        self.mutable = mutable
        # iOS 15 及以上通知摘要排序权重评分，取值范围 0.0 至 1.0。
        self.relevance_score = relevance_score
        # 是否发送 APNs 静默后台通知（content-available=1）。
        self.silent = silent
        # iOS 通知栏标题下方展示的副标题文本。
        self.subtitle = subtitle
        # iOS 通知中心按会话聚合分组展示的 thread-id。
        self.thread_id = thread_id

    def validate(self):
        if self.live_activity:
            self.live_activity.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apns_env is not None:
            result['ApnsEnv'] = self.apns_env

        if self.badge is not None:
            result['Badge'] = self.badge

        if self.badge_auto_increment is not None:
            result['BadgeAutoIncrement'] = self.badge_auto_increment

        if self.category is not None:
            result['Category'] = self.category

        if self.collapse_id is not None:
            result['CollapseId'] = self.collapse_id

        if self.ext_parameters is not None:
            result['ExtParameters'] = self.ext_parameters

        if self.interruption_level is not None:
            result['InterruptionLevel'] = self.interruption_level

        if self.live_activity is not None:
            result['LiveActivity'] = self.live_activity.to_map()

        if self.music is not None:
            result['Music'] = self.music

        if self.mutable is not None:
            result['Mutable'] = self.mutable

        if self.relevance_score is not None:
            result['RelevanceScore'] = self.relevance_score

        if self.silent is not None:
            result['Silent'] = self.silent

        if self.subtitle is not None:
            result['Subtitle'] = self.subtitle

        if self.thread_id is not None:
            result['ThreadId'] = self.thread_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApnsEnv') is not None:
            self.apns_env = m.get('ApnsEnv')

        if m.get('Badge') is not None:
            self.badge = m.get('Badge')

        if m.get('BadgeAutoIncrement') is not None:
            self.badge_auto_increment = m.get('BadgeAutoIncrement')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('CollapseId') is not None:
            self.collapse_id = m.get('CollapseId')

        if m.get('ExtParameters') is not None:
            self.ext_parameters = m.get('ExtParameters')

        if m.get('InterruptionLevel') is not None:
            self.interruption_level = m.get('InterruptionLevel')

        if m.get('LiveActivity') is not None:
            temp_model = main_models.PushTaskNotificationIosLiveActivity()
            self.live_activity = temp_model.from_map(m.get('LiveActivity'))

        if m.get('Music') is not None:
            self.music = m.get('Music')

        if m.get('Mutable') is not None:
            self.mutable = m.get('Mutable')

        if m.get('RelevanceScore') is not None:
            self.relevance_score = m.get('RelevanceScore')

        if m.get('Silent') is not None:
            self.silent = m.get('Silent')

        if m.get('Subtitle') is not None:
            self.subtitle = m.get('Subtitle')

        if m.get('ThreadId') is not None:
            self.thread_id = m.get('ThreadId')

        return self

class PushTaskNotificationIosLiveActivity(DaraModel):
    def __init__(
        self,
        attributes: str = None,
        attributes_type: str = None,
        content_state: str = None,
        dismissal_date: int = None,
        event: str = None,
        id: str = None,
        stale_date: int = None,
    ):
        # 创建实时活动（start）时传入的静态属性 JSON 对象字符串。
        self.attributes = attributes
        # 客户端定义的 ActivityAttributes 结构体名称，创建实时活动（start）时使用。
        self.attributes_type = attributes_type
        # 更新或结束实时活动时的动态状态（content-state）JSON 对象字符串。
        self.content_state = content_state
        # 结束实时活动后从锁屏界面自动移除的 Unix 秒级时间戳。
        self.dismissal_date = dismissal_date
        # 实时活动生命周期事件类型，支持 start（创建）、update（更新）、end（结束）。
        self.event = event
        # 标识单个实时活动实例的业务唯一 ID。
        self.id = id
        # 标记当前实时活动状态已陈旧的 Unix 秒级时间戳。
        self.stale_date = stale_date

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['Attributes'] = self.attributes

        if self.attributes_type is not None:
            result['AttributesType'] = self.attributes_type

        if self.content_state is not None:
            result['ContentState'] = self.content_state

        if self.dismissal_date is not None:
            result['DismissalDate'] = self.dismissal_date

        if self.event is not None:
            result['Event'] = self.event

        if self.id is not None:
            result['Id'] = self.id

        if self.stale_date is not None:
            result['StaleDate'] = self.stale_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Attributes') is not None:
            self.attributes = m.get('Attributes')

        if m.get('AttributesType') is not None:
            self.attributes_type = m.get('AttributesType')

        if m.get('ContentState') is not None:
            self.content_state = m.get('ContentState')

        if m.get('DismissalDate') is not None:
            self.dismissal_date = m.get('DismissalDate')

        if m.get('Event') is not None:
            self.event = m.get('Event')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('StaleDate') is not None:
            self.stale_date = m.get('StaleDate')

        return self

class PushTaskNotificationAndroid(DaraModel):
    def __init__(
        self,
        badge_activity: str = None,
        badge_add_num: int = None,
        badge_set_num: int = None,
        channel_id: str = None,
        ext_parameters: str = None,
        group_id: str = None,
        image_url: str = None,
        inbox_content: List[str] = None,
        music: str = None,
        notify_id: int = None,
        options: main_models.PushTaskNotificationAndroidOptions = None,
        picture_url: str = None,
        render_style: str = None,
        test_message: bool = None,
        vendor_channel_activity: str = None,
    ):
        # 华为等厂商桌面更新应用角标时关联的应用主入口 Activity 类名。
        self.badge_activity = badge_activity
        # 在 Android 桌面应用图标当前角标数基础上累加的数值。
        self.badge_add_num = badge_add_num
        # 直接设置 Android 桌面应用图标角标显示的数字。
        self.badge_set_num = badge_set_num
        # Android 8.0 及以上客户端注册的 NotificationChannel ID。
        self.channel_id = channel_id
        # 随通知传递给 Android 客户端的自定义键值 JSON 对象字符串。
        self.ext_parameters = ext_parameters
        # Android 通知栏归组展示的分组标识。
        self.group_id = group_id
        # Android 通知栏右侧大图标（LargeIcon）的 HTTPS 地址。
        self.image_url = image_url
        # 当 RenderStyle 为 MULTI_LINE 时通知栏逐行展示的文本列表。
        self.inbox_content = inbox_content
        # Android 客户端 res/raw 目录下预置的自定义提示音资源名。
        self.music = music
        # Android 客户端通知栏消息 ID，相同 ID 的新通知会覆盖旧通知。
        self.notify_id = notify_id
        # 针对自有长连（Accs）及各 Android 厂商通道的高级差异化参数。
        self.options = options
        # 当 RenderStyle 为 BIG_PICTURE 时展示的大图 HTTPS 地址。
        self.picture_url = picture_url
        # Android 通知栏渲染样式，支持 NORMAL、BIG_TEXT、BIG_PICTURE、MULTI_LINE。
        self.render_style = render_style
        # 是否将该通知标记为厂商通道测试消息。
        self.test_message = test_message
        # Android 离线厂商通道点击通知时唤起的客户端 Activity 完整类名。
        self.vendor_channel_activity = vendor_channel_activity

    def validate(self):
        if self.options:
            self.options.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.badge_activity is not None:
            result['BadgeActivity'] = self.badge_activity

        if self.badge_add_num is not None:
            result['BadgeAddNum'] = self.badge_add_num

        if self.badge_set_num is not None:
            result['BadgeSetNum'] = self.badge_set_num

        if self.channel_id is not None:
            result['ChannelId'] = self.channel_id

        if self.ext_parameters is not None:
            result['ExtParameters'] = self.ext_parameters

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.inbox_content is not None:
            result['InboxContent'] = self.inbox_content

        if self.music is not None:
            result['Music'] = self.music

        if self.notify_id is not None:
            result['NotifyId'] = self.notify_id

        if self.options is not None:
            result['Options'] = self.options.to_map()

        if self.picture_url is not None:
            result['PictureUrl'] = self.picture_url

        if self.render_style is not None:
            result['RenderStyle'] = self.render_style

        if self.test_message is not None:
            result['TestMessage'] = self.test_message

        if self.vendor_channel_activity is not None:
            result['VendorChannelActivity'] = self.vendor_channel_activity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BadgeActivity') is not None:
            self.badge_activity = m.get('BadgeActivity')

        if m.get('BadgeAddNum') is not None:
            self.badge_add_num = m.get('BadgeAddNum')

        if m.get('BadgeSetNum') is not None:
            self.badge_set_num = m.get('BadgeSetNum')

        if m.get('ChannelId') is not None:
            self.channel_id = m.get('ChannelId')

        if m.get('ExtParameters') is not None:
            self.ext_parameters = m.get('ExtParameters')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('InboxContent') is not None:
            self.inbox_content = m.get('InboxContent')

        if m.get('Music') is not None:
            self.music = m.get('Music')

        if m.get('NotifyId') is not None:
            self.notify_id = m.get('NotifyId')

        if m.get('Options') is not None:
            temp_model = main_models.PushTaskNotificationAndroidOptions()
            self.options = temp_model.from_map(m.get('Options'))

        if m.get('PictureUrl') is not None:
            self.picture_url = m.get('PictureUrl')

        if m.get('RenderStyle') is not None:
            self.render_style = m.get('RenderStyle')

        if m.get('TestMessage') is not None:
            self.test_message = m.get('TestMessage')

        if m.get('VendorChannelActivity') is not None:
            self.vendor_channel_activity = m.get('VendorChannelActivity')

        return self

class PushTaskNotificationAndroidOptions(DaraModel):
    def __init__(
        self,
        accs: main_models.PushTaskNotificationAndroidOptionsAccs = None,
        honor: main_models.PushTaskNotificationAndroidOptionsHonor = None,
        huawei: main_models.PushTaskNotificationAndroidOptionsHuawei = None,
        oppo: main_models.PushTaskNotificationAndroidOptionsOppo = None,
    ):
        # Android 自有长连通道在线下发通知时的点击行为与提醒参数。
        self.accs = accs
        # 荣耀 Push 厂商通道专属分类配置。
        self.honor = honor
        # 华为 HMS Push 厂商通道专属分类、回执与实况窗配置。
        self.huawei = huawei
        # OPPO Push 厂商通道专属分类、私信模板与流体云配置。
        self.oppo = oppo

    def validate(self):
        if self.accs:
            self.accs.validate()
        if self.honor:
            self.honor.validate()
        if self.huawei:
            self.huawei.validate()
        if self.oppo:
            self.oppo.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accs is not None:
            result['Accs'] = self.accs.to_map()

        if self.honor is not None:
            result['Honor'] = self.honor.to_map()

        if self.huawei is not None:
            result['Huawei'] = self.huawei.to_map()

        if self.oppo is not None:
            result['Oppo'] = self.oppo.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accs') is not None:
            temp_model = main_models.PushTaskNotificationAndroidOptionsAccs()
            self.accs = temp_model.from_map(m.get('Accs'))

        if m.get('Honor') is not None:
            temp_model = main_models.PushTaskNotificationAndroidOptionsHonor()
            self.honor = temp_model.from_map(m.get('Honor'))

        if m.get('Huawei') is not None:
            temp_model = main_models.PushTaskNotificationAndroidOptionsHuawei()
            self.huawei = temp_model.from_map(m.get('Huawei'))

        if m.get('Oppo') is not None:
            temp_model = main_models.PushTaskNotificationAndroidOptionsOppo()
            self.oppo = temp_model.from_map(m.get('Oppo'))

        return self

class PushTaskNotificationAndroidOptionsOppo(DaraModel):
    def __init__(
        self,
        category: str = None,
        delete_intent_data: str = None,
        intelligent_intent: str = None,
        notify_level: int = None,
        private_content_parameters: str = None,
        private_msg_template_id: str = None,
        private_title_parameters: str = None,
    ):
        # OPPO 通道消息分类标识，如 IM、ACCOUNT、ORDER、CONTENT 等。
        self.category = category
        # 移除或结束 OPPO 流体云卡片展示的数据 JSON 字符串。
        self.delete_intent_data = delete_intent_data
        # OPPO 流体云智能服务意图配置 JSON 字符串。
        self.intelligent_intent = intelligent_intent
        # OPPO 通知提醒方式等级：1（通知栏）、2（通知栏与锁屏）、16（横幅震动铃声强提醒）。
        self.notify_level = notify_level
        # OPPO 私信模板正文变量替换 JSON 对象字符串。
        self.private_content_parameters = private_content_parameters
        # OPPO 开放平台申请通过的私信模板 ID。
        self.private_msg_template_id = private_msg_template_id
        # OPPO 私信模板标题变量替换 JSON 对象字符串。
        self.private_title_parameters = private_title_parameters

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.delete_intent_data is not None:
            result['DeleteIntentData'] = self.delete_intent_data

        if self.intelligent_intent is not None:
            result['IntelligentIntent'] = self.intelligent_intent

        if self.notify_level is not None:
            result['NotifyLevel'] = self.notify_level

        if self.private_content_parameters is not None:
            result['PrivateContentParameters'] = self.private_content_parameters

        if self.private_msg_template_id is not None:
            result['PrivateMsgTemplateId'] = self.private_msg_template_id

        if self.private_title_parameters is not None:
            result['PrivateTitleParameters'] = self.private_title_parameters

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('DeleteIntentData') is not None:
            self.delete_intent_data = m.get('DeleteIntentData')

        if m.get('IntelligentIntent') is not None:
            self.intelligent_intent = m.get('IntelligentIntent')

        if m.get('NotifyLevel') is not None:
            self.notify_level = m.get('NotifyLevel')

        if m.get('PrivateContentParameters') is not None:
            self.private_content_parameters = m.get('PrivateContentParameters')

        if m.get('PrivateMsgTemplateId') is not None:
            self.private_msg_template_id = m.get('PrivateMsgTemplateId')

        if m.get('PrivateTitleParameters') is not None:
            self.private_title_parameters = m.get('PrivateTitleParameters')

        return self

class PushTaskNotificationAndroidOptionsHuawei(DaraModel):
    def __init__(
        self,
        business_type: int = None,
        category: str = None,
        importance: int = None,
        live_notification_payload: str = None,
        receipt_id: str = None,
        urgency: str = None,
    ):
        # 华为通知业务形态：0（普通通知消息）、1（实况窗消息）。
        self.business_type = business_type
        # 华为推送特殊权益消息自分类标识，如 IM、VOIP、TRAVEL 等。
        self.category = category
        # 华为消息分类级别：0（资讯营销类）、1（服务与通讯类）。
        self.importance = importance
        # 华为实况窗通知原始 JSON 字符串负载。
        self.live_notification_payload = live_notification_payload
        # 华为推送控制台配置的下行消息回执项目 ID。
        self.receipt_id = receipt_id
        # 华为通道投递紧急度级别，支持 HIGH 与 NORMAL。
        self.urgency = urgency

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_type is not None:
            result['BusinessType'] = self.business_type

        if self.category is not None:
            result['Category'] = self.category

        if self.importance is not None:
            result['Importance'] = self.importance

        if self.live_notification_payload is not None:
            result['LiveNotificationPayload'] = self.live_notification_payload

        if self.receipt_id is not None:
            result['ReceiptId'] = self.receipt_id

        if self.urgency is not None:
            result['Urgency'] = self.urgency

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessType') is not None:
            self.business_type = m.get('BusinessType')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Importance') is not None:
            self.importance = m.get('Importance')

        if m.get('LiveNotificationPayload') is not None:
            self.live_notification_payload = m.get('LiveNotificationPayload')

        if m.get('ReceiptId') is not None:
            self.receipt_id = m.get('ReceiptId')

        if m.get('Urgency') is not None:
            self.urgency = m.get('Urgency')

        return self

class PushTaskNotificationAndroidOptionsHonor(DaraModel):
    def __init__(
        self,
        importance: int = None,
    ):
        # 荣耀通知重要度分类：0（资讯营销类）、1（服务与通讯类）。
        self.importance = importance

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.importance is not None:
            result['Importance'] = self.importance

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Importance') is not None:
            self.importance = m.get('Importance')

        return self

class PushTaskNotificationAndroidOptionsAccs(DaraModel):
    def __init__(
        self,
        custom_style: int = None,
        notify_type: str = None,
        open_activity: str = None,
        open_type: str = None,
        open_url: str = None,
        priority: int = None,
        thread_id: str = None,
    ):
        # 客户端 SDK 本地注册的自定义通知栏布局编号。
        self.custom_style = custom_style
        # 通知到达时的设备提醒方式：VIBRATE（震动）、SOUND（铃声）、BOTH（震动加铃声）、NONE（静音）。
        self.notify_type = notify_type
        # 当 OpenType 为 ACTIVITY 时拉起的客户端完整 Activity 类名。
        self.open_activity = open_activity
        # 点击通知后的打开方式：APPLICATION（打开应用）、ACTIVITY（打开页面）、URL（打开链接）、NONE（无动作）。
        self.open_type = open_type
        # 当 OpenType 为 URL 时跳转的 HTTP 或 HTTPS 网页地址。
        self.open_url = open_url
        # Android 通知优先级，取值范围 -2 至 2。
        self.priority = priority
        # 客户端通知按会话聚合分组的标识。
        self.thread_id = thread_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_style is not None:
            result['CustomStyle'] = self.custom_style

        if self.notify_type is not None:
            result['NotifyType'] = self.notify_type

        if self.open_activity is not None:
            result['OpenActivity'] = self.open_activity

        if self.open_type is not None:
            result['OpenType'] = self.open_type

        if self.open_url is not None:
            result['OpenUrl'] = self.open_url

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.thread_id is not None:
            result['ThreadId'] = self.thread_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomStyle') is not None:
            self.custom_style = m.get('CustomStyle')

        if m.get('NotifyType') is not None:
            self.notify_type = m.get('NotifyType')

        if m.get('OpenActivity') is not None:
            self.open_activity = m.get('OpenActivity')

        if m.get('OpenType') is not None:
            self.open_type = m.get('OpenType')

        if m.get('OpenUrl') is not None:
            self.open_url = m.get('OpenUrl')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('ThreadId') is not None:
            self.thread_id = m.get('ThreadId')

        return self



class PushTaskMessage(DaraModel):
    def __init__(
        self,
        body: str = None,
        title: str = None,
    ):
        # 应用内透传消息的正文或自定义业务 JSON 字符串。
        self.body = body
        # 应用内透传消息的标题文本。
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            self.body = m.get('Body')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

