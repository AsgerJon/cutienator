"""
QSSGTextureData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGTextureData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSSGTextureData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGTextureData: a plain Python object standing in
  front of one C++ QSSGTextureData.

  C++ hands a QSSGTextureData around as a copy, so every C++ QSSGTextureData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGTextureData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGTextureData that Python
  can read are attributes, 3 in all: 'data', 'dataSizeInBytes', 'format'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGTextureData::~QSSGTextureData()': the destructor: Python
    removes its C++ QSSGTextureData by it, and has no other use for it.
  - Qt's 'writes the data member void * QSSGTextureData::data': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGTextureData is created at the first use, not by
    'QSSGTextureData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGTextureData back gives a copy the ritual made for
    Python, in a new cute QSSGTextureData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGTextureData'

  #  Qt's '~QSSGTextureData()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGTextureData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSSGTextureDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGTextureData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  data = Field()
  dataSizeInBytes = Field()
  format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QSSGTextureData::data'.
    """
    #  reads the data member void * QSSGTextureData::data
    return self.uglySide.call('ritual_get_15QSSGTextureData4data')

  @dataSizeInBytes.GET
  def _getDataSizeInBytes(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGTextureData::dataSizeInBytes'.
    """
    #  reads the data member quint32 QSSGTextureData::dataSizeInBytes
    return self.uglySide.call(
        'ritual_get_15QSSGTextureData15dataSizeInBytes',
    )

  @format.GET
  def _getFormat(self) -> QSSGRenderTextureFormat:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat QSSGTextureData::format'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGTextureData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGRenderTextureFormat QSSGTextureData::format
    address = self.uglySide.call('ritual_get_15QSSGTextureData6format')
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dataSizeInBytes.SET
  def _setDataSizeInBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGTextureData::dataSizeInBytes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataSizeInBytes', value, int)
    #  writes the data member quint32 QSSGTextureData::dataSizeInBytes
    self.uglySide.call(
        'ritual_set_15QSSGTextureData15dataSizeInBytes', value,
    )

  @format.SET
  def _setFormat(self, value: QSSGRenderTextureFormat) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat
    QSSGTextureData::format'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    if not isinstance(value, QSSGRenderTextureFormat):
      raise TypeException('format', value, QSSGRenderTextureFormat)
    #  writes the data member QSSGRenderTextureFormat QSSGTextureData::format
    self.uglySide.call(
        'ritual_set_15QSSGTextureData6format', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGTextureData:
    """
    Gives a new QSSGTextureData made by Qt's copy constructor: a C++
    QSSGTextureData of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGTextureData(self)

  def __deepcopy__(self, memo: dict) -> QSSGTextureData:
    """As '__copy__': C++ copies a QSSGTextureData whole."""
    return QSSGTextureData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGTextureData::QSSGTextureData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgtexturedata.html#QSSGTextureData
    """
    #  QSSGTextureData::QSSGTextureData()
    self._noteCreation(QSSGTextureData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGTextureDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGTextureData) -> None:
    """
    Notes what was given, for Qt's 'QSSGTextureData::QSSGTextureData(const
    QSSGTextureData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgtexturedata.html#QSSGTextureData

    Parameters
    ----------

    other : QSSGTextureData
      Passed on as a value: Qt reads the C++ QSSGTextureData, which stays
      Python's own.
    """
    #  QSSGTextureData::QSSGTextureData(const QSSGTextureData &other)
    self._noteCreation(QSSGTextureData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGTextureDataC1ERKS_',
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
