"""
QSplitterLayoutStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qsplitter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSplitterLayoutStruct to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSplitterLayoutStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSplitterLayoutStruct: a plain Python object standing
  in front of one C++ QSplitterLayoutStruct.

  C++ hands a QSplitterLayoutStruct around as a copy, so every C++
  QSplitterLayoutStruct behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSplitterLayoutStruct that has a ritual and that
  Python can call so far, 3 names in all: 'getWidgetSize', 'getHandleSize',
  'pick'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QSplitterLayoutStruct that Python can read are attributes,
  6 in all: 'rect', 'sizer', 'collapsed', 'collapsible', 'widget', 'handle';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSplitterLayoutStruct::~QSplitterLayoutStruct()': the destructor:
    Python removes its C++ QSplitterLayoutStruct by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSplitterLayoutStruct is created at the first use, not by
    'QSplitterLayoutStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSplitterLayoutStruct back gives a copy the ritual
    made for Python, in a new cute QSplitterLayoutStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSplitterLayoutStruct'

  #  Qt's '~QSplitterLayoutStruct()'. Naming it makes this a value class:
  #  Python owns every C++ QSplitterLayoutStruct behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSplitterLayoutStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSplitterLayoutStruct, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rect = Field()
  sizer = Field()
  collapsed = Field()
  collapsible = Field()
  widget = Field()
  handle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSplitterLayoutStruct::rect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSplitterLayoutStruct. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRect QSplitterLayoutStruct::rect
    address = self.uglySide.call('ritual_get_21QSplitterLayoutStruct4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @sizer.GET
  def _getSizer(self) -> int:
    """
    Reads Qt's data member 'int QSplitterLayoutStruct::sizer'.
    """
    #  reads the data member int QSplitterLayoutStruct::sizer
    return self.uglySide.call('ritual_get_21QSplitterLayoutStruct5sizer')

  @collapsed.GET
  def _getCollapsed(self) -> int:
    """
    Reads Qt's data member 'uint QSplitterLayoutStruct::collapsed'.
    """
    #  reads the data member uint QSplitterLayoutStruct::collapsed
    return self.uglySide.call('ritual_get_21QSplitterLayoutStruct9collapsed')

  @collapsible.GET
  def _getCollapsible(self) -> int:
    """
    Reads Qt's data member 'uint QSplitterLayoutStruct::collapsible'.
    """
    #  reads the data member uint QSplitterLayoutStruct::collapsible
    return self.uglySide.call(
        'ritual_get_21QSplitterLayoutStruct11collapsible',
    )

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QSplitterLayoutStruct::widget'.
    """
    #  reads the data member QWidget * QSplitterLayoutStruct::widget
    address = self.uglySide.call('ritual_get_21QSplitterLayoutStruct6widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @handle.GET
  def _getHandle(self) -> Optional[QSplitterHandle]:
    """
    Reads Qt's data member 'QSplitterHandle * QSplitterLayoutStruct::handle'.
    """
    #  reads the data member QSplitterHandle * QSplitterLayoutStruct::handle
    address = self.uglySide.call('ritual_get_21QSplitterLayoutStruct6handle')
    from . import QSplitterHandle
    return QSplitterHandle._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSplitterLayoutStruct::rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QSplitterLayoutStruct::rect
    self.uglySide.call(
        'ritual_set_21QSplitterLayoutStruct4rect', self._valueOf(value),
    )

  @sizer.SET
  def _setSizer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSplitterLayoutStruct::sizer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizer', value, int)
    #  writes the data member int QSplitterLayoutStruct::sizer
    self.uglySide.call('ritual_set_21QSplitterLayoutStruct5sizer', value)

  @collapsed.SET
  def _setCollapsed(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSplitterLayoutStruct::collapsed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('collapsed', value, int)
    #  writes the data member uint QSplitterLayoutStruct::collapsed
    self.uglySide.call('ritual_set_21QSplitterLayoutStruct9collapsed', value)

  @collapsible.SET
  def _setCollapsible(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSplitterLayoutStruct::collapsible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('collapsible', value, int)
    #  writes the data member uint QSplitterLayoutStruct::collapsible
    self.uglySide.call(
        'ritual_set_21QSplitterLayoutStruct11collapsible', value,
    )

  @widget.SET
  def _setWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QSplitterLayoutStruct::widget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('widget', value, QWidget, NoneType)
    #  writes the data member QWidget * QSplitterLayoutStruct::widget
    self.uglySide.call(
        'ritual_set_21QSplitterLayoutStruct6widget', self._addressOf(value),
    )

  @handle.SET
  def _setHandle(self, value: QSplitterHandle) -> None:
    """
    Writes Qt's data member 'QSplitterHandle *
    QSplitterLayoutStruct::handle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSplitterHandle
    if not isinstance(value, (QSplitterHandle, NoneType)):
      raise TypeException('handle', value, QSplitterHandle, NoneType)
    #  writes the data member QSplitterHandle * QSplitterLayoutStruct::handle
    self.uglySide.call(
        'ritual_set_21QSplitterLayoutStruct6handle', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSplitterLayoutStruct:
    """
    Gives a new QSplitterLayoutStruct made by Qt's copy constructor: a C++
    QSplitterLayoutStruct of its own, which Python owns, holding what this
    one holds.
    """
    return QSplitterLayoutStruct(self)

  def __deepcopy__(self, memo: dict) -> QSplitterLayoutStruct:
    """As '__copy__': C++ copies a QSplitterLayoutStruct whole."""
    return QSplitterLayoutStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSplitterLayoutStruct::QSplitterLayoutStruct()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterlayoutstruct.html#QSplitterLayoutStruct
    """
    #  QSplitterLayoutStruct::QSplitterLayoutStruct()
    self._noteCreation(QSplitterLayoutStruct, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QSplitterLayoutStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSplitterLayoutStruct) -> None:
    """
    Notes what was given, for Qt's
    'QSplitterLayoutStruct::QSplitterLayoutStruct(const QSplitterLayoutStruct
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterlayoutstruct.html#QSplitterLayoutStruct

    Parameters
    ----------

    other : QSplitterLayoutStruct
      Passed on as a value: Qt reads the C++ QSplitterLayoutStruct, which
      stays Python's own.
    """
    #  QSplitterLayoutStruct::QSplitterLayoutStruct(const
    #      QSplitterLayoutStruct &other)
    self._noteCreation(QSplitterLayoutStruct, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QSplitterLayoutStructC1ERKS_',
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

  @overload(Qt.Orientation)
  def getWidgetSize(self, orient: Qt.Orientation) -> int:
    """
    Calls Qt's 'int QSplitterLayoutStruct::getWidgetSize(Qt::Orientation
    orient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterlayoutstruct.html#getWidgetSize

    Parameters
    ----------

    orient : Qt.Orientation
      Passed on as its number.
    """
    #  int QSplitterLayoutStruct::getWidgetSize(Qt::Orientation orient)
    return self.uglySide.call(
        'ritual_ZN21QSplitterLayoutStruct13getWidgetSizeEN2Qt11OrientationE',
        orient.value,
    )

  @overload(Qt.Orientation)
  def getHandleSize(self, orient: Qt.Orientation) -> int:
    """
    Calls Qt's 'int QSplitterLayoutStruct::getHandleSize(Qt::Orientation
    orient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterlayoutstruct.html#getHandleSize

    Parameters
    ----------

    orient : Qt.Orientation
      Passed on as its number.
    """
    #  int QSplitterLayoutStruct::getHandleSize(Qt::Orientation orient)
    return self.uglySide.call(
        'ritual_ZN21QSplitterLayoutStruct13getHandleSizeEN2Qt11OrientationE',
        orient.value,
    )

  @overload(QSize, Qt.Orientation)
  def pick(self, size: QSize, orient: Qt.Orientation) -> int:
    """
    Calls Qt's 'int QSplitterLayoutStruct::pick(const QSize &size,
    Qt::Orientation orient)'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterlayoutstruct.html#pick

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    orient : Qt.Orientation
      Passed on as its number.
    """
    #  int QSplitterLayoutStruct::pick(const QSize &size, Qt::Orientation
    #      orient)
    return self.uglySide.call(
        'ritual_ZN21QSplitterLayoutStruct4pickERK5QSizeN2Qt11OrientationE',
        self._valueOf(size), orient.value,
    )


#  Qt's 'QList<QSplitterLayoutStruct *>': the list of QSplitterLayoutStruct,
#  which 'QList[QSplitterLayoutStruct]' gives. It is made here, so that there
#  is one as soon as there can be a QSplitterLayoutStruct.
QList.createSpecialization(
    QSplitterLayoutStruct, 'address',
    make='ritual_list_make_QSplitterLayoutStruct_ptr',
    add='ritual_list_add_QSplitterLayoutStruct_ptr',
    size='ritual_list_size_QSplitterLayoutStruct_ptr',
    at='ritual_list_at_QSplitterLayoutStruct_ptr',
    drop='ritual_list_drop_QSplitterLayoutStruct_ptr',
)
