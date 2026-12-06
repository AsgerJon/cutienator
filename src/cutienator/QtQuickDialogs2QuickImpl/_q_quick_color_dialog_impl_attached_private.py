"""
QQuickColorDialogImplAttachedPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolordialogimpl_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickColorDialogImplAttachedPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickColorDialogImplAttached


class QQuickColorDialogImplAttachedPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickColorDialogImplAttachedPrivate: a plain Python
  object standing in front of one C++ QQuickColorDialogImplAttachedPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickColorDialogImplAttachedPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickColorDialogImplAttachedPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickColorDialogImplAttachedPrivate that Python can read are attributes, 5
  in all: 'buttonBox', 'eyeDropperButton', 'colorInputs', 'colorPicker',
  'alphaSlider'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickColorDialogImplAttached
    *QQuickColorDialogImplAttachedPrivate::q_func() const': takes in Python
    what 'QQuickColorDialogImplAttached
    *QQuickColorDialogImplAttachedPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickDialogButtonBox>
    QQuickColorDialogImplAttachedPrivate::buttonBox': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickAbstractButton>
    QQuickColorDialogImplAttachedPrivate::eyeDropperButton': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickColorInputs>
    QQuickColorDialogImplAttachedPrivate::colorInputs': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickAbstractColorPicker>
    QQuickColorDialogImplAttachedPrivate::colorPicker': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickSlider>
    QQuickColorDialogImplAttachedPrivate::alphaSlider': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickColorDialogImplAttachedPrivate is created at the first use,
    not by 'QQuickColorDialogImplAttachedPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickColorDialogImplAttachedPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickColorDialogImplAttachedPrivate'

  #  A C++ QQuickColorDialogImplAttachedPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickColorDialogImplAttachedPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickColorDialogImplAttachedPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  buttonBox = Field()
  eyeDropperButton = Field()
  colorInputs = Field()
  colorPicker = Field()
  alphaSlider = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonBox.GET
  def _getButtonBox(self) -> Optional[QQuickDialogButtonBox]:
    """
    Reads Qt's data member 'QPointer<QQuickDialogButtonBox>
    QQuickColorDialogImplAttachedPrivate::buttonBox'.
    """
    #  reads the data member QPointer<QQuickDialogButtonBox>
    #      QQuickColorDialogImplAttachedPrivate::buttonBox
    address = self.uglySide.call(
        'ritual_get_36QQuickColorDialogImplAttachedPrivate9buttonBox',
    )
    from ..QtQuickTemplates2 import QQuickDialogButtonBox
    return QQuickDialogButtonBox._cuteAt(address)

  @eyeDropperButton.GET
  def _getEyeDropperButton(self) -> Optional[QQuickAbstractButton]:
    """
    Reads Qt's data member 'QPointer<QQuickAbstractButton>
    QQuickColorDialogImplAttachedPrivate::eyeDropperButton'.
    """
    #  reads the data member QPointer<QQuickAbstractButton>
    #      QQuickColorDialogImplAttachedPrivate::eyeDropperButton
    address = self.uglySide.call(
        'ritual_get_36QQuickColorDialogImplAttachedPrivate16eyeDropperButto'
        'n',
    )
    from ..QtQuickTemplates2 import QQuickAbstractButton
    return QQuickAbstractButton._cuteAt(address)

  @colorInputs.GET
  def _getColorInputs(self) -> Optional[QQuickColorInputs]:
    """
    Reads Qt's data member 'QPointer<QQuickColorInputs>
    QQuickColorDialogImplAttachedPrivate::colorInputs'.
    """
    #  reads the data member QPointer<QQuickColorInputs>
    #      QQuickColorDialogImplAttachedPrivate::colorInputs
    address = self.uglySide.call(
        'ritual_get_36QQuickColorDialogImplAttachedPrivate11colorInputs',
    )
    from . import QQuickColorInputs
    return QQuickColorInputs._cuteAt(address)

  @colorPicker.GET
  def _getColorPicker(self) -> Optional[QQuickAbstractColorPicker]:
    """
    Reads Qt's data member 'QPointer<QQuickAbstractColorPicker>
    QQuickColorDialogImplAttachedPrivate::colorPicker'.
    """
    #  reads the data member QPointer<QQuickAbstractColorPicker>
    #      QQuickColorDialogImplAttachedPrivate::colorPicker
    address = self.uglySide.call(
        'ritual_get_36QQuickColorDialogImplAttachedPrivate11colorPicker',
    )
    from . import QQuickAbstractColorPicker
    return QQuickAbstractColorPicker._cuteAt(address)

  @alphaSlider.GET
  def _getAlphaSlider(self) -> Optional[QQuickSlider]:
    """
    Reads Qt's data member 'QPointer<QQuickSlider>
    QQuickColorDialogImplAttachedPrivate::alphaSlider'.
    """
    #  reads the data member QPointer<QQuickSlider>
    #      QQuickColorDialogImplAttachedPrivate::alphaSlider
    address = self.uglySide.call(
        'ritual_get_36QQuickColorDialogImplAttachedPrivate11alphaSlider',
    )
    from ..QtQuickTemplates2 import QQuickSlider
    return QQuickSlider._cuteAt(address)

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickColorDialogImplAttachedPrivate::
    QQuickColorDialogImplAttachedPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcolordialogimplattachedprivate.html
    """
    #  QQuickColorDialogImplAttachedPrivate::
    #      QQuickColorDialogImplAttachedPrivate()
    self._noteCreation(
        QQuickColorDialogImplAttachedPrivate, lambda: Rituals.callFrom(
            'QtQuickDialogs2QuickImpl',
            'ritual_ZN36QQuickColorDialogImplAttachedPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickColorDialogImplAttached]:
    """
    Calls Qt's 'QQuickColorDialogImplAttached
    *QQuickColorDialogImplAttachedPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcolordialogimplattachedprivate.html#q_func

    Returns
    -------

    Optional[QQuickColorDialogImplAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickColorDialogImplAttached
    #      *QQuickColorDialogImplAttachedPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN36QQuickColorDialogImplAttachedPrivate6q_funcEv',
    )
    from . import QQuickColorDialogImplAttached
    return QQuickColorDialogImplAttached._cuteAt(address)
