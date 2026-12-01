"""
QColorWell binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qcolorwell_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QColorWell to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QWellArray

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRect
  from ..QtGui import QDragEnterEvent, QDragLeaveEvent, QDragMoveEvent
  from ..QtGui import QDropEvent, QMouseEvent, QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDragEnterEvent = WAIT['QDragEnterEvent']
  QDragLeaveEvent = WAIT['QDragLeaveEvent']
  QDragMoveEvent = WAIT['QDragMoveEvent']
  QDropEvent = WAIT['QDropEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPainter = WAIT['QPainter']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QColorWell(QWellArray):
  """
  The cute side of Qt's QColorWell: a plain Python object standing in front
  of one C++ QColorWell.

  It is built on the cute 'QWellArray', as Qt's QColorWell is built on Qt's
  QWellArray, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QColorWell that has a ritual and that Python can
  call so far, 10 names in all: 'metaObject', 'rgbValues',
  'paintCellContents', 'mousePressEvent', 'mouseMoveEvent',
  'mouseReleaseEvent', 'dragEnterEvent', 'dragLeaveEvent', 'dragMoveEvent',
  'dropEvent'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's QColorWell that
  Python can read are attributes, 4 in all: 'values', 'mousePressed',
  'pressPos', 'oldCurrent'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QColorWell::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QColorWell::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member const QRgb * QColorWell::values': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 2 not a gap; 1 leans on 'QColorWell; 1
  leans on 'vtable for QColorWell', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QColorWell is created at the first use, not by 'QColorWell(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QColorWell.
  - Qt tells when it has removed the C++ QColorWell. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QColorWell that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorWell'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColorWell, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  values = Field()
  mousePressed = Field()
  pressPos = Field()
  oldCurrent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @values.GET
  def _getValues(self) -> Optional[int]:
    """
    Reads Qt's data member 'const QRgb * QColorWell::values'.
    """
    #  reads the data member const QRgb * QColorWell::values
    return self.uglySide.call('ritual_get_10QColorWell6values')

  @mousePressed.GET
  def _getMousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool QColorWell::mousePressed'.
    """
    #  reads the data member bool QColorWell::mousePressed
    return self.uglySide.call('ritual_get_10QColorWell12mousePressed')

  @pressPos.GET
  def _getPressPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QColorWell::pressPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QColorWell. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QColorWell::pressPos
    address = self.uglySide.call('ritual_get_10QColorWell8pressPos')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @oldCurrent.GET
  def _getOldCurrent(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QColorWell::oldCurrent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QColorWell. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QColorWell::oldCurrent
    address = self.uglySide.call('ritual_get_10QColorWell10oldCurrent')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QColorWell::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QColorWell::metaObject() const
    address = self.uglySide.call('ritual_ZNK10QColorWell10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mousePressed.SET
  def _setMousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QColorWell::mousePressed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mousePressed', value, bool)
    #  writes the data member bool QColorWell::mousePressed
    self.uglySide.call('ritual_set_10QColorWell12mousePressed', value)

  @pressPos.SET
  def _setPressPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QColorWell::pressPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('pressPos', value, QPoint)
    #  writes the data member QPoint QColorWell::pressPos
    self.uglySide.call(
        'ritual_set_10QColorWell8pressPos', self._valueOf(value),
    )

  @oldCurrent.SET
  def _setOldCurrent(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QColorWell::oldCurrent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('oldCurrent', value, QPoint)
    #  writes the data member QPoint QColorWell::oldCurrent
    self.uglySide.call(
        'ritual_set_10QColorWell10oldCurrent', self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QColorWell::QColorWell(QWidget *parent, int r, int c, const QRgb
    *vals)': leans on 'vtable for QColorWell', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QColorWell.__init__' has no cute function yet. Qt's "
        "'QColorWell::QColorWell(QWidget *parent, int r, int c, const QRgb "
        "*vals)': leans on 'vtable for QColorWell', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def rgbValues(self) -> Optional[int]:
    """
    Calls Qt's 'const QRgb *QColorWell::rgbValues()'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#rgbValues

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const QRgb *', as a number; None when Qt
      gave back no address.
    """
    #  const QRgb *QColorWell::rgbValues()
    return self.uglySide.call('ritual_ZN10QColorWell9rgbValuesEv')

  @overload(QPainter, int, int, QRect)
  @overload(NoneType, int, int, QRect)
  def paintCellContents(
      self,
      p: Optional[QPainter],
      row: int,
      col: int,
      r: QRect,
  ) -> None:
    """
    Calls Qt's 'void QColorWell::paintCellContents(QPainter *a0, int row, int
    col, const QRect &a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#paintCellContents

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QColorWell::paintCellContents(QPainter *a0, int row, int col,
    #      const QRect &a3)
    ritual = 'ritual_ZN10QColorWell17paintCellContentsEP8QPainteriiRK5QRect'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QColorWell17paintCellContentsEP8QPainteriiRK5QRec'
          't')
    self.uglySide.call(
        ritual, self._addressOf(p), row, col, self._valueOf(r),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QColorWell::mousePressEvent(QMouseEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#mousePressEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QColorWell::mousePressEvent(QMouseEvent *e)
    ritual = 'ritual_ZN10QColorWell15mousePressEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QColorWell15mousePressEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QColorWell::mouseMoveEvent(QMouseEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#mouseMoveEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QColorWell::mouseMoveEvent(QMouseEvent *e)
    ritual = 'ritual_ZN10QColorWell14mouseMoveEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QColorWell14mouseMoveEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QColorWell::mouseReleaseEvent(QMouseEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#mouseReleaseEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QColorWell::mouseReleaseEvent(QMouseEvent *e)
    ritual = 'ritual_ZN10QColorWell17mouseReleaseEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QColorWell17mouseReleaseEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDragEnterEvent)
  @overload(NoneType)
  def dragEnterEvent(self, e: Optional[QDragEnterEvent]) -> None:
    """
    Calls Qt's 'void QColorWell::dragEnterEvent(QDragEnterEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#dragEnterEvent

    Parameters
    ----------

    e : Optional[QDragEnterEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QColorWell::dragEnterEvent(QDragEnterEvent *e)
    ritual = 'ritual_ZN10QColorWell14dragEnterEventEP15QDragEnterEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QColorWell14dragEnterEventEP15QDragEnterEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDragLeaveEvent)
  @overload(NoneType)
  def dragLeaveEvent(self, e: Optional[QDragLeaveEvent]) -> None:
    """
    Calls Qt's 'void QColorWell::dragLeaveEvent(QDragLeaveEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#dragLeaveEvent

    Parameters
    ----------

    e : Optional[QDragLeaveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QColorWell::dragLeaveEvent(QDragLeaveEvent *e)
    ritual = 'ritual_ZN10QColorWell14dragLeaveEventEP15QDragLeaveEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QColorWell14dragLeaveEventEP15QDragLeaveEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDragMoveEvent)
  @overload(NoneType)
  def dragMoveEvent(self, e: Optional[QDragMoveEvent]) -> None:
    """
    Calls Qt's 'void QColorWell::dragMoveEvent(QDragMoveEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#dragMoveEvent

    Parameters
    ----------

    e : Optional[QDragMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QColorWell::dragMoveEvent(QDragMoveEvent *e)
    ritual = 'ritual_ZN10QColorWell13dragMoveEventEP14QDragMoveEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QColorWell13dragMoveEventEP14QDragMoveEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QDropEvent)
  @overload(NoneType)
  def dropEvent(self, e: Optional[QDropEvent]) -> None:
    """
    Calls Qt's 'void QColorWell::dropEvent(QDropEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorwell.html#dropEvent

    Parameters
    ----------

    e : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QColorWell::dropEvent(QDropEvent *e)
    self.uglySide.call(
        'ritual_ZN10QColorWell9dropEventEP10QDropEvent', self._addressOf(e),
    )
