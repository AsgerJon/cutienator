"""
QDistanceFieldData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdistancefield_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDistanceFieldData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from . import QPainterPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QSize = WAIT['QSize']


class QDistanceFieldData(QSharedData):
  """
  The cute side of Qt's QDistanceFieldData: a plain Python object standing in
  front of one C++ QDistanceFieldData.

  It is built on the cute 'QSharedData', as Qt's QDistanceFieldData is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QDistanceFieldData around as a copy, so every C++
  QDistanceFieldData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDistanceFieldData that has a ritual and that Python
  can call so far, 1 name in all: 'create'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDistanceFieldData that
  Python can read are attributes, 4 in all: 'glyph', 'width', 'height',
  'nbytes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDistanceFieldData::~QDistanceFieldData()': the destructor: Python
    removes its C++ QDistanceFieldData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDistanceFieldData is created at the first use, not by
    'QDistanceFieldData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDistanceFieldData back gives a copy the ritual made
    for Python, in a new cute QDistanceFieldData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSize)
  def create(size: QSize) -> Optional[QDistanceFieldData]:
    """
    Calls Qt's 'QDistanceFieldData *QDistanceFieldData::create(const QSize
    &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qdistancefielddata.html#create

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    Optional[QDistanceFieldData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDistanceFieldData *QDistanceFieldData::create(const QSize &size)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QDistanceFieldData6createERK5QSize',
        CuteMixin._valueOf(size),
    )
    return QDistanceFieldData._cuteAt(address)

  @staticmethod
  @overload(QPainterPath, bool)
  def create(
      path: QPainterPath,
      doubleResolution: bool,
  ) -> Optional[QDistanceFieldData]:
    """
    Calls Qt's 'QDistanceFieldData *QDistanceFieldData::create(const
    QPainterPath &path, bool doubleResolution)'.

    Qt's own words: https://doc.qt.io/qt-6/qdistancefielddata.html#create

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    doubleResolution : bool
      Passed on as it is.

    Returns
    -------

    Optional[QDistanceFieldData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDistanceFieldData *QDistanceFieldData::create(const QPainterPath
    #      &path, bool doubleResolution)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QDistanceFieldData6createERK12QPainterPathb',
        CuteMixin._valueOf(path), doubleResolution,
    )
    return QDistanceFieldData._cuteAt(address)

  @staticmethod
  @overload(QSize, QPainterPath, bool)
  def create(
      size: QSize,
      path: QPainterPath,
      doubleResolution: bool,
  ) -> Optional[QDistanceFieldData]:
    """
    Calls Qt's 'QDistanceFieldData *QDistanceFieldData::create(QSize size,
    const QPainterPath &path, bool doubleResolution)'.

    Qt's own words: https://doc.qt.io/qt-6/qdistancefielddata.html#create

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    doubleResolution : bool
      Passed on as it is.

    Returns
    -------

    Optional[QDistanceFieldData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDistanceFieldData *QDistanceFieldData::create(QSize size, const
    #      QPainterPath &path, bool doubleResolution)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QDistanceFieldData6createE5QSizeRK12QPainterPathb',
        CuteMixin._valueOf(size), CuteMixin._valueOf(path), doubleResolution,
    )
    return QDistanceFieldData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDistanceFieldData'

  #  Qt's '~QDistanceFieldData()'. Naming it makes this a value class: Python
  #  owns every C++ QDistanceFieldData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QDistanceFieldDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDistanceFieldData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  glyph = Field()
  width = Field()
  height = Field()
  nbytes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glyph.GET
  def _getGlyph(self) -> int:
    """
    Reads Qt's data member 'glyph_t QDistanceFieldData::glyph'.
    """
    #  reads the data member glyph_t QDistanceFieldData::glyph
    return self.uglySide.call('ritual_get_18QDistanceFieldData5glyph')

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QDistanceFieldData::width'.
    """
    #  reads the data member int QDistanceFieldData::width
    return self.uglySide.call('ritual_get_18QDistanceFieldData5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QDistanceFieldData::height'.
    """
    #  reads the data member int QDistanceFieldData::height
    return self.uglySide.call('ritual_get_18QDistanceFieldData6height')

  @nbytes.GET
  def _getNbytes(self) -> int:
    """
    Reads Qt's data member 'int QDistanceFieldData::nbytes'.
    """
    #  reads the data member int QDistanceFieldData::nbytes
    return self.uglySide.call('ritual_get_18QDistanceFieldData6nbytes')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glyph.SET
  def _setGlyph(self, value: int) -> None:
    """
    Writes Qt's data member 'glyph_t QDistanceFieldData::glyph'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glyph', value, int)
    #  writes the data member glyph_t QDistanceFieldData::glyph
    self.uglySide.call('ritual_set_18QDistanceFieldData5glyph', value)

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDistanceFieldData::width'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QDistanceFieldData::width
    self.uglySide.call('ritual_set_18QDistanceFieldData5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDistanceFieldData::height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QDistanceFieldData::height
    self.uglySide.call('ritual_set_18QDistanceFieldData6height', value)

  @nbytes.SET
  def _setNbytes(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDistanceFieldData::nbytes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nbytes', value, int)
    #  writes the data member int QDistanceFieldData::nbytes
    self.uglySide.call('ritual_set_18QDistanceFieldData6nbytes', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDistanceFieldData:
    """
    Gives a new QDistanceFieldData made by Qt's copy constructor: a C++
    QDistanceFieldData of its own, which Python owns, holding what this one
    holds.
    """
    return QDistanceFieldData(self)

  def __deepcopy__(self, memo: dict) -> QDistanceFieldData:
    """As '__copy__': C++ copies a QDistanceFieldData whole."""
    return QDistanceFieldData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDistanceFieldData::QDistanceFieldData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdistancefielddata.html#QDistanceFieldData
    """
    #  QDistanceFieldData::QDistanceFieldData()
    self._noteCreation(QDistanceFieldData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QDistanceFieldDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDistanceFieldData) -> None:
    """
    Notes what was given, for Qt's
    'QDistanceFieldData::QDistanceFieldData(const QDistanceFieldData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdistancefielddata.html#QDistanceFieldData

    Parameters
    ----------

    other : QDistanceFieldData
      Passed on as a value: Qt reads the C++ QDistanceFieldData, which stays
      Python's own.
    """
    #  QDistanceFieldData::QDistanceFieldData(const QDistanceFieldData
    #      &other)
    self._noteCreation(QDistanceFieldData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QDistanceFieldDataC1ERKS_',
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
