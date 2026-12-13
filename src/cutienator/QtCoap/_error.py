"""
Error is the enumerating class of 'QtCoap::Error' of Qt, which Qt writes in
the namespace 'QtCoap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class Error(CuteNum, scoped=True, inside='QtCoap'):
  """
  The enum 'QtCoap::Error' of Qt, with the 22 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Ok = Kee[int](0)
  HostNotFound = Kee[int](1)
  AddressInUse = Kee[int](2)
  TimeOut = Kee[int](3)
  BadRequest = Kee[int](4)
  Unauthorized = Kee[int](5)
  BadOption = Kee[int](6)
  Forbidden = Kee[int](7)
  NotFound = Kee[int](8)
  MethodNotAllowed = Kee[int](9)
  NotAcceptable = Kee[int](10)
  RequestEntityIncomplete = Kee[int](11)
  PreconditionFailed = Kee[int](12)
  RequestEntityTooLarge = Kee[int](13)
  UnsupportedContentFormat = Kee[int](14)
  InternalServerFault = Kee[int](15)
  NotImplemented = Kee[int](16)
  BadGateway = Kee[int](17)
  ServiceUnavailable = Kee[int](18)
  GatewayTimeout = Kee[int](19)
  ProxyingNotSupported = Kee[int](20)
  Unknown = Kee[int](21)
