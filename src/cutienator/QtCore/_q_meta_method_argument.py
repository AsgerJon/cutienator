"""
QMetaMethodArgument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaMethodArgument(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaMethodArgument: a plain Python object standing
  in front of one C++ QMetaMethodArgument.

  C++ hands a QMetaMethodArgument around as a copy, so every C++
  QMetaMethodArgument behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QMetaMethodArgument yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QMetaMethodArgument that
  Python can read are attributes, 3 in all: 'metaType', 'name', 'data'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaMethodArgument::~QMetaMethodArgument()': the destructor:
    Python removes its C++ QMetaMethodArgument by it, and has no other use
    for it.
  - Qt's 'writes the data member const void * QMetaMethodArgument::data': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QMetaMethodArgument is created at the first use, not by
    'QMetaMethodArgument(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaMethodArgument back gives a copy the ritual made
    for Python, in a new cute QMetaMethodArgument.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaMethodArgument'

  #  Qt's '~QMetaMethodArgument()'. Naming it makes this a value class:
  #  Python owns every C++ QMetaMethodArgument behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QMetaMethodArgumentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaMethodArgument, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  metaType = Field()
  name = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaType.GET
  def _getMetaType(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QMetaMethodArgument::metaType'.
    """
    #  reads the data member const QtPrivate::QMetaTypeInterface *
    #      QMetaMethodArgument::metaType
    address = self.uglySide.call('ritual_get_19QMetaMethodArgument8metaType')
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  @name.GET
  def _getName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QMetaMethodArgument::name'.
    """
    #  reads the data member const char * QMetaMethodArgument::name
    chars = self.uglySide.call('ritual_get_19QMetaMethodArgument4name')
    return None if not chars else ctypes.string_at(chars).decode()

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QMetaMethodArgument::data'.
    """
    #  reads the data member const void * QMetaMethodArgument::data
    return self.uglySide.call('ritual_get_19QMetaMethodArgument4data')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaType.SET
  def _setMetaType(self, value: QtPrivate.QMetaTypeInterface) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QMetaMethodArgument::metaType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QMetaTypeInterface, NoneType)):
      raise TypeException(
          'metaType', value, QtPrivate.QMetaTypeInterface, NoneType)
    #  writes the data member const QtPrivate::QMetaTypeInterface *
    #      QMetaMethodArgument::metaType
    self.uglySide.call(
        'ritual_set_19QMetaMethodArgument8metaType', self._addressOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QMetaMethodArgument::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member const char * QMetaMethodArgument::name
    self.uglySide.call(
        'ritual_set_19QMetaMethodArgument4name', self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaMethodArgument:
    """
    Gives a new QMetaMethodArgument made by Qt's copy constructor: a C++
    QMetaMethodArgument of its own, which Python owns, holding what this one
    holds.
    """
    return QMetaMethodArgument(self)

  def __deepcopy__(self, memo: dict) -> QMetaMethodArgument:
    """As '__copy__': C++ copies a QMetaMethodArgument whole."""
    return QMetaMethodArgument(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMetaMethodArgument::QMetaMethodArgument()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetamethodargument.html#QMetaMethodArgument
    """
    #  QMetaMethodArgument::QMetaMethodArgument()
    self._noteCreation(QMetaMethodArgument, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QMetaMethodArgumentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaMethodArgument) -> None:
    """
    Notes what was given, for Qt's
    'QMetaMethodArgument::QMetaMethodArgument(const QMetaMethodArgument
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetamethodargument.html#QMetaMethodArgument

    Parameters
    ----------

    other : QMetaMethodArgument
      Passed on as a value: Qt reads the C++ QMetaMethodArgument, which stays
      Python's own.
    """
    #  QMetaMethodArgument::QMetaMethodArgument(const QMetaMethodArgument
    #      &other)
    self._noteCreation(QMetaMethodArgument, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QMetaMethodArgumentC1ERKS_',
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
