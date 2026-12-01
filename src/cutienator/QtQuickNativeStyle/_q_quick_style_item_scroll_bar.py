"""
QQuickStyleItemScrollBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemscrollbar_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStyleItemScrollBar to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtQuick import QQuickItem
from . import QQuickStyleItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QFont, QPainter
  from . import StyleItemGeometry
  from ..QtWidgets import QStyleOptionSlider
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QStyleOptionSlider = WAIT['QStyleOptionSlider']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStyleItemScrollBar(QQuickStyleItem):
  """
  The cute side of Qt's QQuickStyleItemScrollBar: a plain Python object
  standing in front of one C++ QQuickStyleItemScrollBar.

  It is built on the cute 'QQuickStyleItem', as Qt's QQuickStyleItemScrollBar
  is built on Qt's QQuickStyleItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickStyleItemScrollBar that has a ritual and that
  Python can call so far, 6 names in all: 'metaObject', 'styleFont',
  'connectToControl', 'paintEvent', 'calculateGeometry', 'initStyleOption'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QQuickStyleItemScrollBar that
  Python can read are attributes, 1 in all: 'm_subControl'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickStyleItemScrollBar::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickStyleItemScrollBar::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 2 not a gap; 1 leans on
  'QQuickStyleItemScrollBar; 1 leans on 'vtable for
  QQuickStyleItemScrollBar', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQuickStyleItemScrollBar is created at the first use, not by
    'QQuickStyleItemScrollBar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStyleItemScrollBar.
  - Qt tells when it has removed the C++ QQuickStyleItemScrollBar. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickStyleItemScrollBar that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QQuickStyleItemScrollBar, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SubControl(CuteNum):
    """
    The enum 'QQuickStyleItemScrollBar::SubControl' of Qt, with the 4 names
    Qt gives in it.
    """

    Groove = Kee[int](1)
    Handle = Kee[int](2)
    AddLine = Kee[int](3)
    SubLine = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyleItemScrollBar'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStyleItemScrollBar, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_subControl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subControl.GET
  def _getM_subControl(self) -> SubControl:
    """
    Reads Qt's data member 'QQuickStyleItemScrollBar::SubControl
    QQuickStyleItemScrollBar::m_subControl'.
    """
    #  reads the data member SubControl
    #      QQuickStyleItemScrollBar::m_subControl
    return QQuickStyleItemScrollBar.SubControl(self.uglySide.call(
        'ritual_get_24QQuickStyleItemScrollBar12m_subControl',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickStyleItemScrollBar::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollbar.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickStyleItemScrollBar::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickStyleItemScrollBar10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def styleFont(self, control: Optional[QQuickItem]) -> QFont:
    """
    Calls Qt's 'QFont QQuickStyleItemScrollBar::styleFont(QQuickItem
    *control) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollbar.html#styleFont

    Parameters
    ----------

    control : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QQuickStyleItemScrollBar::styleFont(QQuickItem *control) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickStyleItemScrollBar9styleFontEP10QQuickItem',
        self._addressOf(control),
    )
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subControl.SET
  def _setM_subControl(self, value: SubControl) -> None:
    """
    Writes Qt's data member 'QQuickStyleItemScrollBar::SubControl
    QQuickStyleItemScrollBar::m_subControl'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickStyleItemScrollBar.SubControl):
      raise TypeException(
          'm_subControl', value, QQuickStyleItemScrollBar.SubControl)
    #  writes the data member SubControl
    #      QQuickStyleItemScrollBar::m_subControl
    self.uglySide.call(
        'ritual_set_24QQuickStyleItemScrollBar12m_subControl', value.value,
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
    Qt's 'QQuickStyleItemScrollBar::QQuickStyleItemScrollBar(QQuickItem
    *parent)': leans on 'vtable for QQuickStyleItemScrollBar', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyleItemScrollBar.__init__' has no cute function yet. Qt's "
        "'QQuickStyleItemScrollBar::QQuickStyleItemScrollBar(QQuickItem "
        "*parent)': leans on 'vtable for QQuickStyleItemScrollBar', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def connectToControl(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItemScrollBar::connectToControl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollbar.html#connectToControl
    """
    #  void QQuickStyleItemScrollBar::connectToControl() const
    ritual = 'ritual_ZNK24QQuickStyleItemScrollBar16connectToControlEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QQuickStyleItemScrollBar16connectToControlEv'
    self.uglySide.call(ritual)

  @overload(QPainter)
  @overload(NoneType)
  def paintEvent(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QQuickStyleItemScrollBar::paintEvent(QPainter *painter)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollbar.html#paintEvent

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStyleItemScrollBar::paintEvent(QPainter *painter) const
    self.uglySide.call(
        'ritual_ZNK24QQuickStyleItemScrollBar10paintEventEP8QPainter',
        self._addressOf(painter),
    )

  def calculateGeometry(self) -> StyleItemGeometry:
    """
    Calls Qt's 'StyleItemGeometry
    QQuickStyleItemScrollBar::calculateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollbar.html#calculateGeometry

    Returns
    -------

    StyleItemGeometry
      A new cute StyleItemGeometry around the copy Qt gave back. Python owns
      it.
    """
    #  StyleItemGeometry QQuickStyleItemScrollBar::calculateGeometry()
    address = self.uglySide.call(
        'ritual_ZN24QQuickStyleItemScrollBar17calculateGeometryEv',
    )
    from . import StyleItemGeometry
    return StyleItemGeometry._cuteOwning(address)

  @overload(QStyleOptionSlider)
  def initStyleOption(self, styleOption: QStyleOptionSlider) -> None:
    """
    Calls Qt's 'void
    QQuickStyleItemScrollBar::initStyleOption(QStyleOptionSlider
    &styleOption) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemscrollbar.html#initStyleOption

    Parameters
    ----------

    styleOption : QStyleOptionSlider
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickStyleItemScrollBar::initStyleOption(QStyleOptionSlider
    #      &styleOption) const
    self.uglySide.call(
        'ritual_ZNK24QQuickStyleItemScrollBar15initStyleOptionERN4QQC218QSt'
        'yleOptionSliderE',
        self._addressOf(styleOption),
    )
