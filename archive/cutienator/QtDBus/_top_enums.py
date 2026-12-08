"""
The 1 enums Qt writes at the top of QtDBus, inside no class and no namespace,
each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class ThreadAction(CuteNum):
  """The enum 'ThreadAction' of Qt, with the 26 names Qt gives in it."""

  ConnectAction = Kee[int](0)
  DisconnectAction = Kee[int](1)
  RegisterObjectAction = Kee[int](2)
  UnregisterObjectAction = Kee[int](3)
  ObjectRegisteredAtAction = Kee[int](4)
  CloseConnectionAction = Kee[int](10)
  ObjectDestroyedAction = Kee[int](11)
  RelaySignalAction = Kee[int](12)
  HandleObjectCallAction = Kee[int](13)
  HandleSignalAction = Kee[int](14)
  ConnectRelayAction = Kee[int](15)
  DisconnectRelayAction = Kee[int](16)
  FindMetaObject1Action = Kee[int](17)
  FindMetaObject2Action = Kee[int](18)
  RegisterServiceAction = Kee[int](19)
  UnregisterServiceAction = Kee[int](20)
  UpdateSignalHookOwnerAction = Kee[int](21)
  HandleObjectCallPostEventAction = Kee[int](22)
  HandleObjectCallSemaphoreAction = Kee[int](23)
  DoDispatchAction = Kee[int](24)
  SetDispatchEnabledAction = Kee[int](25)
  MessageResultReceivedAction = Kee[int](26)
  ActivateSignalAction = Kee[int](27)
  PendingCallBlockAction = Kee[int](28)
  SendMessageAction = Kee[int](29)
  HuntAndEmitAction = Kee[int](30)
