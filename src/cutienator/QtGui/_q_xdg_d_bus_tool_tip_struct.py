"""
QXdgDBusToolTipStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbustraytypes_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QXdgDBusToolTipStruct to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QXdgDBusToolTipStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXdgDBusToolTipStruct: a plain Python object standing
  in front of one C++ QXdgDBusToolTipStruct.

  C++ hands a QXdgDBusToolTipStruct around as a copy, so every C++
  QXdgDBusToolTipStruct behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QXdgDBusToolTipStruct yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QXdgDBusToolTipStruct
  that Python can read are attributes, 4 in all: 'icon', 'image', 'title',
  'subTitle'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXdgDBusToolTipStruct::~QXdgDBusToolTipStruct()': the destructor:
    Python removes its C++ QXdgDBusToolTipStruct by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QXdgDBusToolTipStruct is created at the first use, not by
    'QXdgDBusToolTipStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXdgDBusToolTipStruct back gives a copy the ritual
    made for Python, in a new cute QXdgDBusToolTipStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXdgDBusToolTipStruct'

  #  Qt's '~QXdgDBusToolTipStruct()'. Naming it makes this a value class:
  #  Python owns every C++ QXdgDBusToolTipStruct behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QXdgDBusToolTipStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXdgDBusToolTipStruct, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  icon = Field()
  image = Field()
  title = Field()
  subTitle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @icon.GET
  def _getIcon(self) -> str:
    """
    Reads Qt's data member 'QString QXdgDBusToolTipStruct::icon'.
    """
    #  reads the data member QString QXdgDBusToolTipStruct::icon
    return self.uglySide.call('ritual_get_21QXdgDBusToolTipStruct4icon')

  @image.GET
  def _getImage(self) -> QList[QXdgDBusImageStruct]:
    """
    Reads Qt's data member 'QXdgDBusImageVector QXdgDBusToolTipStruct::image'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QXdgDBusToolTipStruct. It keeps this object alive
    while it is held.
    """
    #  reads the data member QXdgDBusImageVector QXdgDBusToolTipStruct::image
    address = self.uglySide.call('ritual_get_21QXdgDBusToolTipStruct5image')
    from . import QXdgDBusImageStruct
    return QList[QXdgDBusImageStruct]._cuteInside(address, self)

  @title.GET
  def _getTitle(self) -> str:
    """
    Reads Qt's data member 'QString QXdgDBusToolTipStruct::title'.
    """
    #  reads the data member QString QXdgDBusToolTipStruct::title
    return self.uglySide.call('ritual_get_21QXdgDBusToolTipStruct5title')

  @subTitle.GET
  def _getSubTitle(self) -> str:
    """
    Reads Qt's data member 'QString QXdgDBusToolTipStruct::subTitle'.
    """
    #  reads the data member QString QXdgDBusToolTipStruct::subTitle
    return self.uglySide.call('ritual_get_21QXdgDBusToolTipStruct8subTitle')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @icon.SET
  def _setIcon(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXdgDBusToolTipStruct::icon'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('icon', value, str)
    #  writes the data member QString QXdgDBusToolTipStruct::icon
    self.uglySide.call('ritual_set_21QXdgDBusToolTipStruct4icon', value)

  @image.SET
  def _setImage(self, value: QList[QXdgDBusImageStruct]) -> None:
    """
    Writes Qt's data member 'QXdgDBusImageVector
    QXdgDBusToolTipStruct::image'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QXdgDBusImageStruct
    if isinstance(value, (list, tuple)):
      value = QList[QXdgDBusImageStruct](value)
    if not isinstance(value, QList[QXdgDBusImageStruct]):
      raise TypeException('image', value, QList[QXdgDBusImageStruct])
    #  writes the data member QXdgDBusImageVector
    #      QXdgDBusToolTipStruct::image
    self.uglySide.call(
        'ritual_set_21QXdgDBusToolTipStruct5image', self._valueOf(value),
    )

  @title.SET
  def _setTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXdgDBusToolTipStruct::title'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('title', value, str)
    #  writes the data member QString QXdgDBusToolTipStruct::title
    self.uglySide.call('ritual_set_21QXdgDBusToolTipStruct5title', value)

  @subTitle.SET
  def _setSubTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXdgDBusToolTipStruct::subTitle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('subTitle', value, str)
    #  writes the data member QString QXdgDBusToolTipStruct::subTitle
    self.uglySide.call('ritual_set_21QXdgDBusToolTipStruct8subTitle', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QXdgDBusToolTipStruct:
    """
    Gives a new QXdgDBusToolTipStruct made by Qt's copy constructor: a C++
    QXdgDBusToolTipStruct of its own, which Python owns, holding what this
    one holds.
    """
    return QXdgDBusToolTipStruct(self)

  def __deepcopy__(self, memo: dict) -> QXdgDBusToolTipStruct:
    """As '__copy__': C++ copies a QXdgDBusToolTipStruct whole."""
    return QXdgDBusToolTipStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QXdgDBusToolTipStruct::QXdgDBusToolTipStruct()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxdgdbustooltipstruct.html#QXdgDBusToolTipStruct
    """
    #  QXdgDBusToolTipStruct::QXdgDBusToolTipStruct()
    self._noteCreation(QXdgDBusToolTipStruct, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QXdgDBusToolTipStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QXdgDBusToolTipStruct) -> None:
    """
    Notes what was given, for Qt's
    'QXdgDBusToolTipStruct::QXdgDBusToolTipStruct(const QXdgDBusToolTipStruct
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxdgdbustooltipstruct.html#QXdgDBusToolTipStruct

    Parameters
    ----------

    other : QXdgDBusToolTipStruct
      Passed on as a value: Qt reads the C++ QXdgDBusToolTipStruct, which
      stays Python's own.
    """
    #  QXdgDBusToolTipStruct::QXdgDBusToolTipStruct(const
    #      QXdgDBusToolTipStruct &other)
    self._noteCreation(QXdgDBusToolTipStruct, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QXdgDBusToolTipStructC1ERKS_',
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
