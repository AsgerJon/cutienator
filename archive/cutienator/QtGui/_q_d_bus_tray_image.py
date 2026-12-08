"""
QDBusTrayImage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbustrayicon_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QDBusTrayImage to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QDBusTrayImage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusTrayImage: a plain Python object standing in
  front of one C++ QDBusTrayImage.

  C++ hands a QDBusTrayImage around as a copy, so every C++ QDBusTrayImage
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDBusTrayImage yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDBusTrayImage that Python
  can read are attributes, 2 in all: 'ico', 'dpr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusTrayImage::~QDBusTrayImage()': the destructor: Python removes
    its C++ QDBusTrayImage by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusTrayImage is created at the first use, not by
    'QDBusTrayImage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusTrayImage back gives a copy the ritual made for
    Python, in a new cute QDBusTrayImage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusTrayImage'

  #  Qt's '~QDBusTrayImage()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusTrayImage behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QDBusTrayImageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusTrayImage, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ico = Field()
  dpr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ico.GET
  def _getIco(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QDBusTrayImage::ico' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDBusTrayImage. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon QDBusTrayImage::ico
    address = self.uglySide.call('ritual_get_14QDBusTrayImage3ico')
    from . import QIcon
    return QIcon._cuteInside(address, self)

  @dpr.GET
  def _getDpr(self) -> float:
    """
    Reads Qt's data member 'qreal QDBusTrayImage::dpr'.
    """
    #  reads the data member qreal QDBusTrayImage::dpr
    return self.uglySide.call('ritual_get_14QDBusTrayImage3dpr')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ico.SET
  def _setIco(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QDBusTrayImage::ico'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('ico', value, QIcon)
    #  writes the data member QIcon QDBusTrayImage::ico
    self.uglySide.call(
        'ritual_set_14QDBusTrayImage3ico', self._valueOf(value),
    )

  @dpr.SET
  def _setDpr(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDBusTrayImage::dpr'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpr', value, int, float)
    #  writes the data member qreal QDBusTrayImage::dpr
    self.uglySide.call('ritual_set_14QDBusTrayImage3dpr', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusTrayImage:
    """
    Gives a new QDBusTrayImage made by Qt's copy constructor: a C++
    QDBusTrayImage of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusTrayImage(self)

  def __deepcopy__(self, memo: dict) -> QDBusTrayImage:
    """As '__copy__': C++ copies a QDBusTrayImage whole."""
    return QDBusTrayImage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusTrayImage::QDBusTrayImage()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayimage.html#QDBusTrayImage
    """
    #  QDBusTrayImage::QDBusTrayImage()
    self._noteCreation(QDBusTrayImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QDBusTrayImageC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusTrayImage) -> None:
    """
    Notes what was given, for Qt's 'QDBusTrayImage::QDBusTrayImage(const
    QDBusTrayImage &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayimage.html#QDBusTrayImage

    Parameters
    ----------

    other : QDBusTrayImage
      Passed on as a value: Qt reads the C++ QDBusTrayImage, which stays
      Python's own.
    """
    #  QDBusTrayImage::QDBusTrayImage(const QDBusTrayImage &other)
    self._noteCreation(QDBusTrayImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QDBusTrayImageC1ERKS_', self._valueOf(other),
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
