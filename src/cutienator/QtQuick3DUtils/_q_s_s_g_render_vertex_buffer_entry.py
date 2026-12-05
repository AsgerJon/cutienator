"""
QSSGRenderVertexBufferEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmesh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGRenderVertexBufferEntry to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSSGRenderComponentType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QSSGRenderVertexBufferEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderVertexBufferEntry: a plain Python object
  standing in front of one C++ QSSGRenderVertexBufferEntry.

  C++ hands a QSSGRenderVertexBufferEntry around as a copy, so every C++
  QSSGRenderVertexBufferEntry behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGRenderVertexBufferEntry yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGRenderVertexBufferEntry that Python can read are attributes, 4 in all:
  'm_name', 'm_componentType', 'm_numComponents', 'm_firstItemOffset'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderVertexBufferEntry
    &QSSGRenderVertexBufferEntry::operator=(const QSSGRenderVertexBufferEntry
    &inOther)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QSSGRenderVertexBufferEntry::~QSSGRenderVertexBufferEntry()': the
    destructor: Python removes its C++ QSSGRenderVertexBufferEntry by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderVertexBufferEntry is created at the first use, not by
    'QSSGRenderVertexBufferEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderVertexBufferEntry back gives a copy the
    ritual made for Python, in a new cute QSSGRenderVertexBufferEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderVertexBufferEntry'

  #  Qt's '~QSSGRenderVertexBufferEntry()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRenderVertexBufferEntry behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QSSGRenderVertexBufferEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderVertexBufferEntry, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_componentType = Field()
  m_numComponents = Field()
  m_firstItemOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRenderVertexBufferEntry::m_name'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderVertexBufferEntry. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGRenderVertexBufferEntry::m_name
    address = self.uglySide.call(
        'ritual_get_27QSSGRenderVertexBufferEntry6m_name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_componentType.GET
  def _getM_componentType(self) -> QSSGRenderComponentType:
    """
    Reads Qt's data member 'QSSGRenderComponentType
    QSSGRenderVertexBufferEntry::m_componentType'.
    """
    #  reads the data member QSSGRenderComponentType
    #      QSSGRenderVertexBufferEntry::m_componentType
    return QSSGRenderComponentType(self.uglySide.call(
        'ritual_get_27QSSGRenderVertexBufferEntry15m_componentType',
    ))

  @m_numComponents.GET
  def _getM_numComponents(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRenderVertexBufferEntry::m_numComponents'.
    """
    #  reads the data member quint32
    #      QSSGRenderVertexBufferEntry::m_numComponents
    return self.uglySide.call(
        'ritual_get_27QSSGRenderVertexBufferEntry15m_numComponents',
    )

  @m_firstItemOffset.GET
  def _getM_firstItemOffset(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRenderVertexBufferEntry::m_firstItemOffset'.
    """
    #  reads the data member quint32
    #      QSSGRenderVertexBufferEntry::m_firstItemOffset
    return self.uglySide.call(
        'ritual_get_27QSSGRenderVertexBufferEntry17m_firstItemOffset',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGRenderVertexBufferEntry::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_name', value, QByteArray)
    #  writes the data member QByteArray QSSGRenderVertexBufferEntry::m_name
    self.uglySide.call(
        'ritual_set_27QSSGRenderVertexBufferEntry6m_name',
        self._valueOf(value),
    )

  @m_componentType.SET
  def _setM_componentType(self, value: QSSGRenderComponentType) -> None:
    """
    Writes Qt's data member 'QSSGRenderComponentType
    QSSGRenderVertexBufferEntry::m_componentType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderComponentType):
      raise TypeException('m_componentType', value, QSSGRenderComponentType)
    #  writes the data member QSSGRenderComponentType
    #      QSSGRenderVertexBufferEntry::m_componentType
    self.uglySide.call(
        'ritual_set_27QSSGRenderVertexBufferEntry15m_componentType',
        value.value,
    )

  @m_numComponents.SET
  def _setM_numComponents(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRenderVertexBufferEntry::m_numComponents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numComponents', value, int)
    #  writes the data member quint32
    #      QSSGRenderVertexBufferEntry::m_numComponents
    self.uglySide.call(
        'ritual_set_27QSSGRenderVertexBufferEntry15m_numComponents', value,
    )

  @m_firstItemOffset.SET
  def _setM_firstItemOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRenderVertexBufferEntry::m_firstItemOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstItemOffset', value, int)
    #  writes the data member quint32
    #      QSSGRenderVertexBufferEntry::m_firstItemOffset
    self.uglySide.call(
        'ritual_set_27QSSGRenderVertexBufferEntry17m_firstItemOffset', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderVertexBufferEntry:
    """
    Gives a new QSSGRenderVertexBufferEntry made by Qt's copy constructor: a
    C++ QSSGRenderVertexBufferEntry of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGRenderVertexBufferEntry(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderVertexBufferEntry:
    """As '__copy__': C++ copies a QSSGRenderVertexBufferEntry whole."""
    return QSSGRenderVertexBufferEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, QSSGRenderComponentType, int)
  @overload(QByteArray, QSSGRenderComponentType, int, int)
  def __init__(
      self,
      nm: QByteArray,
      type: QSSGRenderComponentType,
      numComponents: int,
      firstItemOffset: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry(const
    QByteArray &nm, QSSGRenderComponentType type, quint32 numComponents,
    quint32 firstItemOffset)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendervertexbufferentry.html

    Parameters
    ----------

    nm : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QSSGRenderComponentType
      Passed on as its number.

    numComponents : int
      Passed on as it is.

    firstItemOffset : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry(const
    #      QByteArray &nm, QSSGRenderComponentType type, quint32
    #      numComponents, quint32 firstItemOffset)
    self._noteCreation(QSSGRenderVertexBufferEntry, lambda: Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN27QSSGRenderVertexBufferEntryC1ERK10QByteArray23QSSGRende'
        'rComponentTypejj',
        self._valueOf(nm), type.value, numComponents, firstItemOffset,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendervertexbufferentry.html
    """
    #  QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry()
    self._noteCreation(QSSGRenderVertexBufferEntry, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN27QSSGRenderVertexBufferEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, inOther: QSSGRenderVertexBufferEntry) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry(const
    QSSGRenderVertexBufferEntry &inOther)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendervertexbufferentry.html

    Parameters
    ----------

    inOther : QSSGRenderVertexBufferEntry
      Passed on as a value: Qt reads the C++ QSSGRenderVertexBufferEntry,
      which stays Python's own.
    """
    #  QSSGRenderVertexBufferEntry::QSSGRenderVertexBufferEntry(const
    #      QSSGRenderVertexBufferEntry &inOther)
    self._noteCreation(QSSGRenderVertexBufferEntry, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN27QSSGRenderVertexBufferEntryC1ERKS_',
        self._valueOf(inOther),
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
