"""
QWinOverlappedIoNotifier binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialPort/6.12.0/QtSerialPort/private/qwinoverlappedionotifier_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QWinOverlappedIoNotifier to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDeadlineTimer, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWinOverlappedIoNotifier(QObject):
  """
  The cute side of Qt's QWinOverlappedIoNotifier: a plain Python object
  standing in front of one C++ QWinOverlappedIoNotifier.

  It is built on the cute 'QObject', as Qt's QWinOverlappedIoNotifier is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWinOverlappedIoNotifier that has a ritual and that
  Python can call so far, 10 names in all: 'metaObject', 'tr', 'd_func',
  'setHandle', 'handle', 'setEnabled', 'waitForAnyNotified',
  'waitForNotified', 'notified', '_q_notify'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWinOverlappedIoNotifier::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QWinOverlappedIoNotifier::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QWinOverlappedIoNotifierPrivate
    *QWinOverlappedIoNotifier::d_func() const': takes in Python what
    'QWinOverlappedIoNotifierPrivate *QWinOverlappedIoNotifier::d_func()'
    takes.
  - Qt's 'QWinOverlappedIoNotifier::~QWinOverlappedIoNotifier()': the
    destructor: Python never removes a C++ QWinOverlappedIoNotifier.

  What has no ritual
  ------------------

  4 of the 19 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWinOverlappedIoNotifier is created at the first use, not by
    'QWinOverlappedIoNotifier(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWinOverlappedIoNotifier.
  - Qt tells when it has removed the C++ QWinOverlappedIoNotifier. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QWinOverlappedIoNotifier::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWinOverlappedIoNotifier::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtSerialPort', 'ritual_ZN24QWinOverlappedIoNotifier2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWinOverlappedIoNotifier'
  #  The signals Qt declares in QWinOverlappedIoNotifier, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('notified', '_q_notify')

  #  What C++ makes a QWinOverlappedIoNotifier of, unasked, where a
  #  QWinOverlappedIoNotifier is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QWinOverlappedIoNotifier is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QWinOverlappedIoNotifier Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWinOverlappedIoNotifier'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWinOverlappedIoNotifier::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWinOverlappedIoNotifier::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QWinOverlappedIoNotifier10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def handle(self) -> Optional[int]:
    """
    Calls Qt's 'Qt::HANDLE QWinOverlappedIoNotifier::handle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#handle

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt::HANDLE', as a number; None when Qt
      gave back no address.
    """
    #  Qt::HANDLE QWinOverlappedIoNotifier::handle() const
    return self.uglySide.call(
        'ritual_ZNK24QWinOverlappedIoNotifier6handleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(object)
  def setHandle(self, h: object) -> None:
    """
    Calls Qt's 'void QWinOverlappedIoNotifier::setHandle(Qt::HANDLE h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#setHandle

    Parameters
    ----------

    h : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QWinOverlappedIoNotifier::setHandle(Qt::HANDLE h)
    h = self._memoryOf(h, None, True)
    self.uglySide.call(
        'ritual_ZN24QWinOverlappedIoNotifier9setHandleEPv', h[0],
    )

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QWinOverlappedIoNotifier::setEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QWinOverlappedIoNotifier::setEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN24QWinOverlappedIoNotifier10setEnabledEb', enabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QWinOverlappedIoNotifier::QWinOverlappedIoNotifier(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWinOverlappedIoNotifier::QWinOverlappedIoNotifier(QObject *parent)
    self._noteCreation(QWinOverlappedIoNotifier, lambda: Rituals.callFrom(
        'QtSerialPort', 'ritual_ZN24QWinOverlappedIoNotifierC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QWinOverlappedIoNotifierPrivate
    *QWinOverlappedIoNotifier::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QWinOverlappedIoNotifierPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QWinOverlappedIoNotifierPrivate *QWinOverlappedIoNotifier::d_func()
    return self.uglySide.call('ritual_ZN24QWinOverlappedIoNotifier6d_funcEv')

  @overload(QDeadlineTimer)
  def waitForAnyNotified(self, deadline: QDeadlineTimer) -> Optional[int]:
    """
    Calls Qt's 'OVERLAPPED
    *QWinOverlappedIoNotifier::waitForAnyNotified(QDeadlineTimer deadline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#waitForAnyNotified

    Parameters
    ----------

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'OVERLAPPED *', as a number; None when Qt
      gave back no address.
    """
    #  OVERLAPPED
    #      *QWinOverlappedIoNotifier::waitForAnyNotified(QDeadlineTimer
    #      deadline)
    return self.uglySide.call(
        'ritual_ZN24QWinOverlappedIoNotifier18waitForAnyNotifiedE14QDeadlin'
        'eTimer',
        self._valueOf(deadline),
    )

  @overload(QDeadlineTimer, int)
  @overload(QDeadlineTimer, NoneType)
  def waitForNotified(
      self,
      deadline: QDeadlineTimer,
      overlapped: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool QWinOverlappedIoNotifier::waitForNotified(QDeadlineTimer
    deadline, OVERLAPPED *overlapped)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#waitForNotified

    Parameters
    ----------

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    overlapped : Optional[int]
      The address of a 'OVERLAPPED', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  bool QWinOverlappedIoNotifier::waitForNotified(QDeadlineTimer
    #      deadline, OVERLAPPED *overlapped)
    return self.uglySide.call(
        'ritual_ZN24QWinOverlappedIoNotifier15waitForNotifiedE14QDeadlineTi'
        'merP11_OVERLAPPED',
        self._valueOf(deadline), overlapped,
    )

  @overload(int, int, int)
  @overload(int, int, NoneType)
  def notified(
      self,
      numberOfBytes: int,
      errorCode: int,
      overlapped: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QWinOverlappedIoNotifier::notified(quint32
    numberOfBytes, quint32 errorCode, OVERLAPPED *overlapped)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#notified

    Parameters
    ----------

    numberOfBytes : int
      Passed on as it is.

    errorCode : int
      Passed on as it is.

    overlapped : Optional[int]
      The address of a 'OVERLAPPED', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QWinOverlappedIoNotifier::notified(quint32 numberOfBytes, quint32
    #      errorCode, OVERLAPPED *overlapped)
    self.uglySide.call(
        'ritual_ZN24QWinOverlappedIoNotifier8notifiedEjjP11_OVERLAPPED',
        numberOfBytes, errorCode, overlapped,
    )

  def _q_notify(self) -> None:
    """
    Calls Qt's 'void QWinOverlappedIoNotifier::_q_notify()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwinoverlappedionotifier.html#_q_notify
    """
    #  void QWinOverlappedIoNotifier::_q_notify()
    self.uglySide.call('ritual_ZN24QWinOverlappedIoNotifier9_q_notifyEv')
