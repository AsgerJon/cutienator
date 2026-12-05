"""
QImageScale::QImageScaleInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qimagescale_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QImageScale::QImageScaleInfo to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QImageScaleInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QImageScale::QImageScaleInfo: a plain Python object
  standing in front of one C++ QImageScale::QImageScaleInfo.

  C++ hands a QImageScale::QImageScaleInfo around as a copy, so every C++
  QImageScale::QImageScaleInfo behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QImageScale::QImageScaleInfo yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QImageScale::QImageScaleInfo that Python can read are attributes, 4 in all:
  'ypoints', 'xup_yup', 'sh', 'sw'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QImageScale::QImageScaleInfo::~QImageScaleInfo()': the destructor:
    Python removes its C++ QImageScale::QImageScaleInfo by it, and has no
    other use for it.
  - Qt's 'writes the data member const unsigned int **
    QImageScale::QImageScaleInfo::ypoints': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QImageScale::QImageScaleInfo is created at the first use, not by
    'QImageScale::QImageScaleInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QImageScale::QImageScaleInfo back gives a copy the
    ritual made for Python, in a new cute QImageScale::QImageScaleInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QImageScale::QImageScaleInfo'

  #  Qt's '~QImageScale::QImageScaleInfo()'. Naming it makes this a value
  #  class: Python owns every C++ QImageScale::QImageScaleInfo behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QImageScale15QImageScaleInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QImageScale::QImageScaleInfo, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  ypoints = Field()
  xup_yup = Field()
  sh = Field()
  sw = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ypoints.GET
  def _getYpoints(self) -> Optional[int]:
    """
    Reads Qt's data member 'const unsigned int **
    QImageScale::QImageScaleInfo::ypoints'.
    """
    #  reads the data member const unsigned int **
    #      QImageScale::QImageScaleInfo::ypoints
    return self.uglySide.call(
        'ritual_get_11QImageScale15QImageScaleInfo7ypoints',
    )

  @xup_yup.GET
  def _getXup_yup(self) -> int:
    """
    Reads Qt's data member 'int QImageScale::QImageScaleInfo::xup_yup'.
    """
    #  reads the data member int QImageScale::QImageScaleInfo::xup_yup
    return self.uglySide.call(
        'ritual_get_11QImageScale15QImageScaleInfo7xup_yup',
    )

  @sh.GET
  def _getSh(self) -> int:
    """
    Reads Qt's data member 'int QImageScale::QImageScaleInfo::sh'.
    """
    #  reads the data member int QImageScale::QImageScaleInfo::sh
    return self.uglySide.call('ritual_get_11QImageScale15QImageScaleInfo2sh')

  @sw.GET
  def _getSw(self) -> int:
    """
    Reads Qt's data member 'int QImageScale::QImageScaleInfo::sw'.
    """
    #  reads the data member int QImageScale::QImageScaleInfo::sw
    return self.uglySide.call('ritual_get_11QImageScale15QImageScaleInfo2sw')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @xup_yup.SET
  def _setXup_yup(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageScale::QImageScaleInfo::xup_yup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('xup_yup', value, int)
    #  writes the data member int QImageScale::QImageScaleInfo::xup_yup
    self.uglySide.call(
        'ritual_set_11QImageScale15QImageScaleInfo7xup_yup', value,
    )

  @sh.SET
  def _setSh(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageScale::QImageScaleInfo::sh'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sh', value, int)
    #  writes the data member int QImageScale::QImageScaleInfo::sh
    self.uglySide.call('ritual_set_11QImageScale15QImageScaleInfo2sh', value)

  @sw.SET
  def _setSw(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageScale::QImageScaleInfo::sw'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sw', value, int)
    #  writes the data member int QImageScale::QImageScaleInfo::sw
    self.uglySide.call('ritual_set_11QImageScale15QImageScaleInfo2sw', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QImageScaleInfo:
    """
    Gives a new QImageScale::QImageScaleInfo made by Qt's copy constructor: a
    C++ QImageScale::QImageScaleInfo of its own, which Python owns, holding
    what this one holds.
    """
    return QImageScaleInfo(self)

  def __deepcopy__(self, memo: dict) -> QImageScaleInfo:
    """As '__copy__': C++ copies a QImageScale::QImageScaleInfo whole."""
    return QImageScaleInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QImageScale::QImageScaleInfo::QImageScaleInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qimagescale-qimagescaleinfo.html#QImageScaleInfo
    """
    #  QImageScale::QImageScaleInfo::QImageScaleInfo()
    self._noteCreation(QImageScaleInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QImageScale15QImageScaleInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QImageScaleInfo) -> None:
    """
    Notes what was given, for Qt's
    'QImageScale::QImageScaleInfo::QImageScaleInfo(const
    QImageScale::QImageScaleInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qimagescale-qimagescaleinfo.html#QImageScaleInfo

    Parameters
    ----------

    other : QImageScaleInfo
      Passed on as a value: Qt reads the C++ QImageScale::QImageScaleInfo,
      which stays Python's own.
    """
    #  QImageScale::QImageScaleInfo::QImageScaleInfo(const
    #      QImageScale::QImageScaleInfo &other)
    self._noteCreation(QImageScaleInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QImageScale15QImageScaleInfoC1ERKS0_',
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
