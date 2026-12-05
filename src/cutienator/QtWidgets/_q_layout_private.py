"""
QLayoutPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlayout_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLayoutPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QLayout, QSizePolicy, QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QLayoutItem, QSpacerItem, QWidget, QWidgetItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLayoutItem = WAIT['QLayoutItem']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLayoutPrivate(QObjectPrivate):
  """
  The cute side of Qt's QLayoutPrivate: a plain Python object standing in
  front of one C++ QLayoutPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QLayoutPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLayoutPrivate that has a ritual and that Python can
  call so far, 9 names in all: 'q_func', 'getMargin', 'doResize',
  'reparentChildWidgets', 'checkWidget', 'checkLayout', 'createWidgetItem',
  'createSpacerItem', 'replaceAt'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QLayoutPrivate that Python can read
  are attributes, 13 in all: 'insideSpacing', 'userLeftMargin',
  'userTopMargin', 'userRightMargin', 'userBottomMargin', 'topLevel',
  'enabled', 'activated', 'autoNewChild', 'horizontalConstraint',
  'verticalConstraint', 'rect', 'menubar'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QLayout *QLayoutPrivate::q_func() const': takes in Python
    what 'QLayout *QLayoutPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QLayoutPrivate is created at the first use, not by
    'QLayoutPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLayoutPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QLayout, QWidget)
  @overload(QLayout, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def createWidgetItem(
      layout: Optional[QLayout],
      widget: Optional[QWidget],
  ) -> Optional[QWidgetItem]:
    """
    Calls Qt's 'QWidgetItem *QLayoutPrivate::createWidgetItem(const QLayout
    *layout, QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlayoutprivate.html#createWidgetItem

    Parameters
    ----------

    layout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWidgetItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidgetItem *QLayoutPrivate::createWidgetItem(const QLayout *layout,
    #      QWidget *widget)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN14QLayoutPrivate16createWidgetItemEPK7QLayoutP7QWidget',
        CuteMixin._addressOf(layout), CuteMixin._addressOf(widget),
    )
    from . import QWidgetItem
    return QWidgetItem._cuteAt(address)

  @staticmethod
  @overload(QLayout, int, int)
  @overload(NoneType, int, int)
  @overload(QLayout, int, int, QSizePolicy.Policy)
  @overload(NoneType, int, int, QSizePolicy.Policy)
  @overload(QLayout, int, int, QSizePolicy.Policy, QSizePolicy.Policy)
  @overload(NoneType, int, int, QSizePolicy.Policy, QSizePolicy.Policy)
  def createSpacerItem(
      layout: Optional[QLayout],
      w: int,
      h: int,
      hPolicy: QSizePolicy.Policy = QSizePolicy.Policy.Minimum,
      vPolicy: QSizePolicy.Policy = QSizePolicy.Policy.Minimum,
  ) -> Optional[QSpacerItem]:
    """
    Calls Qt's 'QSpacerItem *QLayoutPrivate::createSpacerItem(const QLayout
    *layout, int w, int h, QSizePolicy::Policy hPolicy, QSizePolicy::Policy
    vPolicy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlayoutprivate.html#createSpacerItem

    Parameters
    ----------

    layout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    hPolicy : QSizePolicy.Policy
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.Policy.Minimum.

    vPolicy : QSizePolicy.Policy
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.Policy.Minimum.

    Returns
    -------

    Optional[QSpacerItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpacerItem *QLayoutPrivate::createSpacerItem(const QLayout *layout,
    #      int w, int h, QSizePolicy::Policy hPolicy, QSizePolicy::Policy
    #      vPolicy)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN14QLayoutPrivate16createSpacerItemEPK7QLayoutiiN11QSizePo'
        'licy6PolicyES4_',
        CuteMixin._addressOf(layout), w, h, hPolicy.value, vPolicy.value,
    )
    from . import QSpacerItem
    return QSpacerItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLayoutPrivate'

  #  A C++ QLayoutPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLayoutPrivate'

  #  The functions Qt calls itself that QLayoutPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'replaceAt': (
          ('_ZN14QLayoutPrivate9replaceAtEiP11QLayoutItem',
           ('address', 'address', 'QtWidgets:QLayoutItem'),
           (
               ('int', 'number', ''),
               ('address', 'address', 'QtWidgets:QLayoutItem'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLayoutPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  insideSpacing = Field()
  userLeftMargin = Field()
  userTopMargin = Field()
  userRightMargin = Field()
  userBottomMargin = Field()
  topLevel = Field()
  enabled = Field()
  activated = Field()
  autoNewChild = Field()
  horizontalConstraint = Field()
  verticalConstraint = Field()
  rect = Field()
  menubar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @insideSpacing.GET
  def _getInsideSpacing(self) -> int:
    """
    Reads Qt's data member 'int QLayoutPrivate::insideSpacing'.
    """
    #  reads the data member int QLayoutPrivate::insideSpacing
    return self.uglySide.call('ritual_get_14QLayoutPrivate13insideSpacing')

  @userLeftMargin.GET
  def _getUserLeftMargin(self) -> int:
    """
    Reads Qt's data member 'int QLayoutPrivate::userLeftMargin'.
    """
    #  reads the data member int QLayoutPrivate::userLeftMargin
    return self.uglySide.call('ritual_get_14QLayoutPrivate14userLeftMargin')

  @userTopMargin.GET
  def _getUserTopMargin(self) -> int:
    """
    Reads Qt's data member 'int QLayoutPrivate::userTopMargin'.
    """
    #  reads the data member int QLayoutPrivate::userTopMargin
    return self.uglySide.call('ritual_get_14QLayoutPrivate13userTopMargin')

  @userRightMargin.GET
  def _getUserRightMargin(self) -> int:
    """
    Reads Qt's data member 'int QLayoutPrivate::userRightMargin'.
    """
    #  reads the data member int QLayoutPrivate::userRightMargin
    return self.uglySide.call('ritual_get_14QLayoutPrivate15userRightMargin')

  @userBottomMargin.GET
  def _getUserBottomMargin(self) -> int:
    """
    Reads Qt's data member 'int QLayoutPrivate::userBottomMargin'.
    """
    #  reads the data member int QLayoutPrivate::userBottomMargin
    return self.uglySide.call(
        'ritual_get_14QLayoutPrivate16userBottomMargin',
    )

  @topLevel.GET
  def _getTopLevel(self) -> int:
    """
    Reads Qt's data member 'uint QLayoutPrivate::topLevel'.
    """
    #  reads the data member uint QLayoutPrivate::topLevel
    return self.uglySide.call('ritual_get_14QLayoutPrivate8topLevel')

  @enabled.GET
  def _getEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QLayoutPrivate::enabled'.
    """
    #  reads the data member uint QLayoutPrivate::enabled
    return self.uglySide.call('ritual_get_14QLayoutPrivate7enabled')

  @activated.GET
  def _getActivated(self) -> int:
    """
    Reads Qt's data member 'uint QLayoutPrivate::activated'.
    """
    #  reads the data member uint QLayoutPrivate::activated
    return self.uglySide.call('ritual_get_14QLayoutPrivate9activated')

  @autoNewChild.GET
  def _getAutoNewChild(self) -> int:
    """
    Reads Qt's data member 'uint QLayoutPrivate::autoNewChild'.
    """
    #  reads the data member uint QLayoutPrivate::autoNewChild
    return self.uglySide.call('ritual_get_14QLayoutPrivate12autoNewChild')

  @horizontalConstraint.GET
  def _getHorizontalConstraint(self) -> QLayout.SizeConstraint:
    """
    Reads Qt's data member 'QLayout::SizeConstraint
    QLayoutPrivate::horizontalConstraint'.
    """
    #  reads the data member QLayout::SizeConstraint
    #      QLayoutPrivate::horizontalConstraint
    return QLayout.SizeConstraint(self.uglySide.call(
        'ritual_get_14QLayoutPrivate20horizontalConstraint',
    ))

  @verticalConstraint.GET
  def _getVerticalConstraint(self) -> QLayout.SizeConstraint:
    """
    Reads Qt's data member 'QLayout::SizeConstraint
    QLayoutPrivate::verticalConstraint'.
    """
    #  reads the data member QLayout::SizeConstraint
    #      QLayoutPrivate::verticalConstraint
    return QLayout.SizeConstraint(self.uglySide.call(
        'ritual_get_14QLayoutPrivate18verticalConstraint',
    ))

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QLayoutPrivate::rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLayoutPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QLayoutPrivate::rect
    address = self.uglySide.call('ritual_get_14QLayoutPrivate4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @menubar.GET
  def _getMenubar(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QLayoutPrivate::menubar'.
    """
    #  reads the data member QWidget * QLayoutPrivate::menubar
    address = self.uglySide.call('ritual_get_14QLayoutPrivate7menubar')
    from . import QWidget
    return QWidget._cuteAt(address)

  @overload(QWidget)
  @overload(NoneType)
  def checkWidget(self, widget: Optional[QWidget]) -> bool:
    """
    Calls Qt's 'bool QLayoutPrivate::checkWidget(QWidget *widget) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutprivate.html#checkWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QLayoutPrivate::checkWidget(QWidget *widget) const
    return self.uglySide.call(
        'ritual_ZNK14QLayoutPrivate11checkWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QLayout)
  @overload(NoneType)
  def checkLayout(self, otherLayout: Optional[QLayout]) -> bool:
    """
    Calls Qt's 'bool QLayoutPrivate::checkLayout(QLayout *otherLayout)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutprivate.html#checkLayout

    Parameters
    ----------

    otherLayout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QLayoutPrivate::checkLayout(QLayout *otherLayout) const
    return self.uglySide.call(
        'ritual_ZNK14QLayoutPrivate11checkLayoutEP7QLayout',
        self._addressOf(otherLayout),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @insideSpacing.SET
  def _setInsideSpacing(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutPrivate::insideSpacing'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('insideSpacing', value, int)
    #  writes the data member int QLayoutPrivate::insideSpacing
    self.uglySide.call('ritual_set_14QLayoutPrivate13insideSpacing', value)

  @userLeftMargin.SET
  def _setUserLeftMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutPrivate::userLeftMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userLeftMargin', value, int)
    #  writes the data member int QLayoutPrivate::userLeftMargin
    self.uglySide.call('ritual_set_14QLayoutPrivate14userLeftMargin', value)

  @userTopMargin.SET
  def _setUserTopMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutPrivate::userTopMargin'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userTopMargin', value, int)
    #  writes the data member int QLayoutPrivate::userTopMargin
    self.uglySide.call('ritual_set_14QLayoutPrivate13userTopMargin', value)

  @userRightMargin.SET
  def _setUserRightMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutPrivate::userRightMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userRightMargin', value, int)
    #  writes the data member int QLayoutPrivate::userRightMargin
    self.uglySide.call('ritual_set_14QLayoutPrivate15userRightMargin', value)

  @userBottomMargin.SET
  def _setUserBottomMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutPrivate::userBottomMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userBottomMargin', value, int)
    #  writes the data member int QLayoutPrivate::userBottomMargin
    self.uglySide.call(
        'ritual_set_14QLayoutPrivate16userBottomMargin', value,
    )

  @topLevel.SET
  def _setTopLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLayoutPrivate::topLevel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topLevel', value, int)
    #  writes the data member uint QLayoutPrivate::topLevel
    self.uglySide.call('ritual_set_14QLayoutPrivate8topLevel', value)

  @enabled.SET
  def _setEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLayoutPrivate::enabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('enabled', value, int)
    #  writes the data member uint QLayoutPrivate::enabled
    self.uglySide.call('ritual_set_14QLayoutPrivate7enabled', value)

  @activated.SET
  def _setActivated(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLayoutPrivate::activated'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('activated', value, int)
    #  writes the data member uint QLayoutPrivate::activated
    self.uglySide.call('ritual_set_14QLayoutPrivate9activated', value)

  @autoNewChild.SET
  def _setAutoNewChild(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLayoutPrivate::autoNewChild'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoNewChild', value, int)
    #  writes the data member uint QLayoutPrivate::autoNewChild
    self.uglySide.call('ritual_set_14QLayoutPrivate12autoNewChild', value)

  @horizontalConstraint.SET
  def _setHorizontalConstraint(self, value: QLayout.SizeConstraint) -> None:
    """
    Writes Qt's data member 'QLayout::SizeConstraint
    QLayoutPrivate::horizontalConstraint'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QLayout.SizeConstraint):
      raise TypeException(
          'horizontalConstraint', value, QLayout.SizeConstraint)
    #  writes the data member QLayout::SizeConstraint
    #      QLayoutPrivate::horizontalConstraint
    self.uglySide.call(
        'ritual_set_14QLayoutPrivate20horizontalConstraint', value.value,
    )

  @verticalConstraint.SET
  def _setVerticalConstraint(self, value: QLayout.SizeConstraint) -> None:
    """
    Writes Qt's data member 'QLayout::SizeConstraint
    QLayoutPrivate::verticalConstraint'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QLayout.SizeConstraint):
      raise TypeException(
          'verticalConstraint', value, QLayout.SizeConstraint)
    #  writes the data member QLayout::SizeConstraint
    #      QLayoutPrivate::verticalConstraint
    self.uglySide.call(
        'ritual_set_14QLayoutPrivate18verticalConstraint', value.value,
    )

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QLayoutPrivate::rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QLayoutPrivate::rect
    self.uglySide.call(
        'ritual_set_14QLayoutPrivate4rect', self._valueOf(value),
    )

  @menubar.SET
  def _setMenubar(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QLayoutPrivate::menubar'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('menubar', value, QWidget, NoneType)
    #  writes the data member QWidget * QLayoutPrivate::menubar
    self.uglySide.call(
        'ritual_set_14QLayoutPrivate7menubar', self._addressOf(value),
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
    Notes what was given, for Qt's 'QLayoutPrivate::QLayoutPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutprivate.html#QLayoutPrivate
    """
    #  QLayoutPrivate::QLayoutPrivate()
    self._noteCreation(QLayoutPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QLayoutPrivateC1Ev',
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

  def q_func(self) -> Optional[QLayout]:
    """
    Calls Qt's 'QLayout *QLayoutPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutprivate.html#q_func

    Returns
    -------

    Optional[QLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayout *QLayoutPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QLayoutPrivate6q_funcEv')
    return QLayout._cuteAt(address)

  @overload(int, QStyle.PixelMetric)
  def getMargin(self, userMargin: int, pm: QStyle.PixelMetric) -> int:
    """
    Calls Qt's 'void QLayoutPrivate::getMargin(int *result, int userMargin,
    QStyle::PixelMetric pm) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutprivate.html#getMargin

    Parameters
    ----------

    userMargin : int
      Passed on as it is.

    pm : QStyle.PixelMetric
      Passed on as its number.

    Returns
    -------

    int
      What Qt left in 'result', in that order.
    """
    #  void QLayoutPrivate::getMargin(int *result, int userMargin,
    #      QStyle::PixelMetric pm) const
    result = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK14QLayoutPrivate9getMarginEPiiN6QStyle11PixelMetricE',
        ctypes.addressof(result), userMargin, pm.value,
    )
    return result.value

  def doResize(self) -> None:
    """
    Calls Qt's 'void QLayoutPrivate::doResize()'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutprivate.html#doResize
    """
    #  void QLayoutPrivate::doResize()
    self.uglySide.call('ritual_ZN14QLayoutPrivate8doResizeEv')

  @overload(QWidget)
  @overload(NoneType)
  def reparentChildWidgets(self, mw: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QLayoutPrivate::reparentChildWidgets(QWidget *mw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlayoutprivate.html#reparentChildWidgets

    Parameters
    ----------

    mw : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLayoutPrivate::reparentChildWidgets(QWidget *mw)
    self.uglySide.call(
        'ritual_ZN14QLayoutPrivate20reparentChildWidgetsEP7QWidget',
        self._addressOf(mw),
    )

  @overload(int, QLayoutItem)
  @overload(int, NoneType)
  def replaceAt(
      self,
      a0: int,
      a1: Optional[QLayoutItem],
  ) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QLayoutPrivate::replaceAt(int a0, QLayoutItem
    *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutprivate.html#replaceAt

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    a1 : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QLayoutPrivate::replaceAt(int a0, QLayoutItem *a1)
    ritual = 'ritual_ZN14QLayoutPrivate9replaceAtEiP11QLayoutItem'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QLayoutPrivate9replaceAtEiP11QLayoutItem'
    address = self.uglySide.call(
        ritual, a0, self._addressOf(a1, 'QLayoutItem'),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)
