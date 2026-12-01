"""
QDBusPendingCallWatcherHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbuspendingcall_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusPendingCallWatcherHelper to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QDBusError, QDBusMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusError = WAIT['QDBusError']
  QDBusMessage = WAIT['QDBusMessage']


class QDBusPendingCallWatcherHelper(QObject):
  """
  The cute side of Qt's QDBusPendingCallWatcherHelper: a plain Python object
  standing in front of one C++ QDBusPendingCallWatcherHelper.

  It is built on the cute 'QObject', as Qt's QDBusPendingCallWatcherHelper is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusPendingCallWatcherHelper that has a ritual and
  that Python can call so far, 4 names in all: 'metaObject', 'finished',
  'reply', 'error'. None can be made from Python: one comes out of a function
  of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDBusPendingCallWatcherHelper::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QDBusPendingCallWatcherHelper::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 4 leans on
  'QDBusPendingCallWatcherHelper; 2 not a gap.

  What to expect
  --------------

  - The C++ QDBusPendingCallWatcherHelper is created at the first use, not by
    'QDBusPendingCallWatcherHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusPendingCallWatcherHelper.
  - Qt tells when it has removed the C++ QDBusPendingCallWatcherHelper. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDBusPendingCallWatcherHelper that has no cute function
    yet, '__init__', 'add', 'emitSignals', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusPendingCallWatcherHelper'
  #  The signals Qt declares in QDBusPendingCallWatcherHelper, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('finished', 'reply', 'error')

  #  A C++ QDBusPendingCallWatcherHelper Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDBusPendingCallWatcherHelper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QDBusPendingCallWatcherHelper::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallwatcherhelper.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDBusPendingCallWatcherHelper::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QDBusPendingCallWatcherHelper10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QDBusPendingCallWatcherHelper::QDBusPendingCallWatcherHelper()':
    leans on 'QDBusPendingCallWatcherHelper::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusPendingCallWatcherHelper.__init__' has no cute function yet. "
        "Qt's "
        "'QDBusPendingCallWatcherHelper::QDBusPendingCallWatcherHelper()': "
        "leans on "
        "'QDBusPendingCallWatcherHelper::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def finished(self) -> None:
    """
    Calls Qt's 'void QDBusPendingCallWatcherHelper::finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallwatcherhelper.html#finished
    """
    #  void QDBusPendingCallWatcherHelper::finished()
    self.uglySide.call('ritual_ZN29QDBusPendingCallWatcherHelper8finishedEv')

  @overload(QDBusMessage)
  def reply(self, msg: QDBusMessage) -> None:
    """
    Calls Qt's 'void QDBusPendingCallWatcherHelper::reply(const QDBusMessage
    &msg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallwatcherhelper.html#reply

    Parameters
    ----------

    msg : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.
    """
    #  void QDBusPendingCallWatcherHelper::reply(const QDBusMessage &msg)
    self.uglySide.call(
        'ritual_ZN29QDBusPendingCallWatcherHelper5replyERK12QDBusMessage',
        self._valueOf(msg),
    )

  @overload(QDBusError, QDBusMessage)
  def error(self, error: QDBusError, msg: QDBusMessage) -> None:
    """
    Calls Qt's 'void QDBusPendingCallWatcherHelper::error(const QDBusError
    &error, const QDBusMessage &msg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuspendingcallwatcherhelper.html#error

    Parameters
    ----------

    error : QDBusError
      Passed on as a value: Qt reads the C++ QDBusError, which stays Python's
      own.

    msg : QDBusMessage
      Passed on as a value: Qt reads the C++ QDBusMessage, which stays
      Python's own.
    """
    #  void QDBusPendingCallWatcherHelper::error(const QDBusError &error,
    #      const QDBusMessage &msg)
    self.uglySide.call(
        'ritual_ZN29QDBusPendingCallWatcherHelper5errorERK10QDBusErrorRK12Q'
        'DBusMessage',
        self._valueOf(error), self._valueOf(msg),
    )

  @staticmethod
  def add(*__, **_) -> Never:
    """
    Qt's 'void QDBusPendingCallWatcherHelper::add(QDBusPendingCallWatcher
    *watcher)': leans on 'QDBusPendingCallWatcherHelper::staticMetaObject',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusPendingCallWatcherHelper.add' has no cute function yet. Qt's "
        "'void QDBusPendingCallWatcherHelper::add(QDBusPendingCallWatcher "
        "*watcher)': leans on "
        "'QDBusPendingCallWatcherHelper::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def emitSignals(*__, **_) -> Never:
    """
    Qt's 'void QDBusPendingCallWatcherHelper::emitSignals(const QDBusMessage
    &replyMessage, const QDBusMessage &sentMessage)': leans on
    'QDBusPendingCallWatcherHelper::error(QDBusError const&, QDBusMessage
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusPendingCallWatcherHelper.emitSignals' has no cute function "
        "yet. Qt's 'void QDBusPendingCallWatcherHelper::emitSignals(const "
        "QDBusMessage &replyMessage, const QDBusMessage &sentMessage)': "
        "leans on 'QDBusPendingCallWatcherHelper::error(QDBusError const&, "
        "QDBusMessage const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")
