"""
QtROSequentialContainer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectcontainers_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtROSequentialContainer to be private: it declares the class in a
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
from ..QtCore import QtMetaContainerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QtROSequentialContainer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtROSequentialContainer: a plain Python object
  standing in front of one C++ QtROSequentialContainer.

  C++ hands a QtROSequentialContainer around as a copy, so every C++
  QtROSequentialContainer behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtROSequentialContainer that has a ritual and that
  Python can call so far, 1 name in all: 'setValueType'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QtROSequentialContainer that Python can read are attributes, 3 in all:
  'm_valueType', 'm_typeName', 'm_valueTypeName'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtROSequentialContainer::~QtROSequentialContainer()': the
    destructor: Python removes its C++ QtROSequentialContainer by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QtROSequentialContainer is created at the first use, not by
    'QtROSequentialContainer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtROSequentialContainer back gives a copy the ritual
    made for Python, in a new cute QtROSequentialContainer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROSequentialContainer'

  #  What C++ makes a QtROSequentialContainer of, unasked, where a
  #  QtROSequentialContainer is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QtROSequentialContainer is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtMetaContainerPrivate.Sequence',)

  #  Qt's '~QtROSequentialContainer()'. Naming it makes this a value class:
  #  Python owns every C++ QtROSequentialContainer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QtROSequentialContainerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtROSequentialContainer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_valueType = Field()
  m_typeName = Field()
  m_valueTypeName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_valueType.GET
  def _getM_valueType(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QtROSequentialContainer::m_valueType'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtROSequentialContainer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaType QtROSequentialContainer::m_valueType
    address = self.uglySide.call(
        'ritual_get_23QtROSequentialContainer11m_valueType',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @m_typeName.GET
  def _getM_typeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QtROSequentialContainer::m_typeName'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtROSequentialContainer. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QtROSequentialContainer::m_typeName
    address = self.uglySide.call(
        'ritual_get_23QtROSequentialContainer10m_typeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_valueTypeName.GET
  def _getM_valueTypeName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QtROSequentialContainer::m_valueTypeName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QtROSequentialContainer. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QtROSequentialContainer::m_valueTypeName
    address = self.uglySide.call(
        'ritual_get_23QtROSequentialContainer15m_valueTypeName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_valueType.SET
  def _setM_valueType(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QtROSequentialContainer::m_valueType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('m_valueType', value, QMetaType)
    #  writes the data member QMetaType QtROSequentialContainer::m_valueType
    self.uglySide.call(
        'ritual_set_23QtROSequentialContainer11m_valueType',
        self._valueOf(value),
    )

  @m_typeName.SET
  def _setM_typeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QtROSequentialContainer::m_typeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_typeName', value, QByteArray)
    #  writes the data member QByteArray QtROSequentialContainer::m_typeName
    self.uglySide.call(
        'ritual_set_23QtROSequentialContainer10m_typeName',
        self._valueOf(value),
    )

  @m_valueTypeName.SET
  def _setM_valueTypeName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QtROSequentialContainer::m_valueTypeName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_valueTypeName', value, QByteArray)
    #  writes the data member QByteArray
    #      QtROSequentialContainer::m_valueTypeName
    self.uglySide.call(
        'ritual_set_23QtROSequentialContainer15m_valueTypeName',
        self._valueOf(value),
    )

  @overload(QByteArray)
  def setValueType(self, valueTypeName: QByteArray) -> None:
    """
    Calls Qt's 'void QtROSequentialContainer::setValueType(const QByteArray
    &valueTypeName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtrosequentialcontainer.html#setValueType

    Parameters
    ----------

    valueTypeName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QtROSequentialContainer::setValueType(const QByteArray
    #      &valueTypeName)
    self.uglySide.call(
        'ritual_ZN23QtROSequentialContainer12setValueTypeERK10QByteArray',
        self._valueOf(valueTypeName),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtROSequentialContainer:
    """
    Gives a new QtROSequentialContainer made by Qt's copy constructor: a C++
    QtROSequentialContainer of its own, which Python owns, holding what this
    one holds.
    """
    return QtROSequentialContainer(self)

  def __deepcopy__(self, memo: dict) -> QtROSequentialContainer:
    """As '__copy__': C++ copies a QtROSequentialContainer whole."""
    return QtROSequentialContainer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtROSequentialContainer::QtROSequentialContainer()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtrosequentialcontainer.html
    """
    #  QtROSequentialContainer::QtROSequentialContainer()
    self._noteCreation(QtROSequentialContainer, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN23QtROSequentialContainerC1Ev',
    ))

  @overload(WAIT['QtMetaContainerPrivate.Sequence'])
  def __init__(self, lst: QtMetaContainerPrivate.Sequence) -> None:
    """
    Notes what was given, for Qt's
    'QtROSequentialContainer::QtROSequentialContainer(const
    QMetaSequence::Iterable &lst)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtrosequentialcontainer.html

    Parameters
    ----------

    lst : QtMetaContainerPrivate.Sequence
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::Sequence, which stays Python's own.
    """
    #  QtROSequentialContainer::QtROSequentialContainer(const
    #      QMetaSequence::Iterable &lst)
    self._noteCreation(QtROSequentialContainer, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN23QtROSequentialContainerC1ERKN22QtMetaContainerPrivate8S'
        'equenceE',
        self._valueOf(lst),
    ))

  @overload(THIS)
  def __init__(self, other: QtROSequentialContainer) -> None:
    """
    Notes what was given, for Qt's
    'QtROSequentialContainer::QtROSequentialContainer(const
    QtROSequentialContainer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtrosequentialcontainer.html

    Parameters
    ----------

    other : QtROSequentialContainer
      Passed on as a value: Qt reads the C++ QtROSequentialContainer, which
      stays Python's own.
    """
    #  QtROSequentialContainer::QtROSequentialContainer(const
    #      QtROSequentialContainer &other)
    self._noteCreation(QtROSequentialContainer, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN23QtROSequentialContainerC1ERKS_',
        self._valueOf(other),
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
