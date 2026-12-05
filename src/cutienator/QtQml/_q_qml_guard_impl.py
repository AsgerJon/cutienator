"""
QQmlGuardImpl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlguard_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlGuardImpl to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlGuardImpl(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlGuardImpl: a plain Python object standing in
  front of one C++ QQmlGuardImpl.

  C++ hands a QQmlGuardImpl around as a copy, so every C++ QQmlGuardImpl
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlGuardImpl that has a ritual and that Python can
  call so far, 4 names in all: 'addGuard', 'remGuard', 'setObject', 'isNull'.
  It can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QQmlGuardImpl that Python can read are attributes, 4 in all: 'o',
  'next', 'prev', 'objectDestroyed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlGuardImpl::~QQmlGuardImpl()': the destructor: Python removes
    its C++ QQmlGuardImpl by it, and has no other use for it.
  - Qt's 'writes the data member QQmlGuardImpl ** QQmlGuardImpl::prev': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ObjectDestroyedFn
    QQmlGuardImpl::objectDestroyed': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlGuardImpl is created at the first use, not by
    'QQmlGuardImpl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlGuardImpl back gives a copy the ritual made for
    Python, in a new cute QQmlGuardImpl.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlGuardImpl'

  #  What C++ makes a QQmlGuardImpl of, unasked, where a QQmlGuardImpl is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQmlGuardImpl is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Qt's '~QQmlGuardImpl()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlGuardImpl behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QQmlGuardImplD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlGuardImpl, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  o = Field()
  next = Field()
  prev = Field()
  objectDestroyed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @o.GET
  def _getO(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQmlGuardImpl::o'.
    """
    #  reads the data member QObject * QQmlGuardImpl::o
    address = self.uglySide.call('ritual_get_13QQmlGuardImpl1o')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[QQmlGuardImpl]:
    """
    Reads Qt's data member 'QQmlGuardImpl * QQmlGuardImpl::next'.
    """
    #  reads the data member QQmlGuardImpl * QQmlGuardImpl::next
    address = self.uglySide.call('ritual_get_13QQmlGuardImpl4next')
    return QQmlGuardImpl._cuteAt(address)

  @prev.GET
  def _getPrev(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlGuardImpl ** QQmlGuardImpl::prev'.
    """
    #  reads the data member QQmlGuardImpl ** QQmlGuardImpl::prev
    return self.uglySide.call('ritual_get_13QQmlGuardImpl4prev')

  @objectDestroyed.GET
  def _getObjectDestroyed(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlGuardImpl::ObjectDestroyedFn
    QQmlGuardImpl::objectDestroyed'.
    """
    #  reads the data member ObjectDestroyedFn QQmlGuardImpl::objectDestroyed
    return self.uglySide.call('ritual_get_13QQmlGuardImpl15objectDestroyed')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQmlGuardImpl::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlguardimpl.html#isNull
    """
    #  bool QQmlGuardImpl::isNull() const
    return self.uglySide.call('ritual_ZNK13QQmlGuardImpl6isNullEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @o.SET
  def _setO(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQmlGuardImpl::o'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('o', value, QObject, NoneType)
    #  writes the data member QObject * QQmlGuardImpl::o
    self.uglySide.call(
        'ritual_set_13QQmlGuardImpl1o', self._addressOf(value, 'QObject'),
    )

  @next.SET
  def _setNext(self, value: QQmlGuardImpl) -> None:
    """
    Writes Qt's data member 'QQmlGuardImpl * QQmlGuardImpl::next'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlGuardImpl, NoneType)):
      raise TypeException('next', value, QQmlGuardImpl, NoneType)
    #  writes the data member QQmlGuardImpl * QQmlGuardImpl::next
    self.uglySide.call(
        'ritual_set_13QQmlGuardImpl4next', self._addressOf(value),
    )

  @overload(QObject)
  @overload(NoneType)
  def setObject(self, g: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlGuardImpl::setObject(QObject *g)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlguardimpl.html#setObject

    Parameters
    ----------

    g : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlGuardImpl::setObject(QObject *g)
    self.uglySide.call(
        'ritual_ZN13QQmlGuardImpl9setObjectEP7QObject',
        self._addressOf(g, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlGuardImpl:
    """
    Gives a new QQmlGuardImpl made by Qt's copy constructor: a C++
    QQmlGuardImpl of its own, which Python owns, holding what this one holds.
    """
    return QQmlGuardImpl(self)

  def __deepcopy__(self, memo: dict) -> QQmlGuardImpl:
    """As '__copy__': C++ copies a QQmlGuardImpl whole."""
    return QQmlGuardImpl(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlGuardImpl::QQmlGuardImpl()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlguardimpl.html#QQmlGuardImpl
    """
    #  QQmlGuardImpl::QQmlGuardImpl()
    self._noteCreation(QQmlGuardImpl, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlGuardImplC1Ev',
    ))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, a0: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QQmlGuardImpl::QQmlGuardImpl(QObject
    *a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlguardimpl.html#QQmlGuardImpl

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlGuardImpl::QQmlGuardImpl(QObject *a0)
    self._noteCreation(QQmlGuardImpl, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlGuardImplC1EP7QObject',
        self._addressOf(a0, 'QObject'),
    ))

  @overload(THIS)
  def __init__(self, a0: QQmlGuardImpl) -> None:
    """
    Notes what was given, for Qt's 'QQmlGuardImpl::QQmlGuardImpl(const
    QQmlGuardImpl &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlguardimpl.html#QQmlGuardImpl

    Parameters
    ----------

    a0 : QQmlGuardImpl
      Passed on as a value: Qt reads the C++ QQmlGuardImpl, which stays
      Python's own.
    """
    #  QQmlGuardImpl::QQmlGuardImpl(const QQmlGuardImpl &a0)
    self._noteCreation(QQmlGuardImpl, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlGuardImplC1ERKS_', self._valueOf(a0),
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

  def addGuard(self) -> None:
    """
    Calls Qt's 'void QQmlGuardImpl::addGuard()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlguardimpl.html#addGuard
    """
    #  void QQmlGuardImpl::addGuard()
    self.uglySide.call('ritual_ZN13QQmlGuardImpl8addGuardEv')

  def remGuard(self) -> None:
    """
    Calls Qt's 'void QQmlGuardImpl::remGuard()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlguardimpl.html#remGuard
    """
    #  void QQmlGuardImpl::remGuard()
    self.uglySide.call('ritual_ZN13QQmlGuardImpl8remGuardEv')
