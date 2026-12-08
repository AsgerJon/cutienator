"""
QCompleterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qcompleter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCompleterPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate
from . import QCompleter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QItemSelection, QModelIndex, QRect
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QItemSelection = WAIT['QItemSelection']
  QModelIndex = WAIT['QModelIndex']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCompleterPrivate(QObjectPrivate):
  """
  The cute side of Qt's QCompleterPrivate: a plain Python object standing in
  front of one C++ QCompleterPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QCompleterPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCompleterPrivate that has a ritual and that Python
  can call so far, 7 names in all: 'q_func', 'showPopup', '_q_complete',
  '_q_completionSelected', '_q_autoResizePopup', 'setCurrentIndex', 'get'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QCompleterPrivate that Python can read are attributes, 15 in all: 'widget',
  'proxy', 'popup', 'mode', 'filterMode', 'prefix', 'cs', 'role', 'column',
  'maxVisibleItems', 'sorting', 'wrap', 'eatFocusOut', 'popupRect',
  'hiddenBecauseNoMatch'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCompleter *QCompleterPrivate::q_func() const': takes in
    Python what 'QCompleter *QCompleterPrivate::q_func()' takes.
  - Qt's 'QCompleterPrivate::~QCompleterPrivate()': the destructor: Python
    never removes a C++ QCompleterPrivate.
  - Qt's 'const QCompleterPrivate *QCompleterPrivate::get(const QCompleter
    *o)': takes in Python what 'QCompleterPrivate
    *QCompleterPrivate::get(QCompleter *o)' takes.
  - Qt's 'writes the data member QPointer<QWidget>
    QCompleterPrivate::widget': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on 'vtable for
  QCompletionModel', which Qt's source does not mark for use from outside Qt
  and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QCompleterPrivate is created at the first use, not by
    'QCompleterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCompleterPrivate.
  - Each name of Qt's QCompleterPrivate that has no cute function yet,
    '_q_fileSystemModelDirectoryLoaded', 'init', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCompleter)
  @overload(NoneType)
  def get(o: Optional[QCompleter]) -> Optional[QCompleterPrivate]:
    """
    Calls Qt's 'QCompleterPrivate *QCompleterPrivate::get(QCompleter *o)'.

    Qt's own words: https://doc.qt.io/qt-6/qcompleterprivate.html#get

    Parameters
    ----------

    o : Optional[QCompleter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCompleterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCompleterPrivate *QCompleterPrivate::get(QCompleter *o)
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QCompleterPrivate3getEP10QCompleter',
        CuteMixin._addressOf(o),
    )
    return QCompleterPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCompleterPrivate'

  #  A C++ QCompleterPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCompleterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCompleterPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  widget = Field()
  proxy = Field()
  popup = Field()
  mode = Field()
  filterMode = Field()
  prefix = Field()
  cs = Field()
  role = Field()
  column = Field()
  maxVisibleItems = Field()
  sorting = Field()
  wrap = Field()
  eatFocusOut = Field()
  popupRect = Field()
  hiddenBecauseNoMatch = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QCompleterPrivate::widget'.
    """
    #  reads the data member QPointer<QWidget> QCompleterPrivate::widget
    address = self.uglySide.call('ritual_get_17QCompleterPrivate6widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @proxy.GET
  def _getProxy(self) -> Optional[QCompletionModel]:
    """
    Reads Qt's data member 'QCompletionModel * QCompleterPrivate::proxy'.
    """
    #  reads the data member QCompletionModel * QCompleterPrivate::proxy
    address = self.uglySide.call('ritual_get_17QCompleterPrivate5proxy')
    from . import QCompletionModel
    return QCompletionModel._cuteAt(address)

  @popup.GET
  def _getPopup(self) -> Optional[QAbstractItemView]:
    """
    Reads Qt's data member 'QAbstractItemView * QCompleterPrivate::popup'.
    """
    #  reads the data member QAbstractItemView * QCompleterPrivate::popup
    address = self.uglySide.call('ritual_get_17QCompleterPrivate5popup')
    from . import QAbstractItemView
    return QAbstractItemView._cuteAt(address)

  @mode.GET
  def _getMode(self) -> QCompleter.CompletionMode:
    """
    Reads Qt's data member 'QCompleter::CompletionMode
    QCompleterPrivate::mode'.
    """
    #  reads the data member QCompleter::CompletionMode
    #      QCompleterPrivate::mode
    return QCompleter.CompletionMode(self.uglySide.call(
        'ritual_get_17QCompleterPrivate4mode',
    ))

  @filterMode.GET
  def _getFilterMode(self) -> Qt.MatchFlags:
    """
    Reads Qt's data member 'Qt::MatchFlags QCompleterPrivate::filterMode'.
    """
    #  reads the data member Qt::MatchFlags QCompleterPrivate::filterMode
    return Qt.MatchFlags(self.uglySide.call(
        'ritual_get_17QCompleterPrivate10filterMode',
    ))

  @prefix.GET
  def _getPrefix(self) -> str:
    """
    Reads Qt's data member 'QString QCompleterPrivate::prefix'.
    """
    #  reads the data member QString QCompleterPrivate::prefix
    return self.uglySide.call('ritual_get_17QCompleterPrivate6prefix')

  @cs.GET
  def _getCs(self) -> Qt.CaseSensitivity:
    """
    Reads Qt's data member 'Qt::CaseSensitivity QCompleterPrivate::cs'.
    """
    #  reads the data member Qt::CaseSensitivity QCompleterPrivate::cs
    return Qt.CaseSensitivity(self.uglySide.call(
        'ritual_get_17QCompleterPrivate2cs',
    ))

  @role.GET
  def _getRole(self) -> int:
    """
    Reads Qt's data member 'int QCompleterPrivate::role'.
    """
    #  reads the data member int QCompleterPrivate::role
    return self.uglySide.call('ritual_get_17QCompleterPrivate4role')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QCompleterPrivate::column'.
    """
    #  reads the data member int QCompleterPrivate::column
    return self.uglySide.call('ritual_get_17QCompleterPrivate6column')

  @maxVisibleItems.GET
  def _getMaxVisibleItems(self) -> int:
    """
    Reads Qt's data member 'int QCompleterPrivate::maxVisibleItems'.
    """
    #  reads the data member int QCompleterPrivate::maxVisibleItems
    return self.uglySide.call(
        'ritual_get_17QCompleterPrivate15maxVisibleItems',
    )

  @sorting.GET
  def _getSorting(self) -> QCompleter.ModelSorting:
    """
    Reads Qt's data member 'QCompleter::ModelSorting
    QCompleterPrivate::sorting'.
    """
    #  reads the data member QCompleter::ModelSorting
    #      QCompleterPrivate::sorting
    return QCompleter.ModelSorting(self.uglySide.call(
        'ritual_get_17QCompleterPrivate7sorting',
    ))

  @wrap.GET
  def _getWrap(self) -> bool:
    """
    Reads Qt's data member 'bool QCompleterPrivate::wrap'.
    """
    #  reads the data member bool QCompleterPrivate::wrap
    return self.uglySide.call('ritual_get_17QCompleterPrivate4wrap')

  @eatFocusOut.GET
  def _getEatFocusOut(self) -> bool:
    """
    Reads Qt's data member 'bool QCompleterPrivate::eatFocusOut'.
    """
    #  reads the data member bool QCompleterPrivate::eatFocusOut
    return self.uglySide.call('ritual_get_17QCompleterPrivate11eatFocusOut')

  @popupRect.GET
  def _getPopupRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QCompleterPrivate::popupRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCompleterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QCompleterPrivate::popupRect
    address = self.uglySide.call('ritual_get_17QCompleterPrivate9popupRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @hiddenBecauseNoMatch.GET
  def _getHiddenBecauseNoMatch(self) -> bool:
    """
    Reads Qt's data member 'bool QCompleterPrivate::hiddenBecauseNoMatch'.
    """
    #  reads the data member bool QCompleterPrivate::hiddenBecauseNoMatch
    return self.uglySide.call(
        'ritual_get_17QCompleterPrivate20hiddenBecauseNoMatch',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @proxy.SET
  def _setProxy(self, value: QCompletionModel) -> None:
    """
    Writes Qt's data member 'QCompletionModel * QCompleterPrivate::proxy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCompletionModel
    if not isinstance(value, (QCompletionModel, NoneType)):
      raise TypeException('proxy', value, QCompletionModel, NoneType)
    #  writes the data member QCompletionModel * QCompleterPrivate::proxy
    self.uglySide.call(
        'ritual_set_17QCompleterPrivate5proxy', self._addressOf(value),
    )

  @popup.SET
  def _setPopup(self, value: QAbstractItemView) -> None:
    """
    Writes Qt's data member 'QAbstractItemView * QCompleterPrivate::popup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAbstractItemView
    if not isinstance(value, (QAbstractItemView, NoneType)):
      raise TypeException('popup', value, QAbstractItemView, NoneType)
    #  writes the data member QAbstractItemView * QCompleterPrivate::popup
    self.uglySide.call(
        'ritual_set_17QCompleterPrivate5popup', self._addressOf(value),
    )

  @mode.SET
  def _setMode(self, value: QCompleter.CompletionMode) -> None:
    """
    Writes Qt's data member 'QCompleter::CompletionMode
    QCompleterPrivate::mode'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCompleter.CompletionMode):
      raise TypeException('mode', value, QCompleter.CompletionMode)
    #  writes the data member QCompleter::CompletionMode
    #      QCompleterPrivate::mode
    self.uglySide.call('ritual_set_17QCompleterPrivate4mode', value.value)

  @filterMode.SET
  def _setFilterMode(self, value: Qt.MatchFlags) -> None:
    """
    Writes Qt's data member 'Qt::MatchFlags QCompleterPrivate::filterMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MatchFlags):
      raise TypeException('filterMode', value, Qt.MatchFlags)
    #  writes the data member Qt::MatchFlags QCompleterPrivate::filterMode
    self.uglySide.call(
        'ritual_set_17QCompleterPrivate10filterMode', value.value,
    )

  @prefix.SET
  def _setPrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCompleterPrivate::prefix'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('prefix', value, str)
    #  writes the data member QString QCompleterPrivate::prefix
    self.uglySide.call('ritual_set_17QCompleterPrivate6prefix', value)

  @cs.SET
  def _setCs(self, value: Qt.CaseSensitivity) -> None:
    """
    Writes Qt's data member 'Qt::CaseSensitivity QCompleterPrivate::cs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CaseSensitivity):
      raise TypeException('cs', value, Qt.CaseSensitivity)
    #  writes the data member Qt::CaseSensitivity QCompleterPrivate::cs
    self.uglySide.call('ritual_set_17QCompleterPrivate2cs', value.value)

  @role.SET
  def _setRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCompleterPrivate::role'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('role', value, int)
    #  writes the data member int QCompleterPrivate::role
    self.uglySide.call('ritual_set_17QCompleterPrivate4role', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCompleterPrivate::column'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QCompleterPrivate::column
    self.uglySide.call('ritual_set_17QCompleterPrivate6column', value)

  @maxVisibleItems.SET
  def _setMaxVisibleItems(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCompleterPrivate::maxVisibleItems'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxVisibleItems', value, int)
    #  writes the data member int QCompleterPrivate::maxVisibleItems
    self.uglySide.call(
        'ritual_set_17QCompleterPrivate15maxVisibleItems', value,
    )

  @sorting.SET
  def _setSorting(self, value: QCompleter.ModelSorting) -> None:
    """
    Writes Qt's data member 'QCompleter::ModelSorting
    QCompleterPrivate::sorting'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCompleter.ModelSorting):
      raise TypeException('sorting', value, QCompleter.ModelSorting)
    #  writes the data member QCompleter::ModelSorting
    #      QCompleterPrivate::sorting
    self.uglySide.call('ritual_set_17QCompleterPrivate7sorting', value.value)

  @wrap.SET
  def _setWrap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCompleterPrivate::wrap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wrap', value, bool)
    #  writes the data member bool QCompleterPrivate::wrap
    self.uglySide.call('ritual_set_17QCompleterPrivate4wrap', value)

  @eatFocusOut.SET
  def _setEatFocusOut(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCompleterPrivate::eatFocusOut'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('eatFocusOut', value, bool)
    #  writes the data member bool QCompleterPrivate::eatFocusOut
    self.uglySide.call('ritual_set_17QCompleterPrivate11eatFocusOut', value)

  @popupRect.SET
  def _setPopupRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QCompleterPrivate::popupRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('popupRect', value, QRect)
    #  writes the data member QRect QCompleterPrivate::popupRect
    self.uglySide.call(
        'ritual_set_17QCompleterPrivate9popupRect', self._valueOf(value),
    )

  @hiddenBecauseNoMatch.SET
  def _setHiddenBecauseNoMatch(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCompleterPrivate::hiddenBecauseNoMatch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hiddenBecauseNoMatch', value, bool)
    #  writes the data member bool QCompleterPrivate::hiddenBecauseNoMatch
    self.uglySide.call(
        'ritual_set_17QCompleterPrivate20hiddenBecauseNoMatch', value,
    )

  @overload(QModelIndex)
  @overload(QModelIndex, bool)
  def setCurrentIndex(self, index: QModelIndex, select: bool = True) -> None:
    """
    Calls Qt's 'void QCompleterPrivate::setCurrentIndex(QModelIndex a0, bool
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcompleterprivate.html#setCurrentIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    select : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QCompleterPrivate::setCurrentIndex(QModelIndex a0, bool a1)
    self.uglySide.call(
        'ritual_ZN17QCompleterPrivate15setCurrentIndexE11QModelIndexb',
        self._valueOf(index), select,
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
    Notes what was given, for Qt's 'QCompleterPrivate::QCompleterPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcompleterprivate.html#QCompleterPrivate
    """
    #  QCompleterPrivate::QCompleterPrivate()
    self._noteCreation(QCompleterPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QCompleterPrivateC1Ev',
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

  def q_func(self) -> Optional[QCompleter]:
    """
    Calls Qt's 'QCompleter *QCompleterPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcompleterprivate.html#q_func

    Returns
    -------

    Optional[QCompleter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCompleter *QCompleterPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QCompleterPrivate6q_funcEv')
    return QCompleter._cuteAt(address)

  @overload(QRect)
  def showPopup(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QCompleterPrivate::showPopup(const QRect &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qcompleterprivate.html#showPopup

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QCompleterPrivate::showPopup(const QRect &a0)
    self.uglySide.call(
        'ritual_ZN17QCompleterPrivate9showPopupERK5QRect',
        self._valueOf(rect),
    )

  @overload(QModelIndex)
  @overload(QModelIndex, bool)
  def _q_complete(
      self,
      index: QModelIndex,
      highlighted: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QCompleterPrivate::_q_complete(QModelIndex a0, bool
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qcompleterprivate.html#_q_complete

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    highlighted : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QCompleterPrivate::_q_complete(QModelIndex a0, bool a1)
    self.uglySide.call(
        'ritual_ZN17QCompleterPrivate11_q_completeE11QModelIndexb',
        self._valueOf(index), highlighted,
    )

  @overload(QItemSelection)
  def _q_completionSelected(self, selection: QItemSelection) -> None:
    """
    Calls Qt's 'void QCompleterPrivate::_q_completionSelected(const
    QItemSelection &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcompleterprivate.html#_q_completionSelected

    Parameters
    ----------

    selection : QItemSelection
      Passed on as a value: Qt reads the C++ QItemSelection, which stays
      Python's own.
    """
    #  void QCompleterPrivate::_q_completionSelected(const QItemSelection
    #      &a0)
    self.uglySide.call(
        'ritual_ZN17QCompleterPrivate21_q_completionSelectedERK14QItemSelec'
        'tion',
        self._valueOf(selection),
    )

  def _q_autoResizePopup(self) -> None:
    """
    Calls Qt's 'void QCompleterPrivate::_q_autoResizePopup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcompleterprivate.html#_q_autoResizePopup
    """
    #  void QCompleterPrivate::_q_autoResizePopup()
    self.uglySide.call('ritual_ZN17QCompleterPrivate18_q_autoResizePopupEv')

  @staticmethod
  def _q_fileSystemModelDirectoryLoaded(*__, **_) -> Never:
    """
    Qt's 'void QCompleterPrivate::_q_fileSystemModelDirectoryLoaded(const
    QString &path)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QCompleterPrivate._q_fileSystemModelDirectoryLoaded' has no cute "
        "function yet. Qt's 'void "
        "QCompleterPrivate::_q_fileSystemModelDirectoryLoaded(const QString "
        "&path)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QCompleterPrivate::init(QAbstractItemModel *model)': leans on
    'vtable for QCompletionModel', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCompleterPrivate.init' has no cute function yet. Qt's 'void "
        "QCompleterPrivate::init(QAbstractItemModel *model)': leans on "
        "'vtable for QCompletionModel', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
