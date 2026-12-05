"""
QQmlVMEGuard binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlvme_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlVMEGuard to be private: it declares the class in a header it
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

  from . import QQmlObjectCreator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlObjectCreator = WAIT['QQmlObjectCreator']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlVMEGuard(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlVMEGuard: a plain Python object standing in front
  of one C++ QQmlVMEGuard.

  C++ hands a QQmlVMEGuard around as a copy, so every C++ QQmlVMEGuard behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlVMEGuard that has a ritual and that Python can
  call so far, 3 names in all: 'guard', 'clear', 'isOK'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QQmlVMEGuard
  that Python can read are attributes, 4 in all: 'm_objectCount',
  'm_objects', 'm_contextCount', 'm_contexts'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlVMEGuard::~QQmlVMEGuard()': the destructor: Python removes its
    C++ QQmlVMEGuard by it, and has no other use for it.
  - Qt's 'writes the data member QQmlGuard<QObject> *
    QQmlVMEGuard::m_objects': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQmlVMEGuard is created at the first use, not by
    'QQmlVMEGuard(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlVMEGuard back gives a copy the ritual made for
    Python, in a new cute QQmlVMEGuard.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlVMEGuard'

  #  Qt's '~QQmlVMEGuard()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlVMEGuard behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QQmlVMEGuardD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlVMEGuard, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_objectCount = Field()
  m_objects = Field()
  m_contextCount = Field()
  m_contexts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectCount.GET
  def _getM_objectCount(self) -> int:
    """
    Reads Qt's data member 'size_t QQmlVMEGuard::m_objectCount'.
    """
    #  reads the data member size_t QQmlVMEGuard::m_objectCount
    return self.uglySide.call('ritual_get_12QQmlVMEGuard13m_objectCount')

  @m_objects.GET
  def _getM_objects(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlGuard<QObject> * QQmlVMEGuard::m_objects'.
    """
    #  reads the data member QQmlGuard<QObject> * QQmlVMEGuard::m_objects
    return self.uglySide.call('ritual_get_12QQmlVMEGuard9m_objects')

  @m_contextCount.GET
  def _getM_contextCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlVMEGuard::m_contextCount'.
    """
    #  reads the data member int QQmlVMEGuard::m_contextCount
    return self.uglySide.call('ritual_get_12QQmlVMEGuard14m_contextCount')

  @m_contexts.GET
  def _getM_contexts(self) -> Optional[QQmlGuardedContextData]:
    """
    Reads Qt's data member 'QQmlGuardedContextData *
    QQmlVMEGuard::m_contexts'.
    """
    #  reads the data member QQmlGuardedContextData *
    #      QQmlVMEGuard::m_contexts
    address = self.uglySide.call('ritual_get_12QQmlVMEGuard10m_contexts')
    from . import QQmlGuardedContextData
    return QQmlGuardedContextData._cuteAt(address)

  def isOK(self) -> bool:
    """
    Calls Qt's 'bool QQmlVMEGuard::isOK() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeguard.html#isOK
    """
    #  bool QQmlVMEGuard::isOK() const
    return self.uglySide.call('ritual_ZNK12QQmlVMEGuard4isOKEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectCount.SET
  def _setM_objectCount(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QQmlVMEGuard::m_objectCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_objectCount', value, int)
    #  writes the data member size_t QQmlVMEGuard::m_objectCount
    self.uglySide.call('ritual_set_12QQmlVMEGuard13m_objectCount', value)

  @m_contextCount.SET
  def _setM_contextCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlVMEGuard::m_contextCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_contextCount', value, int)
    #  writes the data member int QQmlVMEGuard::m_contextCount
    self.uglySide.call('ritual_set_12QQmlVMEGuard14m_contextCount', value)

  @m_contexts.SET
  def _setM_contexts(self, value: QQmlGuardedContextData) -> None:
    """
    Writes Qt's data member 'QQmlGuardedContextData *
    QQmlVMEGuard::m_contexts'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQmlGuardedContextData
    if not isinstance(value, (QQmlGuardedContextData, NoneType)):
      raise TypeException(
          'm_contexts', value, QQmlGuardedContextData, NoneType)
    #  writes the data member QQmlGuardedContextData *
    #      QQmlVMEGuard::m_contexts
    self.uglySide.call(
        'ritual_set_12QQmlVMEGuard10m_contexts', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlVMEGuard:
    """
    Gives a new QQmlVMEGuard made by Qt's copy constructor: a C++
    QQmlVMEGuard of its own, which Python owns, holding what this one holds.
    """
    return QQmlVMEGuard(self)

  def __deepcopy__(self, memo: dict) -> QQmlVMEGuard:
    """As '__copy__': C++ copies a QQmlVMEGuard whole."""
    return QQmlVMEGuard(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlVMEGuard::QQmlVMEGuard()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeguard.html#QQmlVMEGuard
    """
    #  QQmlVMEGuard::QQmlVMEGuard()
    self._noteCreation(QQmlVMEGuard, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlVMEGuardC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlVMEGuard) -> None:
    """
    Notes what was given, for Qt's 'QQmlVMEGuard::QQmlVMEGuard(const
    QQmlVMEGuard &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeguard.html#QQmlVMEGuard

    Parameters
    ----------

    other : QQmlVMEGuard
      Passed on as a value: Qt reads the C++ QQmlVMEGuard, which stays
      Python's own.
    """
    #  QQmlVMEGuard::QQmlVMEGuard(const QQmlVMEGuard &other)
    self._noteCreation(QQmlVMEGuard, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlVMEGuardC1ERKS_', self._valueOf(other),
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

  @overload(QQmlObjectCreator)
  @overload(NoneType)
  def guard(self, creator: Optional[QQmlObjectCreator]) -> None:
    """
    Calls Qt's 'void QQmlVMEGuard::guard(QQmlObjectCreator *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeguard.html#guard

    Parameters
    ----------

    creator : Optional[QQmlObjectCreator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlVMEGuard::guard(QQmlObjectCreator *a0)
    self.uglySide.call(
        'ritual_ZN12QQmlVMEGuard5guardEP17QQmlObjectCreator',
        self._addressOf(creator),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlVMEGuard::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvmeguard.html#clear
    """
    #  void QQmlVMEGuard::clear()
    self.uglySide.call('ritual_ZN12QQmlVMEGuard5clearEv')
