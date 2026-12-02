"""
QQuickStyleItemCheckBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemcheckbox_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStyleItemCheckBox to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtQuick import QQuickItem
from . import QQuickStyleItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QFont, QPainter
  from . import StyleItemGeometry
  from ..QtWidgets import QStyleOptionButton
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QStyleOptionButton = WAIT['QStyleOptionButton']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStyleItemCheckBox(QQuickStyleItem):
  """
  The cute side of Qt's QQuickStyleItemCheckBox: a plain Python object
  standing in front of one C++ QQuickStyleItemCheckBox.

  It is built on the cute 'QQuickStyleItem', as Qt's QQuickStyleItemCheckBox
  is built on Qt's QQuickStyleItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickStyleItemCheckBox that has a ritual and that
  Python can call so far, 6 names in all: 'metaObject', 'styleFont',
  'connectToControl', 'paintEvent', 'calculateGeometry', 'initStyleOption'.
  None can be made from Python: one comes out of a function of another class
  that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickStyleItemCheckBox::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickStyleItemCheckBox::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 2 not a gap; 1 leans on
  'QQuickStyleItemCheckBox; 1 leans on 'vtable for QQuickStyleItemCheckBox',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QQuickStyleItemCheckBox is created at the first use, not by
    'QQuickStyleItemCheckBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStyleItemCheckBox.
  - Qt tells when it has removed the C++ QQuickStyleItemCheckBox. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickStyleItemCheckBox that has no cute function yet,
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
  __qt_class__ = 'QQuickStyleItemCheckBox'

  #  The functions Qt calls itself that QQuickStyleItemCheckBox is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initStyleOption': (
          ('_ZNK23QQuickStyleItemCheckBox15initStyleOptionERN4QQC218QStyleO'
           'ptionButtonE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QStyleOptionButton'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickStyleItemCheckBox::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemcheckbox.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickStyleItemCheckBox::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemCheckBox10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def styleFont(self, control: Optional[QQuickItem]) -> QFont:
    """
    Calls Qt's 'QFont QQuickStyleItemCheckBox::styleFont(QQuickItem *control)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemcheckbox.html#styleFont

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
    #  QFont QQuickStyleItemCheckBox::styleFont(QQuickItem *control) const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemCheckBox9styleFontEP10QQuickItem',
        self._addressOf(control),
    )
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Qt's 'QQuickStyleItemCheckBox::QQuickStyleItemCheckBox()': leans on
    'vtable for QQuickStyleItemCheckBox', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyleItemCheckBox.__init__' has no cute function yet. Qt's "
        "'QQuickStyleItemCheckBox::QQuickStyleItemCheckBox()': leans on "
        "'vtable for QQuickStyleItemCheckBox', which Qt's source does not "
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

  def connectToControl(self) -> None:
    """
    Calls Qt's 'void QQuickStyleItemCheckBox::connectToControl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemcheckbox.html#connectToControl
    """
    #  void QQuickStyleItemCheckBox::connectToControl() const
    ritual = 'ritual_ZNK23QQuickStyleItemCheckBox16connectToControlEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QQuickStyleItemCheckBox16connectToControlEv'
    self.uglySide.call(ritual)

  @overload(QPainter)
  @overload(NoneType)
  def paintEvent(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QQuickStyleItemCheckBox::paintEvent(QPainter *painter)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemcheckbox.html#paintEvent

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStyleItemCheckBox::paintEvent(QPainter *painter) const
    self.uglySide.call(
        'ritual_ZNK23QQuickStyleItemCheckBox10paintEventEP8QPainter',
        self._addressOf(painter),
    )

  def calculateGeometry(self) -> StyleItemGeometry:
    """
    Calls Qt's 'StyleItemGeometry
    QQuickStyleItemCheckBox::calculateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemcheckbox.html#calculateGeometry

    Returns
    -------

    StyleItemGeometry
      A new cute StyleItemGeometry around the copy Qt gave back. Python owns
      it.
    """
    #  StyleItemGeometry QQuickStyleItemCheckBox::calculateGeometry()
    address = self.uglySide.call(
        'ritual_ZN23QQuickStyleItemCheckBox17calculateGeometryEv',
    )
    from . import StyleItemGeometry
    return StyleItemGeometry._cuteOwning(address)

  @overload(QStyleOptionButton)
  def initStyleOption(self, styleOption: QStyleOptionButton) -> None:
    """
    Calls Qt's 'void
    QQuickStyleItemCheckBox::initStyleOption(QStyleOptionButton &styleOption)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemcheckbox.html#initStyleOption

    Parameters
    ----------

    styleOption : QStyleOptionButton
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickStyleItemCheckBox::initStyleOption(QStyleOptionButton
    #      &styleOption) const
    ritual = (
        'ritual_ZNK23QQuickStyleItemCheckBox15initStyleOptionERN4QQC218QSty'
        'leOptionButtonE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QQuickStyleItemCheckBox15initStyleOptionERN4QQC2'
          '18QStyleOptionButtonE')
    self.uglySide.call(ritual, self._addressOf(styleOption))
