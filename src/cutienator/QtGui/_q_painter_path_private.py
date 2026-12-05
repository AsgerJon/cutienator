"""
QPainterPathPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpainterpath_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPainterPathPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QPainterPath

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QPointF
  from . import QBezier, QVectorPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPainterPathPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterPathPrivate: a plain Python object standing
  in front of one C++ QPainterPathPrivate.

  C++ hands a QPainterPathPrivate around as a copy, so every C++
  QPainterPathPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPainterPathPrivate that has a ritual and that
  Python can call so far, 15 names in all: 'isClosed', 'close',
  'maybeMoveTo', 'clear', 'endPointOfElement', 'computeRunLengths',
  'elementAtLength', 'elementAtT', 'bezierAtT', 'appendTrimmedElement',
  'appendStartOfElement', 'appendEndOfElement', 'appendSliceOfElement',
  'appendElementRange', 'vectorPath'. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QPainterPathPrivate that Python
  can read are attributes, 12 in all: 'elements', 'm_runLengths', 'bounds',
  'controlBounds', 'cStart', 'require_moveTo', 'dirtyBounds',
  'dirtyControlBounds', 'dirtyRunLengths', 'convex', 'hasWindingFill',
  'cacheEnabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterPathPrivate::~QPainterPathPrivate()': the destructor:
    Python removes its C++ QPainterPathPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 22 functions Qt declares: 2 written with the class 'QPainterPath',
  which declares it as well and stands first in it; 1 forbidden.

  What to expect
  --------------

  - The C++ QPainterPathPrivate is created at the first use, not by
    'QPainterPathPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPainterPathPrivate back gives a copy the ritual made
    for Python, in a new cute QPainterPathPrivate.
  """

  #  The enums Qt writes inside QPainterPathPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class TrimFlags(CuteNum):
    """
    The enum 'QPainterPathPrivate::TrimFlags' of Qt, with the 2 names Qt
    gives in it.
    """

    TrimStart = Kee[int](1)
    TrimEnd = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterPathPrivate'

  #  What C++ makes a QPainterPathPrivate of, unasked, where a
  #  QPainterPathPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QPainterPathPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPointF',)

  #  Qt's '~QPainterPathPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPainterPathPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QPainterPathPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPainterPathPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  elements = Field()
  m_runLengths = Field()
  bounds = Field()
  controlBounds = Field()
  cStart = Field()
  require_moveTo = Field()
  dirtyBounds = Field()
  dirtyControlBounds = Field()
  dirtyRunLengths = Field()
  convex = Field()
  hasWindingFill = Field()
  cacheEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elements.GET
  def _getElements(self) -> QList[QPainterPath.Element]:
    """
    Reads Qt's data member 'QList<QPainterPath::Element>
    QPainterPathPrivate::elements' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QPainterPathPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QPainterPath::Element>
    #      QPainterPathPrivate::elements
    address = self.uglySide.call('ritual_get_19QPainterPathPrivate8elements')
    return QList[QPainterPath.Element]._cuteInside(address, self)

  @m_runLengths.GET
  def _getM_runLengths(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QPainterPathPrivate::m_runLengths'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPainterPathPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QPainterPathPrivate::m_runLengths
    address = self.uglySide.call(
        'ritual_get_19QPainterPathPrivate12m_runLengths',
    )
    return QList[float]._cuteInside(address, self)

  @bounds.GET
  def _getBounds(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QPainterPathPrivate::bounds' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPainterPathPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF QPainterPathPrivate::bounds
    address = self.uglySide.call('ritual_get_19QPainterPathPrivate6bounds')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @controlBounds.GET
  def _getControlBounds(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QPainterPathPrivate::controlBounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPainterPathPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QPainterPathPrivate::controlBounds
    address = self.uglySide.call(
        'ritual_get_19QPainterPathPrivate13controlBounds',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @cStart.GET
  def _getCStart(self) -> int:
    """
    Reads Qt's data member 'int QPainterPathPrivate::cStart'.
    """
    #  reads the data member int QPainterPathPrivate::cStart
    return self.uglySide.call('ritual_get_19QPainterPathPrivate6cStart')

  @require_moveTo.GET
  def _getRequire_moveTo(self) -> bool:
    """
    Reads Qt's data member 'bool QPainterPathPrivate::require_moveTo'.
    """
    #  reads the data member bool QPainterPathPrivate::require_moveTo
    return self.uglySide.call(
        'ritual_get_19QPainterPathPrivate14require_moveTo',
    )

  @dirtyBounds.GET
  def _getDirtyBounds(self) -> bool:
    """
    Reads Qt's data member 'bool QPainterPathPrivate::dirtyBounds'.
    """
    #  reads the data member bool QPainterPathPrivate::dirtyBounds
    return self.uglySide.call(
        'ritual_get_19QPainterPathPrivate11dirtyBounds',
    )

  @dirtyControlBounds.GET
  def _getDirtyControlBounds(self) -> bool:
    """
    Reads Qt's data member 'bool QPainterPathPrivate::dirtyControlBounds'.
    """
    #  reads the data member bool QPainterPathPrivate::dirtyControlBounds
    return self.uglySide.call(
        'ritual_get_19QPainterPathPrivate18dirtyControlBounds',
    )

  @dirtyRunLengths.GET
  def _getDirtyRunLengths(self) -> bool:
    """
    Reads Qt's data member 'bool QPainterPathPrivate::dirtyRunLengths'.
    """
    #  reads the data member bool QPainterPathPrivate::dirtyRunLengths
    return self.uglySide.call(
        'ritual_get_19QPainterPathPrivate15dirtyRunLengths',
    )

  @convex.GET
  def _getConvex(self) -> bool:
    """
    Reads Qt's data member 'bool QPainterPathPrivate::convex'.
    """
    #  reads the data member bool QPainterPathPrivate::convex
    return self.uglySide.call('ritual_get_19QPainterPathPrivate6convex')

  @hasWindingFill.GET
  def _getHasWindingFill(self) -> bool:
    """
    Reads Qt's data member 'bool QPainterPathPrivate::hasWindingFill'.
    """
    #  reads the data member bool QPainterPathPrivate::hasWindingFill
    return self.uglySide.call(
        'ritual_get_19QPainterPathPrivate14hasWindingFill',
    )

  @cacheEnabled.GET
  def _getCacheEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QPainterPathPrivate::cacheEnabled'.
    """
    #  reads the data member bool QPainterPathPrivate::cacheEnabled
    return self.uglySide.call(
        'ritual_get_19QPainterPathPrivate12cacheEnabled',
    )

  def isClosed(self) -> bool:
    """
    Calls Qt's 'bool QPainterPathPrivate::isClosed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathprivate.html#isClosed
    """
    #  bool QPainterPathPrivate::isClosed() const
    return self.uglySide.call('ritual_ZNK19QPainterPathPrivate8isClosedEv')

  @overload(int)
  def endPointOfElement(self, elemIdx: int) -> QPointF:
    """
    Calls Qt's 'QPointF QPainterPathPrivate::endPointOfElement(int elemIdx)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#endPointOfElement

    Parameters
    ----------

    elemIdx : int
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QPainterPathPrivate::endPointOfElement(int elemIdx) const
    address = self.uglySide.call(
        'ritual_ZNK19QPainterPathPrivate17endPointOfElementEi', elemIdx,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QPainterPath, float)
  def bezierAtT(
      self,
      path: QPainterPath,
      t: float,
  ) -> Tuple[QBezier, float, float]:
    """
    Calls Qt's 'QBezier QPainterPathPrivate::bezierAtT(const QPainterPath
    &path, qreal t, qreal *startingLength, qreal *bezierLength) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathprivate.html#bezierAtT

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    t : float
      Passed on as it is.

    Returns
    -------

    Tuple[QBezier, float, float]
      A new cute QBezier around the copy Qt gave back. Python owns it. Then
      what Qt left in 'startingLength' and 'bezierLength'.
    """
    #  QBezier QPainterPathPrivate::bezierAtT(const QPainterPath &path, qreal
    #      t, qreal *startingLength, qreal *bezierLength) const
    startingLength = ctypes.c_double()
    bezierLength = ctypes.c_double()
    address = self.uglySide.call(
        'ritual_ZNK19QPainterPathPrivate9bezierAtTERK12QPainterPathdPdS3_',
        self._valueOf(path), t, ctypes.addressof(startingLength),
        ctypes.addressof(bezierLength),
    )
    from . import QBezier
    given = QBezier._cuteOwning(address)
    return given, startingLength.value, bezierLength.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elements.SET
  def _setElements(self, value: QList[QPainterPath.Element]) -> None:
    """
    Writes Qt's data member 'QList<QPainterPath::Element>
    QPainterPathPrivate::elements'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPainterPath.Element](value)
    if not isinstance(value, QList[QPainterPath.Element]):
      raise TypeException('elements', value, QList[QPainterPath.Element])
    #  writes the data member QList<QPainterPath::Element>
    #      QPainterPathPrivate::elements
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate8elements', self._valueOf(value),
    )

  @m_runLengths.SET
  def _setM_runLengths(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QPainterPathPrivate::m_runLengths'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_runLengths', value, QList[float])
    #  writes the data member QList<qreal> QPainterPathPrivate::m_runLengths
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate12m_runLengths',
        self._valueOf(value),
    )

  @bounds.SET
  def _setBounds(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QPainterPathPrivate::bounds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('bounds', value, QRectF)
    #  writes the data member QRectF QPainterPathPrivate::bounds
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate6bounds', self._valueOf(value),
    )

  @controlBounds.SET
  def _setControlBounds(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QPainterPathPrivate::controlBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('controlBounds', value, QRectF)
    #  writes the data member QRectF QPainterPathPrivate::controlBounds
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate13controlBounds',
        self._valueOf(value),
    )

  @cStart.SET
  def _setCStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterPathPrivate::cStart'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cStart', value, int)
    #  writes the data member int QPainterPathPrivate::cStart
    self.uglySide.call('ritual_set_19QPainterPathPrivate6cStart', value)

  @require_moveTo.SET
  def _setRequire_moveTo(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPainterPathPrivate::require_moveTo'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('require_moveTo', value, bool)
    #  writes the data member bool QPainterPathPrivate::require_moveTo
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate14require_moveTo', value,
    )

  @dirtyBounds.SET
  def _setDirtyBounds(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPainterPathPrivate::dirtyBounds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirtyBounds', value, bool)
    #  writes the data member bool QPainterPathPrivate::dirtyBounds
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate11dirtyBounds', value,
    )

  @dirtyControlBounds.SET
  def _setDirtyControlBounds(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPainterPathPrivate::dirtyControlBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirtyControlBounds', value, bool)
    #  writes the data member bool QPainterPathPrivate::dirtyControlBounds
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate18dirtyControlBounds', value,
    )

  @dirtyRunLengths.SET
  def _setDirtyRunLengths(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPainterPathPrivate::dirtyRunLengths'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirtyRunLengths', value, bool)
    #  writes the data member bool QPainterPathPrivate::dirtyRunLengths
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate15dirtyRunLengths', value,
    )

  @convex.SET
  def _setConvex(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPainterPathPrivate::convex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('convex', value, bool)
    #  writes the data member bool QPainterPathPrivate::convex
    self.uglySide.call('ritual_set_19QPainterPathPrivate6convex', value)

  @hasWindingFill.SET
  def _setHasWindingFill(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPainterPathPrivate::hasWindingFill'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasWindingFill', value, bool)
    #  writes the data member bool QPainterPathPrivate::hasWindingFill
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate14hasWindingFill', value,
    )

  @cacheEnabled.SET
  def _setCacheEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPainterPathPrivate::cacheEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cacheEnabled', value, bool)
    #  writes the data member bool QPainterPathPrivate::cacheEnabled
    self.uglySide.call(
        'ritual_set_19QPainterPathPrivate12cacheEnabled', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPainterPathPrivate:
    """
    Gives a new QPainterPathPrivate made by Qt's copy constructor: a C++
    QPainterPathPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPainterPathPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPainterPathPrivate:
    """As '__copy__': C++ copies a QPainterPathPrivate whole."""
    return QPainterPathPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPainterPathPrivate::QPainterPathPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#QPainterPathPrivate
    """
    #  QPainterPathPrivate::QPainterPathPrivate()
    self._noteCreation(QPainterPathPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPainterPathPrivateC1Ev',
    ))

  @overload(QPointF)
  def __init__(self, startPoint: QPointF) -> None:
    """
    Notes what was given, for Qt's
    'QPainterPathPrivate::QPainterPathPrivate(QPointF startPoint)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#QPainterPathPrivate

    Parameters
    ----------

    startPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QPainterPathPrivate::QPainterPathPrivate(QPointF startPoint)
    self._noteCreation(QPainterPathPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPainterPathPrivateC1E7QPointF',
        self._valueOf(startPoint, 'QPointF'),
    ))

  @overload(THIS)
  def __init__(self, other: QPainterPathPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPainterPathPrivate::QPainterPathPrivate(const QPainterPathPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#QPainterPathPrivate

    Parameters
    ----------

    other : QPainterPathPrivate
      Passed on as a value: Qt reads the C++ QPainterPathPrivate, which stays
      Python's own.
    """
    #  QPainterPathPrivate::QPainterPathPrivate(const QPainterPathPrivate
    #      &other)
    self._noteCreation(QPainterPathPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPainterPathPrivateC1ERKS_',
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

  def close(self) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathprivate.html#close
    """
    #  void QPainterPathPrivate::close()
    self.uglySide.call('ritual_ZN19QPainterPathPrivate5closeEv')

  def maybeMoveTo(self) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::maybeMoveTo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#maybeMoveTo
    """
    #  void QPainterPathPrivate::maybeMoveTo()
    self.uglySide.call('ritual_ZN19QPainterPathPrivate11maybeMoveToEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathprivate.html#clear
    """
    #  void QPainterPathPrivate::clear()
    self.uglySide.call('ritual_ZN19QPainterPathPrivate5clearEv')

  def computeRunLengths(self) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::computeRunLengths()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#computeRunLengths
    """
    #  void QPainterPathPrivate::computeRunLengths()
    self.uglySide.call('ritual_ZN19QPainterPathPrivate17computeRunLengthsEv')

  @overload(float)
  def elementAtLength(self, len: float) -> int:
    """
    Calls Qt's 'int QPainterPathPrivate::elementAtLength(qreal len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#elementAtLength

    Parameters
    ----------

    len : float
      Passed on as it is.
    """
    #  int QPainterPathPrivate::elementAtLength(qreal len)
    return self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate15elementAtLengthEd', len,
    )

  @overload(float)
  def elementAtT(self, t: float) -> int:
    """
    Calls Qt's 'int QPainterPathPrivate::elementAtT(qreal t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#elementAtT

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  int QPainterPathPrivate::elementAtT(qreal t)
    return self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate10elementAtTEd', t,
    )

  @overload(QPainterPath, int, int, float, float)
  @overload(NoneType, int, int, float, float)
  def appendTrimmedElement(
      self,
      to: Optional[QPainterPath],
      elemIdx: int,
      trimFlags: int,
      startLen: float,
      endLen: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::appendTrimmedElement(QPainterPath
    *to, int elemIdx, int trimFlags, qreal startLen, qreal endLen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#appendTrimmedElement

    Parameters
    ----------

    to : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elemIdx : int
      Passed on as it is.

    trimFlags : int
      Passed on as it is.

    startLen : float
      Passed on as it is.

    endLen : float
      Passed on as it is.
    """
    #  void QPainterPathPrivate::appendTrimmedElement(QPainterPath *to, int
    #      elemIdx, int trimFlags, qreal startLen, qreal endLen)
    self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate20appendTrimmedElementEP12QPainterPa'
        'thiidd',
        self._addressOf(to), elemIdx, trimFlags, startLen, endLen,
    )

  @overload(QPainterPath, int, float)
  @overload(NoneType, int, float)
  def appendStartOfElement(
      self,
      to: Optional[QPainterPath],
      elemIdx: int,
      len: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::appendStartOfElement(QPainterPath
    *to, int elemIdx, qreal len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#appendStartOfElement

    Parameters
    ----------

    to : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elemIdx : int
      Passed on as it is.

    len : float
      Passed on as it is.
    """
    #  void QPainterPathPrivate::appendStartOfElement(QPainterPath *to, int
    #      elemIdx, qreal len)
    self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate20appendStartOfElementEP12QPainterPa'
        'thid',
        self._addressOf(to), elemIdx, len,
    )

  @overload(QPainterPath, int, float)
  @overload(NoneType, int, float)
  def appendEndOfElement(
      self,
      to: Optional[QPainterPath],
      elemIdx: int,
      len: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::appendEndOfElement(QPainterPath
    *to, int elemIdx, qreal len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#appendEndOfElement

    Parameters
    ----------

    to : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elemIdx : int
      Passed on as it is.

    len : float
      Passed on as it is.
    """
    #  void QPainterPathPrivate::appendEndOfElement(QPainterPath *to, int
    #      elemIdx, qreal len)
    self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate18appendEndOfElementEP12QPainterPath'
        'id',
        self._addressOf(to), elemIdx, len,
    )

  @overload(QPainterPath, int, float, float)
  @overload(NoneType, int, float, float)
  def appendSliceOfElement(
      self,
      to: Optional[QPainterPath],
      elemIdx: int,
      fromLen: float,
      toLen: float,
  ) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::appendSliceOfElement(QPainterPath
    *to, int elemIdx, qreal fromLen, qreal toLen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#appendSliceOfElement

    Parameters
    ----------

    to : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elemIdx : int
      Passed on as it is.

    fromLen : float
      Passed on as it is.

    toLen : float
      Passed on as it is.
    """
    #  void QPainterPathPrivate::appendSliceOfElement(QPainterPath *to, int
    #      elemIdx, qreal fromLen, qreal toLen)
    self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate20appendSliceOfElementEP12QPainterPa'
        'thidd',
        self._addressOf(to), elemIdx, fromLen, toLen,
    )

  @overload(QPainterPath, int, int)
  @overload(NoneType, int, int)
  def appendElementRange(
      self,
      to: Optional[QPainterPath],
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void QPainterPathPrivate::appendElementRange(QPainterPath
    *to, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#appendElementRange

    Parameters
    ----------

    to : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QPainterPathPrivate::appendElementRange(QPainterPath *to, int
    #      first, int last)
    self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate18appendElementRangeEP12QPainterPath'
        'ii',
        self._addressOf(to), first, last,
    )

  def vectorPath(self) -> Optional[QVectorPath]:
    """
    Calls Qt's 'const QVectorPath &QPainterPathPrivate::vectorPath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathprivate.html#vectorPath

    Returns
    -------

    Optional[QVectorPath]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QVectorPath &QPainterPathPrivate::vectorPath()
    address = self.uglySide.call(
        'ritual_ZN19QPainterPathPrivate10vectorPathEv',
    )
    from . import QVectorPath
    return QVectorPath._cuteAt(address)
