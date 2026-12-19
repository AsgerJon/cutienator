"""
Check: a class of a program built on QDBusInterface, with signals and
slots of its own, still has Qt and QML find what the other program offers
(the ledger's P131). The other program is the bus itself,
'org.freedesktop.DBus'. Run under a session bus of its own:

  QT_QPA_PLATFORM=offscreen PYTHONPATH=src taskset -c 7 \
    dbus-run-session -- python -B tests/d_bus_p131_check.py

1. The methods and signals of the bus are in the method list of the
   object, beside the signal of the program; QML calls a method of the
   bus and reads a property of it.
2. The signal of the program is emitted and heard, and a slot of the
   program is called from QML.
3. A signal of the bus is heard in QML through Qt.
4. Interfaces with no name, each with a method list Qt makes for it
   alone, made and removed in turn: the signal of each is right.
5. An interface to nobody, and a class built on a class.

TestLedgerP131Telling runs it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time
from typing import Any, List

from cutienator.cute import Signal, Slot
from cutienator.QtCore import QCoreApplication, QEvent, QUrl
from cutienator.QtDBus import QDBusConnection, QDBusInterface
from cutienator.QtQml import QQmlComponent, QQmlEngine

checks = []  # type: List[bool]
SERVICE = 'org.freedesktop.DBus'
PATH = '/org/freedesktop/DBus'
kept = []  # type: List[Any]


def check(name: str, ok: Any, info: Any = '') -> None:
  """Notes a check and prints it."""
  checks.append(bool(ok))
  print('%-4s %s %s' % ('ok' if ok else 'FAIL', name, info), flush=True)


def pump(seconds: float) -> None:
  """Lets Qt's loop run for a time."""
  began = time.time()
  while time.time() - began < seconds:
    QCoreApplication.processEvents()
    time.sleep(0.01)


def make(text: str, **names: Any) -> Any:
  """The object of a QML text, with objects handed over."""
  engine = QQmlEngine()
  for name, held in names.items():
    engine.rootContext().setContextProperty(name, held)
  component = QQmlComponent(engine)
  component.setData(('import QtQml\n%s' % text).encode(), QUrl())
  if component.isError():
    raise RuntimeError(component.errorString())
  made = component.create()
  kept.append((engine, component, made))
  return made


class Bus(QDBusInterface):
  """The bus, with a signal and a slot of the program."""
  said = Signal(int)

  @Slot
  def twice(self, number: int) -> int:
    """A slot."""
    return number * 2


class Louder(Bus):
  """Built on a class with a signal."""
  told = Signal(str)


app = QCoreApplication(sys.argv[:1])

#  1. What the bus offers, beside the signal of the program.
bus = Bus(SERVICE, PATH, SERVICE)
meta = bus.metaObject()
check('1. a method of the bus is in the method list',
      meta.indexOfMethod(b'GetId()') >= 0)
check('1. ... and a signal of the bus',
      meta.indexOfSignal(b'NameOwnerChanged(QString,QString,QString)')
      >= 0)
check('1. ... and the signal of the program after them',
      meta.indexOfSignal(b'said(qlonglong)')
      > meta.indexOfMethod(b'GetId()'))
made = make('QtObject { property var i: bus.GetId()\n'
            'property var f: bus.Features\n'
            'property var t: bus.twice(4) }', bus=bus)
check('1. QML calls a method of the bus',
      len(made.property('i').value()) == 32, made.property('i').value())
check('1. QML reads a property of the bus',
      isinstance(made.property('f').value(), list),
      made.property('f').value())

#  2. The signal and the slot of the program.
got = []  # type: List[Any]
bus.said.connect(got.append)
bus.said.emit(5)
check('2. the signal of the program is heard', got == [5], got)
check('2. QML calls the slot of the program',
      made.property('t').value() == 8, made.property('t').value())

#  3. A signal of the bus, through Qt.
heard = make('QtObject { id: top; property string names: ""\n'
             'Component.onCompleted: bus.NameOwnerChanged.connect('
             'function(name, old, now) { top.names += " " + name }) }',
             bus=bus)
QDBusConnection.sessionBus().registerService('org.cutienator.P131')
began = time.time()
while 'P131' not in heard.property('names').value() and (
    time.time() - began < 5):
  pump(0.02)
check('3. a signal of the bus is heard in QML',
      'P131' in heard.property('names').value(),
      heard.property('names').value())

#  4. Interfaces with no name, made and removed in turn.
seen = []  # type: List[Any]
for number in range(6):
  each = Bus(SERVICE, PATH, '')
  got = []
  each.said.connect(got.append)
  each.said.emit(number)
  seen.append((got, each.metaObject().indexOfMethod(b'GetId()') >= 0))
  each.deleteLater()
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
  del each
check('4. each interface with no name has its own signal right',
      seen == [([number], True) for number in range(6)], seen)

#  5. An interface to nobody, and a class built on a class.
nobody = Bus('org.cutienator.NoOne', '/x', 'org.x.Y')
got = []
nobody.said.connect(got.append)
nobody.said.emit(2)
check('5. an interface to nobody has the signal of the program',
      got == [2] and nobody.metaObject().className() == 'Bus', got)
louder = Louder(SERVICE, PATH, SERVICE)
got = []
louder.said.connect(got.append)
louder.told.connect(got.append)
louder.said.emit(1)
louder.told.emit('x')
asked = make('QtObject { property var i: louder.GetId() }', louder=louder)
check('5. a class built on a class has both signals and the bus',
      got == [1, 'x'] and len(asked.property('i').value()) == 32
      and louder.metaObject().className() == 'Louder', got)

print('%d of %d checks pass' % (sum(checks), len(checks)), flush=True)
sys.exit(0 if all(checks) else 1)
