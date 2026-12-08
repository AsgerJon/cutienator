"""
QPainterClipInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPainterClipInfo to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QRect, QRectF
  from . import QPainterPath, QRegion, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']
  QTransform = WAIT['QTransform']


class QPainterClipInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterClipInfo: a plain Python object standing in
  front of one C++ QPainterClipInfo.

  C++ hands a QPainterClipInfo around as a copy, so every C++
  QPainterClipInfo behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPainterClipInfo yet. It can be made from Python, in 6
  ways; see '__init__'. The data members of Qt's QPainterClipInfo that Python
  can read are attributes, 7 in all: 'clipType', 'matrix', 'operation',
  'path', 'region', 'rect', 'rectf'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterClipInfo::~QPainterClipInfo()': the destructor: Python
    removes its C++ QPainterClipInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPainterClipInfo is created at the first use, not by
    'QPainterClipInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPainterClipInfo back gives a copy the ritual made
    for Python, in a new cute QPainterClipInfo.
  """

  #  The enums Qt writes inside QPainterClipInfo, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ClipType(CuteNum):
    """
    The enum 'QPainterClipInfo::ClipType' of Qt, with the 4 names Qt gives in
    it.
    """

    RegionClip = Kee[int](0)
    PathClip = Kee[int](1)
    RectClip = Kee[int](2)
    RectFClip = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterClipInfo'

  #  Qt's '~QPainterClipInfo()'. Naming it makes this a value class: Python
  #  owns every C++ QPainterClipInfo behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QPainterClipInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPainterClipInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clipType = Field()
  matrix = Field()
  operation = Field()
  path = Field()
  region = Field()
  rect = Field()
  rectf = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipType.GET
  def _getClipType(self) -> ClipType:
    """
    Reads Qt's data member 'QPainterClipInfo::ClipType
    QPainterClipInfo::clipType'.
    """
    #  reads the data member ClipType QPainterClipInfo::clipType
    return QPainterClipInfo.ClipType(self.uglySide.call(
        'ritual_get_16QPainterClipInfo8clipType',
    ))

  @matrix.GET
  def _getMatrix(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QPainterClipInfo::matrix' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPainterClipInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTransform QPainterClipInfo::matrix
    address = self.uglySide.call('ritual_get_16QPainterClipInfo6matrix')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @operation.GET
  def _getOperation(self) -> Qt.ClipOperation:
    """
    Reads Qt's data member 'Qt::ClipOperation QPainterClipInfo::operation'.
    """
    #  reads the data member Qt::ClipOperation QPainterClipInfo::operation
    return Qt.ClipOperation(self.uglySide.call(
        'ritual_get_16QPainterClipInfo9operation',
    ))

  @path.GET
  def _getPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QPainterClipInfo::path' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPainterClipInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPainterPath QPainterClipInfo::path
    address = self.uglySide.call('ritual_get_16QPainterClipInfo4path')
    from . import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @region.GET
  def _getRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QPainterClipInfo::region' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPainterClipInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRegion QPainterClipInfo::region
    address = self.uglySide.call('ritual_get_16QPainterClipInfo6region')
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPainterClipInfo::rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPainterClipInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QPainterClipInfo::rect
    address = self.uglySide.call('ritual_get_16QPainterClipInfo4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @rectf.GET
  def _getRectf(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QPainterClipInfo::rectf' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPainterClipInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QPainterClipInfo::rectf
    address = self.uglySide.call('ritual_get_16QPainterClipInfo5rectf')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipType.SET
  def _setClipType(self, value: ClipType) -> None:
    """
    Writes Qt's data member 'QPainterClipInfo::ClipType
    QPainterClipInfo::clipType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPainterClipInfo.ClipType):
      raise TypeException('clipType', value, QPainterClipInfo.ClipType)
    #  writes the data member ClipType QPainterClipInfo::clipType
    self.uglySide.call('ritual_set_16QPainterClipInfo8clipType', value.value)

  @matrix.SET
  def _setMatrix(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QPainterClipInfo::matrix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('matrix', value, QTransform)
    #  writes the data member QTransform QPainterClipInfo::matrix
    self.uglySide.call(
        'ritual_set_16QPainterClipInfo6matrix', self._valueOf(value),
    )

  @operation.SET
  def _setOperation(self, value: Qt.ClipOperation) -> None:
    """
    Writes Qt's data member 'Qt::ClipOperation QPainterClipInfo::operation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ClipOperation):
      raise TypeException('operation', value, Qt.ClipOperation)
    #  writes the data member Qt::ClipOperation QPainterClipInfo::operation
    self.uglySide.call(
        'ritual_set_16QPainterClipInfo9operation', value.value,
    )

  @path.SET
  def _setPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QPainterClipInfo::path'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('path', value, QPainterPath)
    #  writes the data member QPainterPath QPainterClipInfo::path
    self.uglySide.call(
        'ritual_set_16QPainterClipInfo4path', self._valueOf(value),
    )

  @region.SET
  def _setRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QPainterClipInfo::region'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('region', value, QRegion)
    #  writes the data member QRegion QPainterClipInfo::region
    self.uglySide.call(
        'ritual_set_16QPainterClipInfo6region', self._valueOf(value),
    )

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPainterClipInfo::rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QPainterClipInfo::rect
    self.uglySide.call(
        'ritual_set_16QPainterClipInfo4rect', self._valueOf(value),
    )

  @rectf.SET
  def _setRectf(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QPainterClipInfo::rectf'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('rectf', value, QRectF)
    #  writes the data member QRectF QPainterClipInfo::rectf
    self.uglySide.call(
        'ritual_set_16QPainterClipInfo5rectf', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPainterClipInfo:
    """
    Gives a new QPainterClipInfo made by Qt's copy constructor: a C++
    QPainterClipInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QPainterClipInfo(self)

  def __deepcopy__(self, memo: dict) -> QPainterClipInfo:
    """As '__copy__': C++ copies a QPainterClipInfo whole."""
    return QPainterClipInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPainterClipInfo::QPainterClipInfo()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterclipinfo.html#QPainterClipInfo
    """
    #  QPainterClipInfo::QPainterClipInfo()
    self._noteCreation(QPainterClipInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QPainterClipInfoC1Ev',
    ))

  @overload(QPainterPath, Qt.ClipOperation, QTransform)
  def __init__(
      self,
      p: QPainterPath,
      op: Qt.ClipOperation,
      m: QTransform,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPainterClipInfo::QPainterClipInfo(const
    QPainterPath &p, Qt::ClipOperation op, const QTransform &m)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterclipinfo.html#QPainterClipInfo

    Parameters
    ----------

    p : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    op : Qt.ClipOperation
      Passed on as its number.

    m : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QPainterClipInfo::QPainterClipInfo(const QPainterPath &p,
    #      Qt::ClipOperation op, const QTransform &m)
    self._noteCreation(QPainterClipInfo, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QPainterClipInfoC1ERK12QPainterPathN2Qt13ClipOperationE'
        'RK10QTransform',
        self._valueOf(p), op.value, self._valueOf(m),
    ))

  @overload(QRegion, Qt.ClipOperation, QTransform)
  def __init__(
      self,
      r: QRegion,
      op: Qt.ClipOperation,
      m: QTransform,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPainterClipInfo::QPainterClipInfo(const
    QRegion &r, Qt::ClipOperation op, const QTransform &m)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterclipinfo.html#QPainterClipInfo

    Parameters
    ----------

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    op : Qt.ClipOperation
      Passed on as its number.

    m : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QPainterClipInfo::QPainterClipInfo(const QRegion &r, Qt::ClipOperation
    #      op, const QTransform &m)
    self._noteCreation(QPainterClipInfo, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QPainterClipInfoC1ERK7QRegionN2Qt13ClipOperationERK10QT'
        'ransform',
        self._valueOf(r), op.value, self._valueOf(m),
    ))

  @overload(QRect, Qt.ClipOperation, QTransform)
  def __init__(self, r: QRect, op: Qt.ClipOperation, m: QTransform) -> None:
    """
    Notes what was given, for Qt's 'QPainterClipInfo::QPainterClipInfo(const
    QRect &r, Qt::ClipOperation op, const QTransform &m)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterclipinfo.html#QPainterClipInfo

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    op : Qt.ClipOperation
      Passed on as its number.

    m : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QPainterClipInfo::QPainterClipInfo(const QRect &r, Qt::ClipOperation
    #      op, const QTransform &m)
    self._noteCreation(QPainterClipInfo, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QPainterClipInfoC1ERK5QRectN2Qt13ClipOperationERK10QTra'
        'nsform',
        self._valueOf(r), op.value, self._valueOf(m),
    ))

  @overload(QRectF, Qt.ClipOperation, QTransform)
  def __init__(self, r: QRectF, op: Qt.ClipOperation, m: QTransform) -> None:
    """
    Notes what was given, for Qt's 'QPainterClipInfo::QPainterClipInfo(const
    QRectF &r, Qt::ClipOperation op, const QTransform &m)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterclipinfo.html#QPainterClipInfo

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    op : Qt.ClipOperation
      Passed on as its number.

    m : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QPainterClipInfo::QPainterClipInfo(const QRectF &r, Qt::ClipOperation
    #      op, const QTransform &m)
    self._noteCreation(QPainterClipInfo, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QPainterClipInfoC1ERK6QRectFN2Qt13ClipOperationERK10QTr'
        'ansform',
        self._valueOf(r), op.value, self._valueOf(m),
    ))

  @overload(THIS)
  def __init__(self, other: QPainterClipInfo) -> None:
    """
    Notes what was given, for Qt's 'QPainterClipInfo::QPainterClipInfo(const
    QPainterClipInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterclipinfo.html#QPainterClipInfo

    Parameters
    ----------

    other : QPainterClipInfo
      Passed on as a value: Qt reads the C++ QPainterClipInfo, which stays
      Python's own.
    """
    #  QPainterClipInfo::QPainterClipInfo(const QPainterClipInfo &other)
    self._noteCreation(QPainterClipInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QPainterClipInfoC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QPainterClipInfo>': the list of QPainterClipInfo, which
#  'QList[QPainterClipInfo]' gives. It is made here, so that there is one as
#  soon as there can be a QPainterClipInfo.
QList.createSpecialization(
    QPainterClipInfo, 'value',
    make='ritual_list_make_QPainterClipInfo',
    add='ritual_list_add_QPainterClipInfo',
    size='ritual_list_size_QPainterClipInfo',
    at='ritual_list_at_QPainterClipInfo',
    drop='ritual_list_drop_QPainterClipInfo',
)
