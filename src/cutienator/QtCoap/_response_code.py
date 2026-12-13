"""
ResponseCode is the enumerating class of 'QtCoap::ResponseCode' of Qt, which
Qt writes in the namespace 'QtCoap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class ResponseCode(CuteNum, scoped=True, inside='QtCoap'):
  """
  The enum 'QtCoap::ResponseCode' of Qt, with the 25 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  EmptyMessage = Kee[int](0)
  Created = Kee[int](65)
  Deleted = Kee[int](66)
  Valid = Kee[int](67)
  Changed = Kee[int](68)
  Content = Kee[int](69)
  Continue = Kee[int](95)
  BadRequest = Kee[int](128)
  Unauthorized = Kee[int](129)
  BadOption = Kee[int](130)
  Forbidden = Kee[int](131)
  NotFound = Kee[int](132)
  MethodNotAllowed = Kee[int](133)
  NotAcceptable = Kee[int](134)
  RequestEntityIncomplete = Kee[int](136)
  PreconditionFailed = Kee[int](140)
  RequestEntityTooLarge = Kee[int](141)
  UnsupportedContentFormat = Kee[int](142)
  InternalServerFault = Kee[int](160)
  NotImplemented = Kee[int](161)
  BadGateway = Kee[int](162)
  ServiceUnavailable = Kee[int](163)
  GatewayTimeout = Kee[int](164)
  ProxyingNotSupported = Kee[int](165)
  InvalidCode = Kee[int](255)
