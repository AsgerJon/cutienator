"""
QQuickMessageDialogImplAttachedPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickmessagedialogimpl_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickMessageDialogImplAttachedPrivate to be private: it declares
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

  from . import QQuickMessageDialogImplAttached


class QQuickMessageDialogImplAttachedPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickMessageDialogImplAttachedPrivate: a plain
  Python object standing in front of one C++
  QQuickMessageDialogImplAttachedPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickMessageDialogImplAttachedPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickMessageDialogImplAttachedPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickMessageDialogImplAttachedPrivate that Python can read are attributes,
  2 in all: 'buttonBox', 'detailedTextButton'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickMessageDialogImplAttached
    *QQuickMessageDialogImplAttachedPrivate::q_func() const': takes in Python
    what 'QQuickMessageDialogImplAttached
    *QQuickMessageDialogImplAttachedPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickDialogButtonBox>
    QQuickMessageDialogImplAttachedPrivate::buttonBox': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickButton>
    QQuickMessageDialogImplAttachedPrivate::detailedTextButton': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickMessageDialogImplAttachedPrivate is created at the first
    use, not by 'QQuickMessageDialogImplAttachedPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMessageDialogImplAttachedPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMessageDialogImplAttachedPrivate'

  #  A C++ QQuickMessageDialogImplAttachedPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickMessageDialogImplAttachedPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMessageDialogImplAttachedPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  buttonBox = Field()
  detailedTextButton = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonBox.GET
  def _getButtonBox(self) -> Optional[QQuickDialogButtonBox]:
    """
    Reads Qt's data member 'QPointer<QQuickDialogButtonBox>
    QQuickMessageDialogImplAttachedPrivate::buttonBox'.
    """
    #  reads the data member QPointer<QQuickDialogButtonBox>
    #      QQuickMessageDialogImplAttachedPrivate::buttonBox
    address = self.uglySide.call(
        'ritual_get_38QQuickMessageDialogImplAttachedPrivate9buttonBox',
    )
    from ..QtQuickTemplates2 import QQuickDialogButtonBox
    return QQuickDialogButtonBox._cuteAt(address)

  @detailedTextButton.GET
  def _getDetailedTextButton(self) -> Optional[QQuickButton]:
    """
    Reads Qt's data member 'QPointer<QQuickButton>
    QQuickMessageDialogImplAttachedPrivate::detailedTextButton'.
    """
    #  reads the data member QPointer<QQuickButton>
    #      QQuickMessageDialogImplAttachedPrivate::detailedTextButton
    address = self.uglySide.call(
        'ritual_get_38QQuickMessageDialogImplAttachedPrivate18detailedTextB'
        'utton',
    )
    from ..QtQuickTemplates2 import QQuickButton
    return QQuickButton._cuteAt(address)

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
    Notes what was given, for Qt's 'QQuickMessageDialogImplAttachedPrivate::
    QQuickMessageDialogImplAttachedPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmessagedialogimplattachedprivate.html
    """
    #  QQuickMessageDialogImplAttachedPrivate::
    #      QQuickMessageDialogImplAttachedPrivate()
    self._noteCreation(
        QQuickMessageDialogImplAttachedPrivate, lambda: Rituals.callFrom(
            'QtQuickDialogs2QuickImpl',
            'ritual_ZN38QQuickMessageDialogImplAttachedPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickMessageDialogImplAttached]:
    """
    Calls Qt's 'QQuickMessageDialogImplAttached
    *QQuickMessageDialogImplAttachedPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmessagedialogimplattachedprivate.html#q_func

    Returns
    -------

    Optional[QQuickMessageDialogImplAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMessageDialogImplAttached
    #      *QQuickMessageDialogImplAttachedPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN38QQuickMessageDialogImplAttachedPrivate6q_funcEv',
    )
    from . import QQuickMessageDialogImplAttached
    return QQuickMessageDialogImplAttached._cuteAt(address)
