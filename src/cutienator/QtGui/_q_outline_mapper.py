"""
QOutlineMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qoutlinemapper_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOutlineMapper to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRect
  from . import QPainterPath, QTransform, QVectorPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QTransform = WAIT['QTransform']
  QVectorPath = WAIT['QVectorPath']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOutlineMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOutlineMapper: a plain Python object standing in
  front of one C++ QOutlineMapper.

  What exists
  -----------

  Every function of Qt's QOutlineMapper that has a ritual and that Python can
  call so far, 13 names in all: 'setMatrix', 'setClipRect', 'beginOutline',
  'endOutline', 'clipElements', 'convertElements', 'moveTo', 'lineTo',
  'curveTo', 'closeSubpath', 'outline', 'convertPath', 'elementTypes'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QOutlineMapper that Python can read are attributes, 8 in all:
  'm_clip_rect', 'm_clip_trigger_rect', 'controlPointRect',
  'm_subpath_start', 'm_transform', 'm_curve_threshold', 'm_valid',
  'm_in_clip_elements'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QOutlineMapper is created at the first use, not by
    'QOutlineMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOutlineMapper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOutlineMapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOutlineMapper, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_clip_rect = Field()
  m_clip_trigger_rect = Field()
  controlPointRect = Field()
  m_subpath_start = Field()
  m_transform = Field()
  m_curve_threshold = Field()
  m_valid = Field()
  m_in_clip_elements = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clip_rect.GET
  def _getM_clip_rect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QOutlineMapper::m_clip_rect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QOutlineMapper. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QOutlineMapper::m_clip_rect
    address = self.uglySide.call('ritual_get_14QOutlineMapper11m_clip_rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_clip_trigger_rect.GET
  def _getM_clip_trigger_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QOutlineMapper::m_clip_trigger_rect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOutlineMapper. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRectF QOutlineMapper::m_clip_trigger_rect
    address = self.uglySide.call(
        'ritual_get_14QOutlineMapper19m_clip_trigger_rect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @controlPointRect.GET
  def _getControlPointRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QOutlineMapper::controlPointRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOutlineMapper. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRectF QOutlineMapper::controlPointRect
    address = self.uglySide.call(
        'ritual_get_14QOutlineMapper16controlPointRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_subpath_start.GET
  def _getM_subpath_start(self) -> int:
    """
    Reads Qt's data member 'int QOutlineMapper::m_subpath_start'.
    """
    #  reads the data member int QOutlineMapper::m_subpath_start
    return self.uglySide.call('ritual_get_14QOutlineMapper15m_subpath_start')

  @m_transform.GET
  def _getM_transform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QOutlineMapper::m_transform' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QOutlineMapper. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QOutlineMapper::m_transform
    address = self.uglySide.call('ritual_get_14QOutlineMapper11m_transform')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @m_curve_threshold.GET
  def _getM_curve_threshold(self) -> float:
    """
    Reads Qt's data member 'qreal QOutlineMapper::m_curve_threshold'.
    """
    #  reads the data member qreal QOutlineMapper::m_curve_threshold
    return self.uglySide.call(
        'ritual_get_14QOutlineMapper17m_curve_threshold',
    )

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool QOutlineMapper::m_valid'.
    """
    #  reads the data member bool QOutlineMapper::m_valid
    return self.uglySide.call('ritual_get_14QOutlineMapper7m_valid')

  @m_in_clip_elements.GET
  def _getM_in_clip_elements(self) -> bool:
    """
    Reads Qt's data member 'bool QOutlineMapper::m_in_clip_elements'.
    """
    #  reads the data member bool QOutlineMapper::m_in_clip_elements
    return self.uglySide.call(
        'ritual_get_14QOutlineMapper18m_in_clip_elements',
    )

  def elementTypes(self) -> Optional[int]:
    """
    Calls Qt's 'QPainterPath::ElementType *QOutlineMapper::elementTypes()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#elementTypes

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QPainterPath::ElementType *', as a number;
      None when Qt gave back no address.
    """
    #  QPainterPath::ElementType *QOutlineMapper::elementTypes() const
    return self.uglySide.call('ritual_ZNK14QOutlineMapper12elementTypesEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clip_rect.SET
  def _setM_clip_rect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QOutlineMapper::m_clip_rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_clip_rect', value, QRect)
    #  writes the data member QRect QOutlineMapper::m_clip_rect
    self.uglySide.call(
        'ritual_set_14QOutlineMapper11m_clip_rect', self._valueOf(value),
    )

  @m_clip_trigger_rect.SET
  def _setM_clip_trigger_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QOutlineMapper::m_clip_trigger_rect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_clip_trigger_rect', value, QRectF)
    #  writes the data member QRectF QOutlineMapper::m_clip_trigger_rect
    self.uglySide.call(
        'ritual_set_14QOutlineMapper19m_clip_trigger_rect',
        self._valueOf(value),
    )

  @controlPointRect.SET
  def _setControlPointRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QOutlineMapper::controlPointRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('controlPointRect', value, QRectF)
    #  writes the data member QRectF QOutlineMapper::controlPointRect
    self.uglySide.call(
        'ritual_set_14QOutlineMapper16controlPointRect',
        self._valueOf(value),
    )

  @m_subpath_start.SET
  def _setM_subpath_start(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOutlineMapper::m_subpath_start'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_subpath_start', value, int)
    #  writes the data member int QOutlineMapper::m_subpath_start
    self.uglySide.call('ritual_set_14QOutlineMapper15m_subpath_start', value)

  @m_transform.SET
  def _setM_transform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QOutlineMapper::m_transform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_transform', value, QTransform)
    #  writes the data member QTransform QOutlineMapper::m_transform
    self.uglySide.call(
        'ritual_set_14QOutlineMapper11m_transform', self._valueOf(value),
    )

  @m_curve_threshold.SET
  def _setM_curve_threshold(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QOutlineMapper::m_curve_threshold'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_curve_threshold', value, int, float)
    #  writes the data member qreal QOutlineMapper::m_curve_threshold
    self.uglySide.call(
        'ritual_set_14QOutlineMapper17m_curve_threshold', value,
    )

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOutlineMapper::m_valid'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool QOutlineMapper::m_valid
    self.uglySide.call('ritual_set_14QOutlineMapper7m_valid', value)

  @m_in_clip_elements.SET
  def _setM_in_clip_elements(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOutlineMapper::m_in_clip_elements'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_in_clip_elements', value, bool)
    #  writes the data member bool QOutlineMapper::m_in_clip_elements
    self.uglySide.call(
        'ritual_set_14QOutlineMapper18m_in_clip_elements', value,
    )

  @overload(QTransform)
  def setMatrix(self, m: QTransform) -> None:
    """
    Calls Qt's 'void QOutlineMapper::setMatrix(const QTransform &m)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#setMatrix

    Parameters
    ----------

    m : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QOutlineMapper::setMatrix(const QTransform &m)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper9setMatrixERK10QTransform',
        self._valueOf(m),
    )

  @overload(QRect)
  def setClipRect(self, clipRect: QRect) -> None:
    """
    Calls Qt's 'void QOutlineMapper::setClipRect(QRect clipRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#setClipRect

    Parameters
    ----------

    clipRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QOutlineMapper::setClipRect(QRect clipRect)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper11setClipRectE5QRect',
        self._valueOf(clipRect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOutlineMapper::QOutlineMapper()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#QOutlineMapper
    """
    #  QOutlineMapper::QOutlineMapper()
    self._noteCreation(QOutlineMapper, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QOutlineMapperC1Ev',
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

  @overload(Qt.FillRule)
  def beginOutline(self, fillRule: Qt.FillRule) -> None:
    """
    Calls Qt's 'void QOutlineMapper::beginOutline(Qt::FillRule fillRule)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#beginOutline

    Parameters
    ----------

    fillRule : Qt.FillRule
      Passed on as its number.
    """
    #  void QOutlineMapper::beginOutline(Qt::FillRule fillRule)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper12beginOutlineEN2Qt8FillRuleE',
        fillRule.value,
    )

  def endOutline(self) -> None:
    """
    Calls Qt's 'void QOutlineMapper::endOutline()'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#endOutline
    """
    #  void QOutlineMapper::endOutline()
    self.uglySide.call('ritual_ZN14QOutlineMapper10endOutlineEv')

  @overload(QPointF, int, int)
  @overload(QPointF, NoneType, int)
  @overload(NoneType, int, int)
  @overload(NoneType, NoneType, int)
  def clipElements(
      self,
      points: Optional[QPointF],
      types: Optional[int],
      count: int,
  ) -> None:
    """
    Calls Qt's 'void QOutlineMapper::clipElements(const QPointF *points,
    const QPainterPath::ElementType *types, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#clipElements

    Parameters
    ----------

    points : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : Optional[int]
      The address of a 'QPainterPath::ElementType', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    count : int
      Passed on as it is.
    """
    #  void QOutlineMapper::clipElements(const QPointF *points, const
    #      QPainterPath::ElementType *types, int count)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper12clipElementsEPK7QPointFPKN12QPainterPat'
        'h11ElementTypeEi',
        self._addressOf(points, 'QPointF'), types, count,
    )

  @overload(QPointF, int, int)
  @overload(QPointF, NoneType, int)
  @overload(NoneType, int, int)
  @overload(NoneType, NoneType, int)
  def convertElements(
      self,
      points: Optional[QPointF],
      types: Optional[int],
      count: int,
  ) -> None:
    """
    Calls Qt's 'void QOutlineMapper::convertElements(const QPointF *points,
    const QPainterPath::ElementType *types, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoutlinemapper.html#convertElements

    Parameters
    ----------

    points : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : Optional[int]
      The address of a 'QPainterPath::ElementType', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    count : int
      Passed on as it is.
    """
    #  void QOutlineMapper::convertElements(const QPointF *points, const
    #      QPainterPath::ElementType *types, int count)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper15convertElementsEPK7QPointFPKN12QPainter'
        'Path11ElementTypeEi',
        self._addressOf(points, 'QPointF'), types, count,
    )

  @overload(QPointF)
  def moveTo(self, pt: QPointF) -> None:
    """
    Calls Qt's 'void QOutlineMapper::moveTo(const QPointF &pt)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#moveTo

    Parameters
    ----------

    pt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QOutlineMapper::moveTo(const QPointF &pt)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper6moveToERK7QPointF',
        self._valueOf(pt, 'QPointF'),
    )

  @overload(QPointF)
  def lineTo(self, pt: QPointF) -> None:
    """
    Calls Qt's 'void QOutlineMapper::lineTo(const QPointF &pt)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#lineTo

    Parameters
    ----------

    pt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QOutlineMapper::lineTo(const QPointF &pt)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper6lineToERK7QPointF',
        self._valueOf(pt, 'QPointF'),
    )

  @overload(QPointF, QPointF, QPointF)
  def curveTo(self, cp1: QPointF, cp2: QPointF, ep: QPointF) -> None:
    """
    Calls Qt's 'void QOutlineMapper::curveTo(const QPointF &cp1, const
    QPointF &cp2, const QPointF &ep)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#curveTo

    Parameters
    ----------

    cp1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    cp2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    ep : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QOutlineMapper::curveTo(const QPointF &cp1, const QPointF &cp2,
    #      const QPointF &ep)
    self.uglySide.call(
        'ritual_ZN14QOutlineMapper7curveToERK7QPointFS2_S2_',
        self._valueOf(cp1, 'QPointF'), self._valueOf(cp2, 'QPointF'),
        self._valueOf(ep, 'QPointF'),
    )

  def closeSubpath(self) -> None:
    """
    Calls Qt's 'void QOutlineMapper::closeSubpath()'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#closeSubpath
    """
    #  void QOutlineMapper::closeSubpath()
    self.uglySide.call('ritual_ZN14QOutlineMapper12closeSubpathEv')

  def outline(self) -> Optional[int]:
    """
    Calls Qt's 'QT_FT_Outline *QOutlineMapper::outline()'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#outline

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QT_FT_Outline *', as a number; None when
      Qt gave back no address.
    """
    #  QT_FT_Outline *QOutlineMapper::outline()
    return self.uglySide.call('ritual_ZN14QOutlineMapper7outlineEv')

  @overload(QPainterPath)
  def convertPath(self, path: QPainterPath) -> Optional[int]:
    """
    Calls Qt's 'QT_FT_Outline *QOutlineMapper::convertPath(const QPainterPath
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#convertPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QT_FT_Outline *', as a number; None when
      Qt gave back no address.
    """
    #  QT_FT_Outline *QOutlineMapper::convertPath(const QPainterPath &path)
    return self.uglySide.call(
        'ritual_ZN14QOutlineMapper11convertPathERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(QVectorPath)
  def convertPath(self, path: QVectorPath) -> Optional[int]:
    """
    Calls Qt's 'QT_FT_Outline *QOutlineMapper::convertPath(const QVectorPath
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qoutlinemapper.html#convertPath

    Parameters
    ----------

    path : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QT_FT_Outline *', as a number; None when
      Qt gave back no address.
    """
    #  QT_FT_Outline *QOutlineMapper::convertPath(const QVectorPath &path)
    return self.uglySide.call(
        'ritual_ZN14QOutlineMapper11convertPathERK11QVectorPath',
        self._addressOf(path),
    )
