"""
StatusCode is the enumerating class of 'QtGrpc::StatusCode' of Qt, which Qt
writes in the namespace 'QtGrpc'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class StatusCode(CuteNum, scoped=True, inside='QtGrpc'):
  """
  The enum 'QtGrpc::StatusCode' of Qt, with the 17 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Ok = Kee[int](0)
  Cancelled = Kee[int](1)
  Unknown = Kee[int](2)
  InvalidArgument = Kee[int](3)
  DeadlineExceeded = Kee[int](4)
  NotFound = Kee[int](5)
  AlreadyExists = Kee[int](6)
  PermissionDenied = Kee[int](7)
  ResourceExhausted = Kee[int](8)
  FailedPrecondition = Kee[int](9)
  Aborted = Kee[int](10)
  OutOfRange = Kee[int](11)
  Unimplemented = Kee[int](12)
  Internal = Kee[int](13)
  Unavailable = Kee[int](14)
  DataLoss = Kee[int](15)
  Unauthenticated = Kee[int](16)
