"""
QSSGLightmapUVGeneratorResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssglightmapuvgenerator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLightmapUVGeneratorResult to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QSSGLightmapUVGeneratorResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapUVGeneratorResult: a plain Python object
  standing in front of one C++ QSSGLightmapUVGeneratorResult.

  C++ hands a QSSGLightmapUVGeneratorResult around as a copy, so every C++
  QSSGLightmapUVGeneratorResult behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGLightmapUVGeneratorResult that has a ritual and
  that Python can call so far, 1 name in all: 'isValid'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGLightmapUVGeneratorResult that Python can read are attributes, 5 in
  all: 'lightmapUVChannel', 'vertexMap', 'indexData', 'lightmapWidth',
  'lightmapHeight'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLightmapUVGeneratorResult::~QSSGLightmapUVGeneratorResult()':
    the destructor: Python removes its C++ QSSGLightmapUVGeneratorResult by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGLightmapUVGeneratorResult is created at the first use, not by
    'QSSGLightmapUVGeneratorResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGLightmapUVGeneratorResult back gives a copy the
    ritual made for Python, in a new cute QSSGLightmapUVGeneratorResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLightmapUVGeneratorResult'

  #  Qt's '~QSSGLightmapUVGeneratorResult()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGLightmapUVGeneratorResult behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QSSGLightmapUVGeneratorResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLightmapUVGeneratorResult, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lightmapUVChannel = Field()
  vertexMap = Field()
  indexData = Field()
  lightmapWidth = Field()
  lightmapHeight = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lightmapUVChannel.GET
  def _getLightmapUVChannel(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGLightmapUVGeneratorResult::lightmapUVChannel' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGLightmapUVGeneratorResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSSGLightmapUVGeneratorResult::lightmapUVChannel
    address = self.uglySide.call(
        'ritual_get_29QSSGLightmapUVGeneratorResult17lightmapUVChannel',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @vertexMap.GET
  def _getVertexMap(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QSSGLightmapUVGeneratorResult::vertexMap' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLightmapUVGeneratorResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<quint32>
    #      QSSGLightmapUVGeneratorResult::vertexMap
    address = self.uglySide.call(
        'ritual_get_29QSSGLightmapUVGeneratorResult9vertexMap',
    )
    return QList['quint32']._cuteInside(address, self)

  @indexData.GET
  def _getIndexData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGLightmapUVGeneratorResult::indexData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGLightmapUVGeneratorResult. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSSGLightmapUVGeneratorResult::indexData
    address = self.uglySide.call(
        'ritual_get_29QSSGLightmapUVGeneratorResult9indexData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @lightmapWidth.GET
  def _getLightmapWidth(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGLightmapUVGeneratorResult::lightmapWidth'.
    """
    #  reads the data member quint32
    #      QSSGLightmapUVGeneratorResult::lightmapWidth
    return self.uglySide.call(
        'ritual_get_29QSSGLightmapUVGeneratorResult13lightmapWidth',
    )

  @lightmapHeight.GET
  def _getLightmapHeight(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGLightmapUVGeneratorResult::lightmapHeight'.
    """
    #  reads the data member quint32
    #      QSSGLightmapUVGeneratorResult::lightmapHeight
    return self.uglySide.call(
        'ritual_get_29QSSGLightmapUVGeneratorResult14lightmapHeight',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSSGLightmapUVGeneratorResult::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapuvgeneratorresult.html#isValid
    """
    #  bool QSSGLightmapUVGeneratorResult::isValid() const
    return self.uglySide.call(
        'ritual_ZNK29QSSGLightmapUVGeneratorResult7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lightmapUVChannel.SET
  def _setLightmapUVChannel(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGLightmapUVGeneratorResult::lightmapUVChannel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('lightmapUVChannel', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGLightmapUVGeneratorResult::lightmapUVChannel
    self.uglySide.call(
        'ritual_set_29QSSGLightmapUVGeneratorResult17lightmapUVChannel',
        self._valueOf(value),
    )

  @vertexMap.SET
  def _setVertexMap(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QSSGLightmapUVGeneratorResult::vertexMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('vertexMap', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QSSGLightmapUVGeneratorResult::vertexMap
    self.uglySide.call(
        'ritual_set_29QSSGLightmapUVGeneratorResult9vertexMap',
        self._valueOf(value),
    )

  @indexData.SET
  def _setIndexData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGLightmapUVGeneratorResult::indexData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('indexData', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGLightmapUVGeneratorResult::indexData
    self.uglySide.call(
        'ritual_set_29QSSGLightmapUVGeneratorResult9indexData',
        self._valueOf(value),
    )

  @lightmapWidth.SET
  def _setLightmapWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGLightmapUVGeneratorResult::lightmapWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lightmapWidth', value, int)
    #  writes the data member quint32
    #      QSSGLightmapUVGeneratorResult::lightmapWidth
    self.uglySide.call(
        'ritual_set_29QSSGLightmapUVGeneratorResult13lightmapWidth', value,
    )

  @lightmapHeight.SET
  def _setLightmapHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGLightmapUVGeneratorResult::lightmapHeight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lightmapHeight', value, int)
    #  writes the data member quint32
    #      QSSGLightmapUVGeneratorResult::lightmapHeight
    self.uglySide.call(
        'ritual_set_29QSSGLightmapUVGeneratorResult14lightmapHeight', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGLightmapUVGeneratorResult:
    """
    Gives a new QSSGLightmapUVGeneratorResult made by Qt's copy constructor:
    a C++ QSSGLightmapUVGeneratorResult of its own, which Python owns,
    holding what this one holds.
    """
    return QSSGLightmapUVGeneratorResult(self)

  def __deepcopy__(self, memo: dict) -> QSSGLightmapUVGeneratorResult:
    """As '__copy__': C++ copies a QSSGLightmapUVGeneratorResult whole."""
    return QSSGLightmapUVGeneratorResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapUVGeneratorResult::QSSGLightmapUVGeneratorResult()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapuvgeneratorresult.html
    """
    #  QSSGLightmapUVGeneratorResult::QSSGLightmapUVGeneratorResult()
    self._noteCreation(
        QSSGLightmapUVGeneratorResult, lambda: Rituals.callFrom(
            'QtQuick3DUtils', 'ritual_ZN29QSSGLightmapUVGeneratorResultC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGLightmapUVGeneratorResult) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapUVGeneratorResult::QSSGLightmapUVGeneratorResult(const
    QSSGLightmapUVGeneratorResult &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapuvgeneratorresult.html

    Parameters
    ----------

    other : QSSGLightmapUVGeneratorResult
      Passed on as a value: Qt reads the C++ QSSGLightmapUVGeneratorResult,
      which stays Python's own.
    """
    #  QSSGLightmapUVGeneratorResult::QSSGLightmapUVGeneratorResult(const
    #      QSSGLightmapUVGeneratorResult &other)
    self._noteCreation(
        QSSGLightmapUVGeneratorResult, lambda: Rituals.callFrom(
            'QtQuick3DUtils',
            'ritual_ZN29QSSGLightmapUVGeneratorResultC1ERKS_',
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
