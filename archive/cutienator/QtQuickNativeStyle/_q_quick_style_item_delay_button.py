"""
QQuickStyleItemDelayButton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemdelaybutton_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStyleItemDelayButton to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from . import QQuickStyleItemButton

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtWidgets import QStyleOptionButton
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QStyleOptionButton = WAIT['QStyleOptionButton']


class QQuickStyleItemDelayButton(QQuickStyleItemButton):
  """
  The cute side of Qt's QQuickStyleItemDelayButton: a plain Python object
  standing in front of one C++ QQuickStyleItemDelayButton.

  It is built on the cute 'QQuickStyleItemButton', as Qt's
  QQuickStyleItemDelayButton is built on Qt's QQuickStyleItemButton, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickStyleItemDelayButton that has a ritual and
  that Python can call so far, 3 names in all: 'metaObject',
  'connectToControl', 'initStyleOption'. None can be made from Python: one
  comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickStyleItemDelayButton::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickStyleItemDelayButton::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 1 leans on
  'QQuickStyleItemDelayButton; 1 leans on 'vtable for QQuickStyleItemButton',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QQuickStyleItemDelayButton is created at the first use, not by
    'QQuickStyleItemDelayButton(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStyleItemDelayButton.
  - Qt tells when it has removed the C++ QQuickStyleItemDelayButton. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickStyleItemDelayButton that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyleItemDelayButton'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickStyleItemDelayButton::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemdelaybutton.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickStyleItemDelayButton::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickStyleItemDelayButton10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
    Qt's 'QQuickStyleItemDelayButton::QQuickStyleItemDelayButton()': leans on
    'vtable for QQuickStyleItemButton', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickStyleItemDelayButton.__init__' has no cute function yet. "
        "Qt's 'QQuickStyleItemDelayButton::QQuickStyleItemDelayButton()': "
        "leans on 'vtable for QQuickStyleItemButton', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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
    Calls Qt's 'void QQuickStyleItemDelayButton::connectToControl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemdelaybutton.html#connectToControl
    """
    #  void QQuickStyleItemDelayButton::connectToControl() const
    ritual = 'ritual_ZNK26QQuickStyleItemDelayButton16connectToControlEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QQuickStyleItemDelayButton16connectToControlEv')
    self.uglySide.call(ritual)

  @overload(QStyleOptionButton)
  def initStyleOption(self, styleOption: QStyleOptionButton) -> None:
    """
    Calls Qt's 'void
    QQuickStyleItemDelayButton::initStyleOption(QStyleOptionButton
    &styleOption) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleitemdelaybutton.html#initStyleOption

    Parameters
    ----------

    styleOption : QStyleOptionButton
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickStyleItemDelayButton::initStyleOption(QStyleOptionButton
    #      &styleOption) const
    ritual = (
        'ritual_ZNK26QQuickStyleItemDelayButton15initStyleOptionERN4QQC218Q'
        'StyleOptionButtonE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QQuickStyleItemDelayButton15initStyleOptionERN4Q'
          'QC218QStyleOptionButtonE')
    self.uglySide.call(ritual, self._addressOf(styleOption))
