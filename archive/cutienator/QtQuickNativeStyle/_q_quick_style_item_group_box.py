"""
QQuickStyleItemGroupBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemgroupbox_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStyleItemGroupBox to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtQuick import QQuickItem
from . import QQuickStyleItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPointF
  from ..QtGui import QFont, QPainter
  from . import QQuickStyleMargins, StyleItemGeometry
  from ..QtWidgets import QStyleOptionGroupBox
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QStyleOptionGroupBox = WAIT['QStyleOptionGroupBox']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStyleItemGroupBox(QQuickStyleItem):
  """
  The cute side of Qt's QQuickStyleItemGroupBox: a plain Python object
  standing in front of one C++ QQuickStyleItemGroupBox.

  It is built on the cute 'QQuickStyleItem', as Qt's QQuickStyleItemGroupBox
  is built on Qt's QQuickStyleItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickStyleItemGroupBox that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'groupBoxPadding',
  'labelPos', 'styleFont', 'groupBoxPaddingChanged', 'labelPosChanged',
  'paintEvent', 'calculateGeometry', 'initStyleOption'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQuickStyleItemGroupBox that Python can read are
  attributes, 2 in all: 'm_groupBoxPadding', 'm_labelPos'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickStyleItemGroupBox::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickStyleItemGroupBox::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 2 not a gap; 1 leans on
  'QQuickStyleItemGroupBox; 1 leans on 'vtable for QQuickStyleItemGroupBox',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QQuickStyleItemGroupBox is created at the first use, not by
    'QQuickStyleItemGroupBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStyleItemGroupBox.
  - Qt tells when it has removed the C++ QQuickStyleItemGroupBox. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickStyleItemGroupBox that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyleItemGroupBox'
  #  The signals Qt declares in QQuickStyleItemGroupBox, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('groupBoxPaddingChanged', 'labelPosChanged')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStyleItemGroupBox, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_groupBoxPadding = Field()
  m_labelPos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_groupBoxPadding.GET
  def _getM_groupBoxPadding(self) -> QQuickStyleMargins:
    """
    Reads Qt's data member 'QQuickStyleMargins
    QQuickStyleItemGroupBox::m_groupBoxPadding' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickStyleItemGroupBox. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickStyleMargins
    #      QQuickStyleItemGroupBox::m_groupBoxPadding
    address = self.uglySide.call(
        'ritual_get_23QQuickStyleItemGroupBox17m_groupBoxPadding',
    )
    from . import QQuickStyleMargins
    return QQuickStyleMargins._cuteInside(address, self)

  @m_labelPos.GET
  def _getM_labelPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickStyleItemGroupBox::m_labelPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickStyleItemGroupBox. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickStyleItemGroupBox::m_labelPos
    address = self.uglySide.call(
        'ritual_get_23QQuickStyleItemGroupBox10m_labelPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickStyleItemGroupBox::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickStyleItemGroupBox::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemGroupBox10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def groupBoxPadding(self) -> QQuickStyleMargins:
    """
    Calls Qt's 'QQuickStyleMargins QQuickStyleItemGroupBox::groupBoxPadding()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#groupBoxPadding

    Returns
    -------

    QQuickStyleMargins
      A new cute QQuickStyleMargins around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickStyleMargins QQuickStyleItemGroupBox::groupBoxPadding() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemGroupBox15groupBoxPaddingEv',
    )
    from . import QQuickStyleMargins
    return QQuickStyleMargins._cuteOwning(address)

  def labelPos(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickStyleItemGroupBox::labelPos() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#labelPos

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickStyleItemGroupBox::labelPos() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemGroupBox8labelPosEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def styleFont(self, control: Optional[QQuickItem]) -> QFont:
    """
    Calls Qt's 'QFont QQuickStyleItemGroupBox::styleFont(QQuickItem *control)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#styleFont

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
    #  QFont QQuickStyleItemGroupBox::styleFont(QQuickItem *control) const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemGroupBox9styleFontEP10QQuickItem',
        self._addressOf(control),
    )
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_groupBoxPadding.SET
  def _setM_groupBoxPadding(self, value: QQuickStyleMargins) -> None:
    """
    Writes Qt's data member 'QQuickStyleMargins
    QQuickStyleItemGroupBox::m_groupBoxPadding'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickStyleMargins
    if not isinstance(value, QQuickStyleMargins):
      raise TypeException('m_groupBoxPadding', value, QQuickStyleMargins)
    #  writes the data member QQuickStyleMargins
    #      QQuickStyleItemGroupBox::m_groupBoxPadding
    self.uglySide.call(
        'ritual_set_23QQuickStyleItemGroupBox17m_groupBoxPadding',
        self._valueOf(value),
    )

  @m_labelPos.SET
  def _setM_labelPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickStyleItemGroupBox::m_labelPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_labelPos', value, QPointF)
    #  writes the data member QPointF QQuickStyleItemGroupBox::m_labelPos
    self.uglySide.call(
        'ritual_set_23QQuickStyleItemGroupBox10m_labelPos',
        self._valueOf(value, 'QPointF'),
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
    Qt's 'QQuickStyleItemGroupBox::QQuickStyleItemGroupBox()': leans on
    'vtable for QQuickStyleItemGroupBox', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyleItemGroupBox.__init__' has no cute function yet. Qt's "
        "'QQuickStyleItemGroupBox::QQuickStyleItemGroupBox()': leans on "
        "'vtable for QQuickStyleItemGroupBox', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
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

  def groupBoxPaddingChanged(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItemGroupBox::groupBoxPaddingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html
    """
    #  void QQuickStyleItemGroupBox::groupBoxPaddingChanged()
    self.uglySide.call(
        'ritual_ZN23QQuickStyleItemGroupBox22groupBoxPaddingChangedEv',
    )

  def labelPosChanged(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItemGroupBox::labelPosChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#labelPosChanged
    """
    #  void QQuickStyleItemGroupBox::labelPosChanged()
    self.uglySide.call(
        'ritual_ZN23QQuickStyleItemGroupBox15labelPosChangedEv',
    )

  @overload(QPainter)
  @overload(NoneType)
  def paintEvent(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QQuickStyleItemGroupBox::paintEvent(QPainter *painter)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#paintEvent

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStyleItemGroupBox::paintEvent(QPainter *painter) const
    self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemGroupBox10paintEventEP8QPainter',
        self._addressOf(painter),
    )

  def calculateGeometry(self) -> StyleItemGeometry:
    """
    Calls Qt's 'StyleItemGeometry
    QQuickStyleItemGroupBox::calculateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#calculateGeometry

    Returns
    -------

    StyleItemGeometry
      A new cute StyleItemGeometry around the copy Qt gave back. Python owns
      it.
    """
    #  StyleItemGeometry QQuickStyleItemGroupBox::calculateGeometry()
    address = self.uglySide.call(
        'ritual_ZN23QQuickStyleItemGroupBox17calculateGeometryEv',
    )
    from . import StyleItemGeometry
    return StyleItemGeometry._cuteOwning(address)

  @overload(QStyleOptionGroupBox)
  def initStyleOption(self, styleOption: QStyleOptionGroupBox) -> None:
    """
    Calls Qt's 'void
    QQuickStyleItemGroupBox::initStyleOption(QStyleOptionGroupBox
    &styleOption) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemgroupbox.html#initStyleOption

    Parameters
    ----------

    styleOption : QStyleOptionGroupBox
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickStyleItemGroupBox::initStyleOption(QStyleOptionGroupBox
    #      &styleOption) const
    self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemGroupBox15initStyleOptionERN4QQC220QSty'
        'leOptionGroupBoxE',
        self._addressOf(styleOption),
    )
