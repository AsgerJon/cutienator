"""
QQuickPopupAnchorsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpopupanchors_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickPopupAnchorsPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickPopupAnchors
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickPopupAnchors = WAIT['QQuickPopupAnchors']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPopupAnchorsPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickPopupAnchorsPrivate: a plain Python object
  standing in front of one C++ QQuickPopupAnchorsPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickPopupAnchorsPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPopupAnchorsPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'get'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPopupAnchorsPrivate that Python can read are attributes, 2 in all:
  'popup', 'centerIn'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPopupAnchors *QQuickPopupAnchorsPrivate::q_func()
    const': takes in Python what 'QQuickPopupAnchors
    *QQuickPopupAnchorsPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickPopupAnchorsPrivate is created at the first use, not by
    'QQuickPopupAnchorsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPopupAnchorsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickPopupAnchors)
  @overload(NoneType)
  def get(
      popupAnchors: Optional[QQuickPopupAnchors],
  ) -> Optional[QQuickPopupAnchorsPrivate]:
    """
    Calls Qt's 'QQuickPopupAnchorsPrivate
    *QQuickPopupAnchorsPrivate::get(QQuickPopupAnchors *popupAnchors)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupanchorsprivate.html#get

    Parameters
    ----------

    popupAnchors : Optional[QQuickPopupAnchors]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPopupAnchorsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopupAnchorsPrivate
    #      *QQuickPopupAnchorsPrivate::get(QQuickPopupAnchors *popupAnchors)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN25QQuickPopupAnchorsPrivate3getEP18QQuickPopupAnchors',
        CuteMixin._addressOf(popupAnchors),
    )
    return QQuickPopupAnchorsPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPopupAnchorsPrivate'

  #  A C++ QQuickPopupAnchorsPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPopupAnchorsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPopupAnchorsPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  popup = Field()
  centerIn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @popup.GET
  def _getPopup(self) -> Optional[QQuickPopup]:
    """
    Reads Qt's data member 'QQuickPopup * QQuickPopupAnchorsPrivate::popup'.
    """
    #  reads the data member QQuickPopup * QQuickPopupAnchorsPrivate::popup
    address = self.uglySide.call(
        'ritual_get_25QQuickPopupAnchorsPrivate5popup',
    )
    from . import QQuickPopup
    return QQuickPopup._cuteAt(address)

  @centerIn.GET
  def _getCenterIn(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickPopupAnchorsPrivate::centerIn'.
    """
    #  reads the data member QQuickItem * QQuickPopupAnchorsPrivate::centerIn
    address = self.uglySide.call(
        'ritual_get_25QQuickPopupAnchorsPrivate8centerIn',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @popup.SET
  def _setPopup(self, value: QQuickPopup) -> None:
    """
    Writes Qt's data member 'QQuickPopup * QQuickPopupAnchorsPrivate::popup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickPopup
    if not isinstance(value, (QQuickPopup, NoneType)):
      raise TypeException('popup', value, QQuickPopup, NoneType)
    #  writes the data member QQuickPopup * QQuickPopupAnchorsPrivate::popup
    self.uglySide.call(
        'ritual_set_25QQuickPopupAnchorsPrivate5popup',
        self._addressOf(value),
    )

  @centerIn.SET
  def _setCenterIn(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickPopupAnchorsPrivate::centerIn'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('centerIn', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickPopupAnchorsPrivate::centerIn
    self.uglySide.call(
        'ritual_set_25QQuickPopupAnchorsPrivate8centerIn',
        self._addressOf(value),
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
    Notes what was given, for Qt's
    'QQuickPopupAnchorsPrivate::QQuickPopupAnchorsPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupanchorsprivate.html
    """
    #  QQuickPopupAnchorsPrivate::QQuickPopupAnchorsPrivate()
    self._noteCreation(QQuickPopupAnchorsPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN25QQuickPopupAnchorsPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPopupAnchors]:
    """
    Calls Qt's 'QQuickPopupAnchors *QQuickPopupAnchorsPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupanchorsprivate.html#q_func

    Returns
    -------

    Optional[QQuickPopupAnchors]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopupAnchors *QQuickPopupAnchorsPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickPopupAnchorsPrivate6q_funcEv',
    )
    from . import QQuickPopupAnchors
    return QQuickPopupAnchors._cuteAt(address)
