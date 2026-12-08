"""
QQmlNotifier binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlnotifier_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlNotifier to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlData, QQmlNotifierEndpoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlData = WAIT['QQmlData']
  QQmlNotifierEndpoint = WAIT['QQmlNotifierEndpoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlNotifier(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlNotifier: a plain Python object standing in front
  of one C++ QQmlNotifier.

  C++ hands a QQmlNotifier around as a copy, so every C++ QQmlNotifier behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlNotifier that has a ritual and that Python can
  call so far, 3 names in all: 'notify', 'connect', 'emitNotify'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlNotifier that Python can read are attributes, 1 in all: 'endpoints';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlNotifier::~QQmlNotifier()': the destructor: Python removes its
    C++ QQmlNotifier by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlNotifier is created at the first use, not by
    'QQmlNotifier(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlNotifier back gives a copy the ritual made for
    Python, in a new cute QQmlNotifier.
  - Qt's QQmlNotifier has static functions beside functions of the object at
    'notify'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlNotifierEndpoint, object)
  @overload(NoneType, object)
  def emitNotify(
      endpoint: Optional[QQmlNotifierEndpoint],
      a: object,
  ) -> None:
    """
    Calls Qt's 'void QQmlNotifier::emitNotify(QQmlNotifierEndpoint *a0, void
    **a)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifier.html#emitNotify

    Parameters
    ----------

    endpoint : Optional[QQmlNotifierEndpoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlNotifier::emitNotify(QQmlNotifierEndpoint *a0, void **a)
    a = CuteMixin._memoryOf(a, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN12QQmlNotifier10emitNotifyEP20QQmlNotifierEndpointPPv',
        CuteMixin._addressOf(endpoint, 'QQmlNotifierEndpoint'), a[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlNotifier'

  #  Qt's '~QQmlNotifier()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlNotifier behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QQmlNotifierD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlNotifier, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  endpoints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @endpoints.GET
  def _getEndpoints(self) -> Optional[QQmlNotifierEndpoint]:
    """
    Reads Qt's data member 'QQmlNotifierEndpoint * QQmlNotifier::endpoints'.
    """
    #  reads the data member QQmlNotifierEndpoint * QQmlNotifier::endpoints
    address = self.uglySide.call('ritual_get_12QQmlNotifier9endpoints')
    from . import QQmlNotifierEndpoint
    return QQmlNotifierEndpoint._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @endpoints.SET
  def _setEndpoints(self, value: QQmlNotifierEndpoint) -> None:
    """
    Writes Qt's data member 'QQmlNotifierEndpoint * QQmlNotifier::endpoints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlNotifierEndpoint
    if not isinstance(value, (QQmlNotifierEndpoint, NoneType)):
      raise TypeException('endpoints', value, QQmlNotifierEndpoint, NoneType)
    #  writes the data member QQmlNotifierEndpoint * QQmlNotifier::endpoints
    self.uglySide.call(
        'ritual_set_12QQmlNotifier9endpoints',
        self._addressOf(value, 'QQmlNotifierEndpoint'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlNotifier:
    """
    Gives a new QQmlNotifier made by Qt's copy constructor: a C++
    QQmlNotifier of its own, which Python owns, holding what this one holds.
    """
    return QQmlNotifier(self)

  def __deepcopy__(self, memo: dict) -> QQmlNotifier:
    """As '__copy__': C++ copies a QQmlNotifier whole."""
    return QQmlNotifier(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlNotifier::QQmlNotifier()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifier.html#QQmlNotifier
    """
    #  QQmlNotifier::QQmlNotifier()
    self._noteCreation(QQmlNotifier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlNotifierC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlNotifier) -> None:
    """
    Notes what was given, for Qt's 'QQmlNotifier::QQmlNotifier(const
    QQmlNotifier &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifier.html#QQmlNotifier

    Parameters
    ----------

    other : QQmlNotifier
      Passed on as a value: Qt reads the C++ QQmlNotifier, which stays
      Python's own.
    """
    #  QQmlNotifier::QQmlNotifier(const QQmlNotifier &other)
    self._noteCreation(QQmlNotifier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlNotifierC1ERKS_', self._valueOf(other),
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

  @overload()
  def notify(self) -> None:
    """
    Calls Qt's 'void QQmlNotifier::notify()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifier.html#notify
    """
    #  void QQmlNotifier::notify()
    self.uglySide.call('ritual_ZN12QQmlNotifier6notifyEv')

  @staticmethod
  @overload(QQmlData, int)
  @overload(NoneType, int)
  def notify(ddata: Optional[QQmlData], notifierIndex: int) -> None:
    """
    Calls Qt's 'void QQmlNotifier::notify(QQmlData *ddata, int
    notifierIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifier.html#notify

    Parameters
    ----------

    ddata : Optional[QQmlData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    notifierIndex : int
      Passed on as it is.
    """
    #  void QQmlNotifier::notify(QQmlData *ddata, int notifierIndex)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlNotifier6notifyEP8QQmlDatai',
        CuteMixin._addressOf(ddata), notifierIndex,
    )

  @overload(QQmlData, int)
  @overload(NoneType, int)
  def notify(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQmlNotifier.notify(...)', which
    calls Qt's 'static void QQmlNotifier::notify(QQmlData *ddata, int
    notifierIndex)'.
    """
    return QQmlNotifier.notify(*args, **kwargs)

  @overload(QQmlNotifierEndpoint)
  @overload(NoneType)
  def connect(self, endpoint: Optional[QQmlNotifierEndpoint]) -> None:
    """
    Calls Qt's 'void QQmlNotifier::connect(QQmlNotifierEndpoint *endpoint)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlnotifier.html#connect

    Parameters
    ----------

    endpoint : Optional[QQmlNotifierEndpoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlNotifier::connect(QQmlNotifierEndpoint *endpoint)
    self.uglySide.call(
        'ritual_ZN12QQmlNotifier7connectEP20QQmlNotifierEndpoint',
        self._addressOf(endpoint, 'QQmlNotifierEndpoint'),
    )
