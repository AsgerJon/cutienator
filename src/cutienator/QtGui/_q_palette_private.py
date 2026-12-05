"""
QPalettePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpalette_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPalettePrivate to be private: it declares the class in a header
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
from ..QtCore import QSharedData
from . import QPalette


class QPalettePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPalettePrivate: a plain Python object standing in
  front of one C++ QPalettePrivate.

  C++ hands a QPalettePrivate around as a copy, so every C++ QPalettePrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPalettePrivate that has a ritual and that Python
  can call so far, 2 names in all: 'colorRoleOffset', 'bitPosition'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPalettePrivate that Python can read are attributes, 3 in all: 'ref',
  'resolveMask', 'detach_no'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPalettePrivate::QPalettePrivate(const
    QExplicitlySharedDataPointer<Data> &data)': names
    'QExplicitlySharedDataPointer<QPalettePrivate::Data>', which has no cute
    class yet.
  - Qt's 'QPalettePrivate::~QPalettePrivate()': the destructor: Python
    removes its C++ QPalettePrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPalettePrivate is created at the first use, not by
    'QPalettePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPalettePrivate back gives a copy the ritual made for
    Python, in a new cute QPalettePrivate.
  """

  #  The classes Qt writes inside QPalettePrivate, each a class in here as in
  #  C++.

  class Data(QSharedData):
    """
    The cute side of Qt's QPalettePrivate::Data: a plain Python object
    standing in front of one C++ QPalettePrivate::Data.

    It is built on the cute 'QSharedData', as Qt's QPalettePrivate::Data is
    built on Qt's QSharedData, and has everything that class has.

    C++ hands a QPalettePrivate::Data around as a copy, so every C++
    QPalettePrivate::Data behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QPalettePrivate::Data yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QPalettePrivate::Data that Python can read are attributes, 1 in all:
    'ser_no'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPalettePrivate::Data::~Data()': the destructor: Python removes
      its C++ QPalettePrivate::Data by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QPalettePrivate::Data is created at the first use, not by
      'QPalettePrivate::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPalettePrivate::Data back gives a copy the ritual
      made for Python, in a new cute QPalettePrivate::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPalettePrivate::Data'

    #  Qt's '~QPalettePrivate::Data()'. Naming it makes this a value class:
    #  Python owns every C++ QPalettePrivate::Data behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QPalettePrivate4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPalettePrivate::Data, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    ser_no = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ser_no.GET
    def _getSer_no(self) -> int:
      """
      Reads Qt's data member 'int QPalettePrivate::Data::ser_no'.
      """
      #  reads the data member const int QPalettePrivate::Data::ser_no
      return self.uglySide.call('ritual_get_15QPalettePrivate4Data6ser_no')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new QPalettePrivate::Data made by Qt's copy constructor: a C++
      QPalettePrivate::Data of its own, which Python owns, holding what this
      one holds.
      """
      return QPalettePrivate.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QPalettePrivate::Data whole."""
      return QPalettePrivate.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QPalettePrivate.Data) -> None:
      """
      Notes what was given, for Qt's 'QPalettePrivate::Data::Data(const Data
      &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qpaletteprivate-data.html#Data

      Parameters
      ----------

      other : QPalettePrivate.Data
        Passed on as a value: Qt reads the C++ QPalettePrivate::Data, which
        stays Python's own.
      """
      #  QPalettePrivate::Data::Data(const Data &other)
      self._noteCreation(QPalettePrivate.Data, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN15QPalettePrivate4DataC1ERKS0_',
          self._valueOf(other),
      ))

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QPalettePrivate::Data::Data()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qpaletteprivate-data.html#Data
      """
      #  QPalettePrivate::Data::Data()
      self._noteCreation(QPalettePrivate.Data, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN15QPalettePrivate4DataC1Ev',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPalette.ColorGroup)
  def colorRoleOffset(colorGroup: QPalette.ColorGroup) -> int:
    """
    Calls Qt's 'QPalette::ResolveMask
    QPalettePrivate::colorRoleOffset(QPalette::ColorGroup colorGroup)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaletteprivate.html#colorRoleOffset

    Parameters
    ----------

    colorGroup : QPalette.ColorGroup
      Passed on as its number.
    """
    #  QPalette::ResolveMask
    #      QPalettePrivate::colorRoleOffset(QPalette::ColorGroup colorGroup)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QPalettePrivate15colorRoleOffsetEN8QPalette10ColorGroup'
        'E',
        colorGroup.value,
    )

  @staticmethod
  @overload(QPalette.ColorGroup, QPalette.ColorRole)
  def bitPosition(
      colorGroup: QPalette.ColorGroup,
      colorRole: QPalette.ColorRole,
  ) -> int:
    """
    Calls Qt's 'QPalette::ResolveMask
    QPalettePrivate::bitPosition(QPalette::ColorGroup colorGroup,
    QPalette::ColorRole colorRole)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaletteprivate.html#bitPosition

    Parameters
    ----------

    colorGroup : QPalette.ColorGroup
      Passed on as its number.

    colorRole : QPalette.ColorRole
      Passed on as its number.
    """
    #  QPalette::ResolveMask
    #      QPalettePrivate::bitPosition(QPalette::ColorGroup colorGroup,
    #      QPalette::ColorRole colorRole)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QPalettePrivate11bitPositionEN8QPalette10ColorGroupENS0'
        '_9ColorRoleE',
        colorGroup.value, colorRole.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPalettePrivate'

  #  Qt's '~QPalettePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPalettePrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QPalettePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPalettePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ref = Field()
  resolveMask = Field()
  detach_no = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QPalettePrivate::ref' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPalettePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAtomicInt QPalettePrivate::ref
    address = self.uglySide.call('ritual_get_15QPalettePrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @resolveMask.GET
  def _getResolveMask(self) -> int:
    """
    Reads Qt's data member 'QPalette::ResolveMask
    QPalettePrivate::resolveMask'.
    """
    #  reads the data member QPalette::ResolveMask
    #      QPalettePrivate::resolveMask
    return self.uglySide.call('ritual_get_15QPalettePrivate11resolveMask')

  @detach_no.GET
  def _getDetach_no(self) -> int:
    """
    Reads Qt's data member 'int QPalettePrivate::detach_no'.
    """
    #  reads the data member int QPalettePrivate::detach_no
    return self.uglySide.call('ritual_get_15QPalettePrivate9detach_no')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QPalettePrivate::ref'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QPalettePrivate::ref
    self.uglySide.call(
        'ritual_set_15QPalettePrivate3ref', self._valueOf(value),
    )

  @resolveMask.SET
  def _setResolveMask(self, value: int) -> None:
    """
    Writes Qt's data member 'QPalette::ResolveMask
    QPalettePrivate::resolveMask'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resolveMask', value, int)
    #  writes the data member QPalette::ResolveMask
    #      QPalettePrivate::resolveMask
    self.uglySide.call('ritual_set_15QPalettePrivate11resolveMask', value)

  @detach_no.SET
  def _setDetach_no(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPalettePrivate::detach_no'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('detach_no', value, int)
    #  writes the data member int QPalettePrivate::detach_no
    self.uglySide.call('ritual_set_15QPalettePrivate9detach_no', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPalettePrivate:
    """
    Gives a new QPalettePrivate made by Qt's copy constructor: a C++
    QPalettePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPalettePrivate(self)

  def __deepcopy__(self, memo: dict) -> QPalettePrivate:
    """As '__copy__': C++ copies a QPalettePrivate whole."""
    return QPalettePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPalettePrivate::QPalettePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaletteprivate.html#QPalettePrivate
    """
    #  QPalettePrivate::QPalettePrivate()
    self._noteCreation(QPalettePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QPalettePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPalettePrivate) -> None:
    """
    Notes what was given, for Qt's 'QPalettePrivate::QPalettePrivate(const
    QPalettePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaletteprivate.html#QPalettePrivate

    Parameters
    ----------

    other : QPalettePrivate
      Passed on as a value: Qt reads the C++ QPalettePrivate, which stays
      Python's own.
    """
    #  QPalettePrivate::QPalettePrivate(const QPalettePrivate &other)
    self._noteCreation(QPalettePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QPalettePrivateC1ERKS_', self._valueOf(other),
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
