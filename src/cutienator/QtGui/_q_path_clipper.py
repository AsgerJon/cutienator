"""
QPathClipper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPathClipper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from . import QPainterPath, QWingedEdge
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QRectF = WAIT['QRectF']
  QWingedEdge = WAIT['QWingedEdge']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPathClipper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPathClipper: a plain Python object standing in front
  of one C++ QPathClipper.

  What exists
  -----------

  Every function of Qt's QPathClipper that has a ritual and that Python can
  call so far, 6 names in all: 'clip', 'intersect', 'contains', 'pathToRect',
  'handleCrossingEdges', 'doClip'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QPathClipper that Python can read are
  attributes, 5 in all: 'subjectPath', 'clipPath', 'op', 'aMask', 'bMask';
  see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QPathClipper is created at the first use, not by
    'QPathClipper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPathClipper.
  - Qt's QPathClipper has static functions beside functions of the object at
    'intersect'. Through an object, as in C++, a call only a static function
    takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QPathClipper, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ClipperMode(CuteNum):
    """
    The enum 'QPathClipper::ClipperMode' of Qt, with the 2 names Qt gives in
    it.
    """

    ClipMode = Kee[int](0)
    CheckMode = Kee[int](1)

  class Operation(CuteNum):
    """
    The enum 'QPathClipper::Operation' of Qt, with the 4 names Qt gives in
    it.
    """

    BoolAnd = Kee[int](0)
    BoolOr = Kee[int](1)
    BoolSub = Kee[int](2)
    Simplify = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPainterPath)
  @overload(QPainterPath, QRectF)
  @overload(QPainterPath, NoneType)
  def pathToRect(path: QPainterPath, rect: Optional[QRectF] = None) -> bool:
    """
    Calls Qt's 'bool QPathClipper::pathToRect(const QPainterPath &path,
    QRectF *rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathclipper.html#pathToRect

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    rect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QPathClipper::pathToRect(const QPainterPath &path, QRectF *rect)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QPathClipper10pathToRectERK12QPainterPathP6QRectF',
        CuteMixin._valueOf(path), CuteMixin._addressOf(rect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPathClipper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPathClipper, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  subjectPath = Field()
  clipPath = Field()
  op = Field()
  aMask = Field()
  bMask = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subjectPath.GET
  def _getSubjectPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QPathClipper::subjectPath' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPathClipper. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath QPathClipper::subjectPath
    address = self.uglySide.call('ritual_get_12QPathClipper11subjectPath')
    from . import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @clipPath.GET
  def _getClipPath(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QPathClipper::clipPath' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPathClipper. It keeps this object alive while it is held.
    """
    #  reads the data member QPainterPath QPathClipper::clipPath
    address = self.uglySide.call('ritual_get_12QPathClipper8clipPath')
    from . import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @op.GET
  def _getOp(self) -> Operation:
    """
    Reads Qt's data member 'QPathClipper::Operation QPathClipper::op'.
    """
    #  reads the data member Operation QPathClipper::op
    return QPathClipper.Operation(self.uglySide.call(
        'ritual_get_12QPathClipper2op',
    ))

  @aMask.GET
  def _getAMask(self) -> int:
    """
    Reads Qt's data member 'int QPathClipper::aMask'.
    """
    #  reads the data member int QPathClipper::aMask
    return self.uglySide.call('ritual_get_12QPathClipper5aMask')

  @bMask.GET
  def _getBMask(self) -> int:
    """
    Reads Qt's data member 'int QPathClipper::bMask'.
    """
    #  reads the data member int QPathClipper::bMask
    return self.uglySide.call('ritual_get_12QPathClipper5bMask')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subjectPath.SET
  def _setSubjectPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QPathClipper::subjectPath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('subjectPath', value, QPainterPath)
    #  writes the data member QPainterPath QPathClipper::subjectPath
    self.uglySide.call(
        'ritual_set_12QPathClipper11subjectPath', self._valueOf(value),
    )

  @clipPath.SET
  def _setClipPath(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QPathClipper::clipPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('clipPath', value, QPainterPath)
    #  writes the data member QPainterPath QPathClipper::clipPath
    self.uglySide.call(
        'ritual_set_12QPathClipper8clipPath', self._valueOf(value),
    )

  @op.SET
  def _setOp(self, value: Operation) -> None:
    """
    Writes Qt's data member 'QPathClipper::Operation QPathClipper::op'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPathClipper.Operation):
      raise TypeException('op', value, QPathClipper.Operation)
    #  writes the data member Operation QPathClipper::op
    self.uglySide.call('ritual_set_12QPathClipper2op', value.value)

  @aMask.SET
  def _setAMask(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPathClipper::aMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('aMask', value, int)
    #  writes the data member int QPathClipper::aMask
    self.uglySide.call('ritual_set_12QPathClipper5aMask', value)

  @bMask.SET
  def _setBMask(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPathClipper::bMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bMask', value, int)
    #  writes the data member int QPathClipper::bMask
    self.uglySide.call('ritual_set_12QPathClipper5bMask', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPainterPath, QPainterPath)
  def __init__(self, subject: QPainterPath, clip: QPainterPath) -> None:
    """
    Notes what was given, for Qt's 'QPathClipper::QPathClipper(const
    QPainterPath &subject, const QPainterPath &clip)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qpathclipper.html#QPathClipper

    Parameters
    ----------

    subject : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    clip : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  QPathClipper::QPathClipper(const QPainterPath &subject, const
    #      QPainterPath &clip)
    self._noteCreation(QPathClipper, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPathClipperC1ERK12QPainterPathS2_',
        self._valueOf(subject), self._valueOf(clip),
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

  @overload()
  @overload(Operation)
  def clip(self, op: Operation = Operation.BoolAnd) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPathClipper::clip(Operation op)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathclipper.html#clip

    Parameters
    ----------

    op : Operation
      Passed on as its number. May be left out, as in Qt: it is then
      Operation.BoolAnd.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPathClipper::clip(Operation op)
    address = self.uglySide.call(
        'ritual_ZN12QPathClipper4clipENS_9OperationE', op.value,
    )
    from . import QPainterPath
    return QPainterPath._cuteOwning(address)

  @overload()
  def intersect(self) -> bool:
    """
    Calls Qt's 'bool QPathClipper::intersect()'.

    Qt's own words: https://doc.qt.io/qt-6/qpathclipper.html#intersect
    """
    #  bool QPathClipper::intersect()
    return self.uglySide.call('ritual_ZN12QPathClipper9intersectEv')

  @staticmethod
  @overload(QPainterPath, QRectF)
  def intersect(path: QPainterPath, rect: QRectF) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPathClipper::intersect(const QPainterPath
    &path, const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathclipper.html#intersect

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPathClipper::intersect(const QPainterPath &path, const
    #      QRectF &rect)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QPathClipper9intersectERK12QPainterPathRK6QRectF',
        CuteMixin._valueOf(path), CuteMixin._valueOf(rect),
    )
    from . import QPainterPath
    return QPainterPath._cuteOwning(address)

  @overload(QPainterPath, QRectF)
  def intersect(self, *args: object, **kwargs: object) -> QPainterPath:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QPathClipper.intersect(...)', which
    calls Qt's 'static QPainterPath QPathClipper::intersect(const
    QPainterPath &path, const QRectF &rect)'.
    """
    return QPathClipper.intersect(*args, **kwargs)

  def contains(self) -> bool:
    """
    Calls Qt's 'bool QPathClipper::contains()'.

    Qt's own words: https://doc.qt.io/qt-6/qpathclipper.html#contains
    """
    #  bool QPathClipper::contains()
    return self.uglySide.call('ritual_ZN12QPathClipper8containsEv')

  @overload(QWingedEdge, float, ClipperMode)
  def handleCrossingEdges(
      self,
      list: QWingedEdge,
      y: float,
      mode: ClipperMode,
  ) -> bool:
    """
    Calls Qt's 'bool QPathClipper::handleCrossingEdges(QWingedEdge &list,
    qreal y, ClipperMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpathclipper.html#handleCrossingEdges

    Parameters
    ----------

    list : QWingedEdge
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    y : float
      Passed on as it is.

    mode : ClipperMode
      Passed on as its number.
    """
    #  bool QPathClipper::handleCrossingEdges(QWingedEdge &list, qreal y,
    #      ClipperMode mode)
    return self.uglySide.call(
        'ritual_ZN12QPathClipper19handleCrossingEdgesER11QWingedEdgedNS_11C'
        'lipperModeE',
        self._addressOf(list), y, mode.value,
    )

  @overload(QWingedEdge, ClipperMode)
  def doClip(self, list: QWingedEdge, mode: ClipperMode) -> bool:
    """
    Calls Qt's 'bool QPathClipper::doClip(QWingedEdge &list, ClipperMode
    mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qpathclipper.html#doClip

    Parameters
    ----------

    list : QWingedEdge
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    mode : ClipperMode
      Passed on as its number.
    """
    #  bool QPathClipper::doClip(QWingedEdge &list, ClipperMode mode)
    return self.uglySide.call(
        'ritual_ZN12QPathClipper6doClipER11QWingedEdgeNS_11ClipperModeE',
        self._addressOf(list), mode.value,
    )
