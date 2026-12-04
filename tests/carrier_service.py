"""
A service for TestDBusBridge, run as a program of its own: it puts an
object on the carrier, on a connection never connected to D-Bus, under
the name the test gives, prints READY, and serves until its 'Quit' is
called or a minute is gone. Also an object that asks QDBusContext
about the call it answers, and an adaptor of a plain QObject.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time
from typing import List, Tuple

from cutienator.cute import Property, Signal, Slot, qint32, quint8, quint32
from cutienator.QtCore import QCoreApplication, QList, QObject, QTimer
from cutienator.QtCore import QVariant
from cutienator.QtDBus import (QDBusAbstractAdaptor, QDBusConnection,
                               QDBusContext, QDBusObjectPath)

app = QCoreApplication([])
bus = QDBusConnection(sys.argv[1])
stop = []


class Notes(QObject, **{'D-Bus Interface': 'org.cutienator.Notes'}):
  """Sized numbers, structs, object paths, several values, properties
  and a signal."""
  noted = Signal(quint32, str)

  @Slot
  def Notify(self, app: str, replaces: quint32) -> quint32:
    self.noted.emit(quint32(7), app)
    return quint32(7)

  @Slot
  def GetServerInformation(self) -> Tuple[str, str, str, str]:
    return ('cutienator', 'cutienator', '1', '1.2')

  @Slot
  def Icons(self) -> List[Tuple[qint32, qint32, bytes]]:
    return [(2, 1, b'\x01\x02'), (1, 1, b'\x03')]

  @Slot
  def Track(self) -> QDBusObjectPath:
    return QDBusObjectPath('/org/cutienator/track/1')

  @Slot
  def TakeStruct(self, pair: Tuple[str, quint8]) -> str:
    return '%s:%d' % pair

  @Slot
  def Broken(self) -> int:
    return 'not a number'

  @Slot
  def Quit(self) -> None:
    stop.append(True)

  @Property(float)
  def Volume(self) -> float:
    return getattr(self, 'loudness', 0.5)

  @Volume.setter
  def Volume(self, value: float) -> None:
    self.loudness = value

  @Property(dict)
  def Metadata(self) -> dict:
    return {'mpris:trackid': QDBusObjectPath('/org/cutienator/track/1'),
            'mpris:length': 180000000, 'xesam:artist': ['Someone']}


class Context(QObject, QDBusContext,
              **{'D-Bus Interface': 'org.cutienator.Context'}):
  """Asks QDBusContext about the call it answers."""

  @Slot
  def Who(self) -> str:
    return '%s %s' % (self.calledFromDBus(), self.message().service())

  @Slot
  def Fail(self) -> str:
    self.sendErrorReply('org.cutienator.Error.Nope', 'not today')
    return 'not sent'

  @Slot
  def Later(self, number: int) -> int:
    self.setDelayedReply(True)
    connection, message = self.connection(), self.message()
    QTimer.singleShot(100, lambda: connection.send(message.createReply(
        QList[QVariant]([QVariant(number + 1)]))))
    return 0


class Adaptor(QDBusAbstractAdaptor,
              **{'D-Bus Interface': 'org.cutienator.Adapted'}):
  """The adaptor of a plain QObject."""

  @Slot
  def Hello(self, name: str) -> str:
    return 'hi %s from %s' % (name, type(self.parent()).__name__)


notes = Notes()
context = Context()
plain = QObject()
adaptor = Adaptor(plain)
assert not bus.isConnected()
assert bus.registerService(sys.argv[2])
assert bus.registerObject('/notes', notes,
                          QDBusConnection.RegisterOption.ExportAllContents)
assert bus.registerObject('/context', context,
                          QDBusConnection.RegisterOption.ExportAllSlots)
assert bus.registerObject('/plain', plain)
print('READY', flush=True)
began = time.time()
while not stop and time.time() - began < 60:
  try:
    QCoreApplication.processEvents()
  except TypeError as typeError:
    #  The slot 'Broken' raises here, as a program's own error.
    print('RAISED', typeError, flush=True)
  time.sleep(0.002)
bus.unregisterService(sys.argv[2])
