"""
QSplitterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qsplitter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSplitterPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QFramePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QPoint, QSize
  from . import QSplitter, QSplitterLayoutStruct, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QSize = WAIT['QSize']
  QSplitterLayoutStruct = WAIT['QSplitterLayoutStruct']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSplitterPrivate(QFramePrivate):
  """
  The cute side of Qt's QSplitterPrivate: a plain Python object standing in
  front of one C++ QSplitterPrivate.

  It is built on the cute 'QFramePrivate', as Qt's QSplitterPrivate is built
  on Qt's QFramePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSplitterPrivate that has a ritual and that Python
  can call so far, 20 names in all: 'q_func', 'pick', 'trans', 'init',
  'recalc', 'doResize', 'storeSizes', 'getRange', 'addContribution',
  'adjustPos', 'collapsible', 'findWidget', 'insertWidget_helper',
  'insertWidget', 'doMove', 'setGeo', 'findWidgetJustBeforeOrJustAfter',
  'updateHandles', 'setSizes_helper', 'shouldShowWidget'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QSplitterPrivate
  that Python can read are attributes, 10 in all: 'rubberBand', 'list',
  'orient', 'opaque', 'firstShow', 'childrenCollapsible', 'compatMode',
  'handleWidth', 'blockChildAdd', 'opaqueResizeSet'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSplitter *QSplitterPrivate::q_func() const': takes in Python
    what 'QSplitter *QSplitterPrivate::q_func()' takes.
  - Qt's 'QSplitterPrivate::~QSplitterPrivate()': the destructor: Python
    never removes a C++ QSplitterPrivate.
  - Qt's 'writes the data member QPointer<QRubberBand>
    QSplitterPrivate::rubberBand': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QSplitterPrivate is created at the first use, not by
    'QSplitterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSplitterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSplitterPrivate'

  #  A C++ QSplitterPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSplitterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSplitterPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rubberBand = Field()
  list = Field()
  orient = Field()
  opaque = Field()
  firstShow = Field()
  childrenCollapsible = Field()
  compatMode = Field()
  handleWidth = Field()
  blockChildAdd = Field()
  opaqueResizeSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rubberBand.GET
  def _getRubberBand(self) -> Optional[QRubberBand]:
    """
    Reads Qt's data member 'QPointer<QRubberBand>
    QSplitterPrivate::rubberBand'.
    """
    #  reads the data member QPointer<QRubberBand>
    #      QSplitterPrivate::rubberBand
    address = self.uglySide.call('ritual_get_16QSplitterPrivate10rubberBand')
    from . import QRubberBand
    return QRubberBand._cuteAt(address)

  @list.GET
  def _getList(self) -> QList[QSplitterLayoutStruct]:
    """
    Reads Qt's data member 'QList<QSplitterLayoutStruct *>
    QSplitterPrivate::list' in place: what it gives stands for the member
    itself, and a change made through it changes this QSplitterPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QSplitterLayoutStruct *>
    #      QSplitterPrivate::list
    address = self.uglySide.call('ritual_get_16QSplitterPrivate4list')
    from . import QSplitterLayoutStruct
    return QList[QSplitterLayoutStruct]._cuteInside(address, self)

  @orient.GET
  def _getOrient(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QSplitterPrivate::orient'.
    """
    #  reads the data member Qt::Orientation QSplitterPrivate::orient
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_16QSplitterPrivate6orient',
    ))

  @opaque.GET
  def _getOpaque(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterPrivate::opaque'.
    """
    #  reads the data member bool QSplitterPrivate::opaque
    return self.uglySide.call('ritual_get_16QSplitterPrivate6opaque')

  @firstShow.GET
  def _getFirstShow(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterPrivate::firstShow'.
    """
    #  reads the data member bool QSplitterPrivate::firstShow
    return self.uglySide.call('ritual_get_16QSplitterPrivate9firstShow')

  @childrenCollapsible.GET
  def _getChildrenCollapsible(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterPrivate::childrenCollapsible'.
    """
    #  reads the data member bool QSplitterPrivate::childrenCollapsible
    return self.uglySide.call(
        'ritual_get_16QSplitterPrivate19childrenCollapsible',
    )

  @compatMode.GET
  def _getCompatMode(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterPrivate::compatMode'.
    """
    #  reads the data member bool QSplitterPrivate::compatMode
    return self.uglySide.call('ritual_get_16QSplitterPrivate10compatMode')

  @handleWidth.GET
  def _getHandleWidth(self) -> int:
    """
    Reads Qt's data member 'int QSplitterPrivate::handleWidth'.
    """
    #  reads the data member int QSplitterPrivate::handleWidth
    return self.uglySide.call('ritual_get_16QSplitterPrivate11handleWidth')

  @blockChildAdd.GET
  def _getBlockChildAdd(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterPrivate::blockChildAdd'.
    """
    #  reads the data member bool QSplitterPrivate::blockChildAdd
    return self.uglySide.call('ritual_get_16QSplitterPrivate13blockChildAdd')

  @opaqueResizeSet.GET
  def _getOpaqueResizeSet(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterPrivate::opaqueResizeSet'.
    """
    #  reads the data member bool QSplitterPrivate::opaqueResizeSet
    return self.uglySide.call(
        'ritual_get_16QSplitterPrivate15opaqueResizeSet',
    )

  @overload(QPoint)
  def pick(self, pos: QPoint) -> int:
    """
    Calls Qt's 'int QSplitterPrivate::pick(const QPoint &pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#pick

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  int QSplitterPrivate::pick(const QPoint &pos) const
    return self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate4pickERK6QPoint', self._valueOf(pos),
    )

  @overload(QSize)
  def pick(self, s: QSize) -> int:
    """
    Calls Qt's 'int QSplitterPrivate::pick(const QSize &s) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#pick

    Parameters
    ----------

    s : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  int QSplitterPrivate::pick(const QSize &s) const
    return self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate4pickERK5QSize', self._valueOf(s),
    )

  @overload(QPoint)
  def trans(self, pos: QPoint) -> int:
    """
    Calls Qt's 'int QSplitterPrivate::trans(const QPoint &pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#trans

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  int QSplitterPrivate::trans(const QPoint &pos) const
    return self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate5transERK6QPoint', self._valueOf(pos),
    )

  @overload(QSize)
  def trans(self, s: QSize) -> int:
    """
    Calls Qt's 'int QSplitterPrivate::trans(const QSize &s) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#trans

    Parameters
    ----------

    s : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  int QSplitterPrivate::trans(const QSize &s) const
    return self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate5transERK5QSize', self._valueOf(s),
    )

  @overload(int, int)
  def adjustPos(
      self,
      pos: int,
      index: int,
  ) -> Tuple[int, int, int, int, int]:
    """
    Calls Qt's 'int QSplitterPrivate::adjustPos(int a0, int a1, int *a2, int
    *a3, int *a4, int *a5) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#adjustPos

    Parameters
    ----------

    pos : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int, int, int, int]
      What Qt gave back. Then what Qt left in 'farMin', 'min', 'max' and
      'farMax'.
    """
    #  int QSplitterPrivate::adjustPos(int a0, int a1, int *a2, int *a3, int
    #      *a4, int *a5) const
    farMin = ctypes.c_int()
    min = ctypes.c_int()
    max = ctypes.c_int()
    farMax = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate9adjustPosEiiPiS0_S0_S0_',
        pos, index, ctypes.addressof(farMin), ctypes.addressof(min),
        ctypes.addressof(max), ctypes.addressof(farMax),
    )
    return given, farMin.value, min.value, max.value, farMax.value

  @overload(QSplitterLayoutStruct)
  @overload(NoneType)
  def collapsible(self, s: Optional[QSplitterLayoutStruct]) -> bool:
    """
    Calls Qt's 'bool QSplitterPrivate::collapsible(QSplitterLayoutStruct *a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#collapsible

    Parameters
    ----------

    s : Optional[QSplitterLayoutStruct]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSplitterPrivate::collapsible(QSplitterLayoutStruct *a0) const
    return self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate11collapsibleEP21QSplitterLayoutStruct',
        self._addressOf(s),
    )

  @overload(int)
  def collapsible(self, index: int) -> bool:
    """
    Calls Qt's 'bool QSplitterPrivate::collapsible(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#collapsible

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QSplitterPrivate::collapsible(int index) const
    return self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate11collapsibleEi', index,
    )

  @overload(QWidget)
  @overload(NoneType)
  def findWidget(
      self,
      w: Optional[QWidget],
  ) -> Optional[QSplitterLayoutStruct]:
    """
    Calls Qt's 'QSplitterLayoutStruct *QSplitterPrivate::findWidget(QWidget
    *a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#findWidget

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSplitterLayoutStruct]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSplitterLayoutStruct *QSplitterPrivate::findWidget(QWidget *a0) const
    address = self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate10findWidgetEP7QWidget',
        self._addressOf(w),
    )
    from . import QSplitterLayoutStruct
    return QSplitterLayoutStruct._cuteAt(address)

  @overload(int, int, int)
  def findWidgetJustBeforeOrJustAfter(
      self,
      index: int,
      delta: int,
      collapsibleSize: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'int QSplitterPrivate::findWidgetJustBeforeOrJustAfter(int
    index, int delta, int &collapsibleSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterprivate.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    delta : int
      Passed on as it is.

    collapsibleSize : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'collapsibleSize'.
    """
    #  int QSplitterPrivate::findWidgetJustBeforeOrJustAfter(int index, int
    #      delta, int &collapsibleSize) const
    collapsibleSize = ctypes.c_int(collapsibleSize)
    given = self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate31findWidgetJustBeforeOrJustAfterEiiRi',
        index, delta, ctypes.addressof(collapsibleSize),
    )
    return given, collapsibleSize.value

  @overload(QWidget)
  @overload(NoneType)
  def shouldShowWidget(self, w: Optional[QWidget]) -> bool:
    """
    Calls Qt's 'bool QSplitterPrivate::shouldShowWidget(const QWidget *w)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterprivate.html#shouldShowWidget

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSplitterPrivate::shouldShowWidget(const QWidget *w) const
    return self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate16shouldShowWidgetEPK7QWidget',
        self._addressOf(w),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @list.SET
  def _setList(self, value: QList[QSplitterLayoutStruct]) -> None:
    """
    Writes Qt's data member 'QList<QSplitterLayoutStruct *>
    QSplitterPrivate::list'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSplitterLayoutStruct
    if isinstance(value, (list, tuple)):
      value = QList[QSplitterLayoutStruct](value)
    if not isinstance(value, QList[QSplitterLayoutStruct]):
      raise TypeException('list', value, QList[QSplitterLayoutStruct])
    #  writes the data member QList<QSplitterLayoutStruct *>
    #      QSplitterPrivate::list
    self.uglySide.call(
        'ritual_set_16QSplitterPrivate4list', self._valueOf(value),
    )

  @orient.SET
  def _setOrient(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation QSplitterPrivate::orient'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orient', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QSplitterPrivate::orient
    self.uglySide.call('ritual_set_16QSplitterPrivate6orient', value.value)

  @opaque.SET
  def _setOpaque(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterPrivate::opaque'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('opaque', value, bool)
    #  writes the data member bool QSplitterPrivate::opaque
    self.uglySide.call('ritual_set_16QSplitterPrivate6opaque', value)

  @firstShow.SET
  def _setFirstShow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterPrivate::firstShow'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('firstShow', value, bool)
    #  writes the data member bool QSplitterPrivate::firstShow
    self.uglySide.call('ritual_set_16QSplitterPrivate9firstShow', value)

  @childrenCollapsible.SET
  def _setChildrenCollapsible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterPrivate::childrenCollapsible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('childrenCollapsible', value, bool)
    #  writes the data member bool QSplitterPrivate::childrenCollapsible
    self.uglySide.call(
        'ritual_set_16QSplitterPrivate19childrenCollapsible', value,
    )

  @compatMode.SET
  def _setCompatMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterPrivate::compatMode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('compatMode', value, bool)
    #  writes the data member bool QSplitterPrivate::compatMode
    self.uglySide.call('ritual_set_16QSplitterPrivate10compatMode', value)

  @handleWidth.SET
  def _setHandleWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSplitterPrivate::handleWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handleWidth', value, int)
    #  writes the data member int QSplitterPrivate::handleWidth
    self.uglySide.call('ritual_set_16QSplitterPrivate11handleWidth', value)

  @blockChildAdd.SET
  def _setBlockChildAdd(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterPrivate::blockChildAdd'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('blockChildAdd', value, bool)
    #  writes the data member bool QSplitterPrivate::blockChildAdd
    self.uglySide.call('ritual_set_16QSplitterPrivate13blockChildAdd', value)

  @opaqueResizeSet.SET
  def _setOpaqueResizeSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterPrivate::opaqueResizeSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('opaqueResizeSet', value, bool)
    #  writes the data member bool QSplitterPrivate::opaqueResizeSet
    self.uglySide.call(
        'ritual_set_16QSplitterPrivate15opaqueResizeSet', value,
    )

  @overload(QSplitterLayoutStruct, int, int, bool)
  @overload(NoneType, int, int, bool)
  def setGeo(
      self,
      s: Optional[QSplitterLayoutStruct],
      pos: int,
      size: int,
      allowCollapse: bool,
  ) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::setGeo(QSplitterLayoutStruct *s, int
    pos, int size, bool allowCollapse)'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#setGeo

    Parameters
    ----------

    s : Optional[QSplitterLayoutStruct]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : int
      Passed on as it is.

    size : int
      Passed on as it is.

    allowCollapse : bool
      Passed on as it is.
    """
    #  void QSplitterPrivate::setGeo(QSplitterLayoutStruct *s, int pos, int
    #      size, bool allowCollapse)
    self.uglySide.call(
        'ritual_ZN16QSplitterPrivate6setGeoEP21QSplitterLayoutStructiib',
        self._addressOf(s), pos, size, allowCollapse,
    )

  @overload(QList[int])
  @overload(QList[int], bool)
  def setSizes_helper(
      self,
      sizes: QList[int],
      clampNegativeSize: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::setSizes_helper(const QList<int>
    &sizes, bool clampNegativeSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterprivate.html#setSizes_helper

    Parameters
    ----------

    sizes : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    clampNegativeSize : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSplitterPrivate::setSizes_helper(const QList<int> &sizes, bool
    #      clampNegativeSize)
    self.uglySide.call(
        'ritual_ZN16QSplitterPrivate15setSizes_helperERK5QListIiEb',
        self._valueOf(sizes), clampNegativeSize,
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
    Notes what was given, for Qt's 'QSplitterPrivate::QSplitterPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterprivate.html#QSplitterPrivate
    """
    #  QSplitterPrivate::QSplitterPrivate()
    self._noteCreation(QSplitterPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QSplitterPrivateC1Ev',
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

  def q_func(self) -> Optional[QSplitter]:
    """
    Calls Qt's 'QSplitter *QSplitterPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#q_func

    Returns
    -------

    Optional[QSplitter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSplitter *QSplitterPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QSplitterPrivate6q_funcEv')
    from . import QSplitter
    return QSplitter._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#init
    """
    #  void QSplitterPrivate::init()
    self.uglySide.call('ritual_ZN16QSplitterPrivate4initEv')

  @overload()
  @overload(bool)
  def recalc(self, update: bool = False) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::recalc(bool update)'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#recalc

    Parameters
    ----------

    update : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSplitterPrivate::recalc(bool update)
    self.uglySide.call('ritual_ZN16QSplitterPrivate6recalcEb', update)

  def doResize(self) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::doResize()'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#doResize
    """
    #  void QSplitterPrivate::doResize()
    self.uglySide.call('ritual_ZN16QSplitterPrivate8doResizeEv')

  def storeSizes(self) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::storeSizes()'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#storeSizes
    """
    #  void QSplitterPrivate::storeSizes()
    self.uglySide.call('ritual_ZN16QSplitterPrivate10storeSizesEv')

  @overload(int)
  def getRange(self, index: int) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QSplitterPrivate::getRange(int index, int *a1, int *a2,
    int *a3, int *a4) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#getRange

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'farMin', 'min', 'max' and 'farMax', in that order.
    """
    #  void QSplitterPrivate::getRange(int index, int *a1, int *a2, int *a3,
    #      int *a4) const
    farMin = ctypes.c_int()
    min = ctypes.c_int()
    max = ctypes.c_int()
    farMax = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate8getRangeEiPiS0_S0_S0_',
        index, ctypes.addressof(farMin), ctypes.addressof(min),
        ctypes.addressof(max), ctypes.addressof(farMax),
    )
    return farMin.value, min.value, max.value, farMax.value

  @overload(int, bool)
  def addContribution(
      self,
      index: int,
      mayCollapse: bool,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QSplitterPrivate::addContribution(int a0, int *a1, int
    *a2, bool a3) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterprivate.html#addContribution

    Parameters
    ----------

    index : int
      Passed on as it is.

    mayCollapse : bool
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'min' and 'max', in that order.
    """
    #  void QSplitterPrivate::addContribution(int a0, int *a1, int *a2, bool
    #      a3) const
    min = ctypes.c_int()
    max = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK16QSplitterPrivate15addContributionEiPiS0_b',
        index, ctypes.addressof(min), ctypes.addressof(max), mayCollapse,
    )
    return min.value, max.value

  @overload(int, QWidget, bool)
  @overload(int, NoneType, bool)
  def insertWidget_helper(
      self,
      index: int,
      widget: Optional[QWidget],
      show: bool,
  ) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::insertWidget_helper(int index, QWidget
    *widget, bool show)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterprivate.html#insertWidget_helper

    Parameters
    ----------

    index : int
      Passed on as it is.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    show : bool
      Passed on as it is.
    """
    #  void QSplitterPrivate::insertWidget_helper(int index, QWidget *widget,
    #      bool show)
    self.uglySide.call(
        'ritual_ZN16QSplitterPrivate19insertWidget_helperEiP7QWidgetb',
        index, self._addressOf(widget), show,
    )

  @overload(int, QWidget)
  @overload(int, NoneType)
  def insertWidget(
      self,
      index: int,
      w: Optional[QWidget],
  ) -> Optional[QSplitterLayoutStruct]:
    """
    Calls Qt's 'QSplitterLayoutStruct *QSplitterPrivate::insertWidget(int
    index, QWidget *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#insertWidget

    Parameters
    ----------

    index : int
      Passed on as it is.

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSplitterLayoutStruct]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSplitterLayoutStruct *QSplitterPrivate::insertWidget(int index,
    #      QWidget *a1)
    address = self.uglySide.call(
        'ritual_ZN16QSplitterPrivate12insertWidgetEiP7QWidget',
        index, self._addressOf(w),
    )
    from . import QSplitterLayoutStruct
    return QSplitterLayoutStruct._cuteAt(address)

  @overload(bool, int, int, int, bool)
  def doMove(
      self,
      backwards: bool,
      pos: int,
      index: int,
      delta: int,
      mayCollapse: bool,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void QSplitterPrivate::doMove(bool backwards, int pos, int
    index, int delta, bool mayCollapse, int *positions, int *widths)'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterprivate.html#doMove

    Parameters
    ----------

    backwards : bool
      Passed on as it is.

    pos : int
      Passed on as it is.

    index : int
      Passed on as it is.

    delta : int
      Passed on as it is.

    mayCollapse : bool
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'positions' and 'widths', in that order.
    """
    #  void QSplitterPrivate::doMove(bool backwards, int pos, int index, int
    #      delta, bool mayCollapse, int *positions, int *widths)
    positions = ctypes.c_int()
    widths = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN16QSplitterPrivate6doMoveEbiiibPiS0_',
        backwards, pos, index, delta, mayCollapse,
        ctypes.addressof(positions), ctypes.addressof(widths),
    )
    return positions.value, widths.value

  def updateHandles(self) -> None:
    """
    Calls Qt's 'void QSplitterPrivate::updateHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterprivate.html#updateHandles
    """
    #  void QSplitterPrivate::updateHandles()
    self.uglySide.call('ritual_ZN16QSplitterPrivate13updateHandlesEv')
