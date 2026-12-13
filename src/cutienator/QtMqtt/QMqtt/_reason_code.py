"""
ReasonCode is the enumerating class of 'QMqtt::ReasonCode' of Qt, which Qt
writes in the namespace 'QMqtt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ReasonCode(CuteNum, scoped=True, inside='QMqtt'):
  """
  The enum 'QMqtt::ReasonCode' of Qt, with the 35 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Success = Kee[int](0)
  SubscriptionQoSLevel0 = Kee[int](0)
  SubscriptionQoSLevel1 = Kee[int](1)
  SubscriptionQoSLevel2 = Kee[int](2)
  NoMatchingSubscriber = Kee[int](16)
  NoSubscriptionExisted = Kee[int](17)
  ContinueAuthentication = Kee[int](24)
  ReAuthenticate = Kee[int](25)
  UnspecifiedError = Kee[int](128)
  MalformedPacket = Kee[int](129)
  ProtocolError = Kee[int](130)
  ImplementationSpecificError = Kee[int](131)
  UnsupportedProtocolVersion = Kee[int](132)
  InvalidClientId = Kee[int](133)
  InvalidUserNameOrPassword = Kee[int](134)
  NotAuthorized = Kee[int](135)
  ServerNotAvailable = Kee[int](136)
  ServerBusy = Kee[int](137)
  ClientBanned = Kee[int](138)
  InvalidAuthenticationMethod = Kee[int](140)
  InvalidTopicFilter = Kee[int](143)
  InvalidTopicName = Kee[int](144)
  MessageIdInUse = Kee[int](145)
  MessageIdNotFound = Kee[int](146)
  PacketTooLarge = Kee[int](149)
  QuotaExceeded = Kee[int](151)
  InvalidPayloadFormat = Kee[int](153)
  RetainNotSupported = Kee[int](154)
  QoSNotSupported = Kee[int](155)
  UseAnotherServer = Kee[int](156)
  ServerMoved = Kee[int](157)
  SharedSubscriptionsNotSupported = Kee[int](158)
  ExceededConnectionRate = Kee[int](159)
  SubscriptionIdsNotSupported = Kee[int](161)
  WildCardSubscriptionsNotSupported = Kee[int](162)
