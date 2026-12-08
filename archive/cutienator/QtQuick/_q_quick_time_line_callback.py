"""
QQuickTimeLineCallback binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktimeline_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTimeLineCallback to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickTimeLineObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickTimeLineObject = WAIT['QQuickTimeLineObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTimeLineCallback(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickTimeLineCallback: a plain Python object
  standing in front of one C++ QQuickTimeLineCallback.

  C++ hands a QQuickTimeLineCallback around as a copy, so every C++
  QQuickTimeLineCallback behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickTimeLineCallback that has a ritual and that
  Python can call so far, 1 name in all: 'callbackObject'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QQuickTimeLineCallback that Python can read are attributes, 3 in all: 'd0',
  'd1', 'd2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickTimeLineCallback &QQuickTimeLineCallback::operator=(const
    QQuickTimeLineCallback &o)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQuickTimeLineCallback::~QQuickTimeLineCallback()': the destructor:
    Python removes its C++ QQuickTimeLineCallback by it, and has no other use
    for it.
  - Qt's 'writes the data member Callback QQuickTimeLineCallback::d0': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void * QQuickTimeLineCallback::d1': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickTimeLineCallback is created at the first use, not by
    'QQuickTimeLineCallback(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickTimeLineCallback back gives a copy the ritual
    made for Python, in a new cute QQuickTimeLineCallback.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTimeLineCallback'

  #  Qt's '~QQuickTimeLineCallback()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickTimeLineCallback behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QQuickTimeLineCallbackD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTimeLineCallback, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d0 = Field()
  d1 = Field()
  d2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d0.GET
  def _getD0(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickTimeLineCallback::Callback
    QQuickTimeLineCallback::d0'.
    """
    #  reads the data member Callback QQuickTimeLineCallback::d0
    return self.uglySide.call('ritual_get_22QQuickTimeLineCallback2d0')

  @d1.GET
  def _getD1(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QQuickTimeLineCallback::d1'.
    """
    #  reads the data member void * QQuickTimeLineCallback::d1
    return self.uglySide.call('ritual_get_22QQuickTimeLineCallback2d1')

  @d2.GET
  def _getD2(self) -> Optional[QQuickTimeLineObject]:
    """
    Reads Qt's data member 'QQuickTimeLineObject *
    QQuickTimeLineCallback::d2'.
    """
    #  reads the data member QQuickTimeLineObject *
    #      QQuickTimeLineCallback::d2
    address = self.uglySide.call('ritual_get_22QQuickTimeLineCallback2d2')
    from . import QQuickTimeLineObject
    return QQuickTimeLineObject._cuteAt(address)

  def callbackObject(self) -> Optional[QQuickTimeLineObject]:
    """
    Calls Qt's 'QQuickTimeLineObject
    *QQuickTimeLineCallback::callbackObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelinecallback.html#callbackObject

    Returns
    -------

    Optional[QQuickTimeLineObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTimeLineObject *QQuickTimeLineCallback::callbackObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickTimeLineCallback14callbackObjectEv',
    )
    from . import QQuickTimeLineObject
    return QQuickTimeLineObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d2.SET
  def _setD2(self, value: QQuickTimeLineObject) -> None:
    """
    Writes Qt's data member 'QQuickTimeLineObject *
    QQuickTimeLineCallback::d2'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickTimeLineObject
    if not isinstance(value, (QQuickTimeLineObject, NoneType)):
      raise TypeException('d2', value, QQuickTimeLineObject, NoneType)
    #  writes the data member QQuickTimeLineObject *
    #      QQuickTimeLineCallback::d2
    self.uglySide.call(
        'ritual_set_22QQuickTimeLineCallback2d2', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickTimeLineCallback:
    """
    Gives a new QQuickTimeLineCallback made by Qt's copy constructor: a C++
    QQuickTimeLineCallback of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickTimeLineCallback(self)

  def __deepcopy__(self, memo: dict) -> QQuickTimeLineCallback:
    """As '__copy__': C++ copies a QQuickTimeLineCallback whole."""
    return QQuickTimeLineCallback(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTimeLineCallback::QQuickTimeLineCallback()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelinecallback.html#QQuickTimeLineCallback
    """
    #  QQuickTimeLineCallback::QQuickTimeLineCallback()
    self._noteCreation(QQuickTimeLineCallback, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickTimeLineCallbackC1Ev',
    ))

  @overload(THIS)
  def __init__(self, o: QQuickTimeLineCallback) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTimeLineCallback::QQuickTimeLineCallback(const
    QQuickTimeLineCallback &o)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelinecallback.html#QQuickTimeLineCallback

    Parameters
    ----------

    o : QQuickTimeLineCallback
      Passed on as a value: Qt reads the C++ QQuickTimeLineCallback, which
      stays Python's own.
    """
    #  QQuickTimeLineCallback::QQuickTimeLineCallback(const
    #      QQuickTimeLineCallback &o)
    self._noteCreation(QQuickTimeLineCallback, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickTimeLineCallbackC1ERKS_',
        self._valueOf(o),
    ))

  @overload(QQuickTimeLineObject, int)
  @overload(QQuickTimeLineObject, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  @overload(QQuickTimeLineObject, int, object)
  @overload(QQuickTimeLineObject, NoneType, object)
  @overload(NoneType, int, object)
  @overload(NoneType, NoneType, object)
  def __init__(
      self,
      b: Optional[QQuickTimeLineObject],
      f: Optional[int],
      d: object = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTimeLineCallback::QQuickTimeLineCallback(QQuickTimeLineObject *b,
    Callback a1, void *a2)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelinecallback.html#QQuickTimeLineCallback

    Parameters
    ----------

    b : Optional[QQuickTimeLineObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    d : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.
    """
    #  QQuickTimeLineCallback::QQuickTimeLineCallback(QQuickTimeLineObject
    #      *b, Callback a1, void *a2)
    d = self._memoryOf(d, None, True)
    self._noteCreation(QQuickTimeLineCallback, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickTimeLineCallbackC1EP20QQuickTimeLineObjectPFvPvES'
        '2_',
        self._addressOf(b), f, d[0],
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
