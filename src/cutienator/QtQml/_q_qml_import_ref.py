"""
QQmlImportRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypenamecache_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlImportRef to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QQmlImportRef(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlImportRef: a plain Python object standing in
  front of one C++ QQmlImportRef.

  C++ hands a QQmlImportRef around as a copy, so every C++ QQmlImportRef
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlImportRef yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQmlImportRef that Python
  can read are attributes, 3 in all: 'modules', 'scriptIndex', 'm_qualifier';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlImportRef::~QQmlImportRef()': the destructor: Python removes
    its C++ QQmlImportRef by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlImportRef is created at the first use, not by
    'QQmlImportRef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlImportRef back gives a copy the ritual made for
    Python, in a new cute QQmlImportRef.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlImportRef'

  #  Qt's '~QQmlImportRef()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlImportRef behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QQmlImportRefD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlImportRef, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  modules = Field()
  scriptIndex = Field()
  m_qualifier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modules.GET
  def _getModules(self) -> QList[QQmlTypeModuleVersion]:
    """
    Reads Qt's data member 'QList<QQmlTypeModuleVersion>
    QQmlImportRef::modules' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlImportRef. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<QQmlTypeModuleVersion>
    #      QQmlImportRef::modules
    address = self.uglySide.call('ritual_get_13QQmlImportRef7modules')
    from . import QQmlTypeModuleVersion
    return QList[QQmlTypeModuleVersion]._cuteInside(address, self)

  @scriptIndex.GET
  def _getScriptIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlImportRef::scriptIndex'.
    """
    #  reads the data member int QQmlImportRef::scriptIndex
    return self.uglySide.call('ritual_get_13QQmlImportRef11scriptIndex')

  @m_qualifier.GET
  def _getM_qualifier(self) -> str:
    """
    Reads Qt's data member 'QString QQmlImportRef::m_qualifier'.
    """
    #  reads the data member QString QQmlImportRef::m_qualifier
    return self.uglySide.call('ritual_get_13QQmlImportRef11m_qualifier')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modules.SET
  def _setModules(self, value: QList[QQmlTypeModuleVersion]) -> None:
    """
    Writes Qt's data member 'QList<QQmlTypeModuleVersion>
    QQmlImportRef::modules'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQmlTypeModuleVersion
    if isinstance(value, (list, tuple)):
      value = QList[QQmlTypeModuleVersion](value)
    if not isinstance(value, QList[QQmlTypeModuleVersion]):
      raise TypeException('modules', value, QList[QQmlTypeModuleVersion])
    #  writes the data member QList<QQmlTypeModuleVersion>
    #      QQmlImportRef::modules
    self.uglySide.call(
        'ritual_set_13QQmlImportRef7modules', self._valueOf(value),
    )

  @scriptIndex.SET
  def _setScriptIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlImportRef::scriptIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scriptIndex', value, int)
    #  writes the data member int QQmlImportRef::scriptIndex
    self.uglySide.call('ritual_set_13QQmlImportRef11scriptIndex', value)

  @m_qualifier.SET
  def _setM_qualifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlImportRef::m_qualifier'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_qualifier', value, str)
    #  writes the data member QString QQmlImportRef::m_qualifier
    self.uglySide.call('ritual_set_13QQmlImportRef11m_qualifier', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlImportRef:
    """
    Gives a new QQmlImportRef made by Qt's copy constructor: a C++
    QQmlImportRef of its own, which Python owns, holding what this one holds.
    """
    return QQmlImportRef(self)

  def __deepcopy__(self, memo: dict) -> QQmlImportRef:
    """As '__copy__': C++ copies a QQmlImportRef whole."""
    return QQmlImportRef(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlImportRef::QQmlImportRef()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimportref.html#QQmlImportRef
    """
    #  QQmlImportRef::QQmlImportRef()
    self._noteCreation(QQmlImportRef, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlImportRefC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlImportRef) -> None:
    """
    Notes what was given, for Qt's 'QQmlImportRef::QQmlImportRef(const
    QQmlImportRef &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimportref.html#QQmlImportRef

    Parameters
    ----------

    other : QQmlImportRef
      Passed on as a value: Qt reads the C++ QQmlImportRef, which stays
      Python's own.
    """
    #  QQmlImportRef::QQmlImportRef(const QQmlImportRef &other)
    self._noteCreation(QQmlImportRef, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlImportRefC1ERKS_', self._valueOf(other),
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
