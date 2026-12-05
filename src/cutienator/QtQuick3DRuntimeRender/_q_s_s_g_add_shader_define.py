"""
QSSGAddShaderDefine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGAddShaderDefine to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDebug = WAIT['QDebug']


class QSSGAddShaderDefine(QSSGCommand):
  """
  The cute side of Qt's QSSGAddShaderDefine: a plain Python object standing
  in front of one C++ QSSGAddShaderDefine.

  It is built on the cute 'QSSGCommand', as Qt's QSSGAddShaderDefine is built
  on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGAddShaderDefine around as a copy, so every C++
  QSSGAddShaderDefine behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGAddShaderDefine that has a ritual and that
  Python can call so far, 1 name in all: 'addDebug'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGAddShaderDefine that Python can read are attributes, 2 in all:
  'm_name', 'm_value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGAddShaderDefine::~QSSGAddShaderDefine()': the destructor:
    Python removes its C++ QSSGAddShaderDefine by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGAddShaderDefine is created at the first use, not by
    'QSSGAddShaderDefine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGAddShaderDefine back gives a copy the ritual made
    for Python, in a new cute QSSGAddShaderDefine.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGAddShaderDefine'

  #  What C++ makes a QSSGAddShaderDefine of, unasked, where a
  #  QSSGAddShaderDefine is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSSGAddShaderDefine is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QSSGAddShaderDefine()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGAddShaderDefine behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGAddShaderDefineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGAddShaderDefine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGAddShaderDefine::m_name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGAddShaderDefine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QSSGAddShaderDefine::m_name
    address = self.uglySide.call('ritual_get_19QSSGAddShaderDefine6m_name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_value.GET
  def _getM_value(self) -> int:
    """
    Reads Qt's data member 'int QSSGAddShaderDefine::m_value'.
    """
    #  reads the data member int QSSGAddShaderDefine::m_value
    return self.uglySide.call('ritual_get_19QSSGAddShaderDefine7m_value')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGAddShaderDefine::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_name', value, QByteArray)
    #  writes the data member QByteArray QSSGAddShaderDefine::m_name
    self.uglySide.call(
        'ritual_set_19QSSGAddShaderDefine6m_name', self._valueOf(value),
    )

  @m_value.SET
  def _setM_value(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGAddShaderDefine::m_value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_value', value, int)
    #  writes the data member int QSSGAddShaderDefine::m_value
    self.uglySide.call('ritual_set_19QSSGAddShaderDefine7m_value', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGAddShaderDefine:
    """
    Gives a new QSSGAddShaderDefine made by Qt's copy constructor: a C++
    QSSGAddShaderDefine of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGAddShaderDefine(self)

  def __deepcopy__(self, memo: dict) -> QSSGAddShaderDefine:
    """As '__copy__': C++ copies a QSSGAddShaderDefine whole."""
    return QSSGAddShaderDefine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAddShaderDefine::QSSGAddShaderDefine()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgaddshaderdefine.html#QSSGAddShaderDefine
    """
    #  QSSGAddShaderDefine::QSSGAddShaderDefine()
    self._noteCreation(QSSGAddShaderDefine, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGAddShaderDefineC1Ev',
    ))

  @overload(QByteArray)
  @overload(QByteArray, int)
  def __init__(self, name: QByteArray, value: int = 0) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAddShaderDefine::QSSGAddShaderDefine(const QByteArray &name, int
    value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgaddshaderdefine.html#QSSGAddShaderDefine

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QSSGAddShaderDefine::QSSGAddShaderDefine(const QByteArray &name, int
    #      value)
    self._noteCreation(QSSGAddShaderDefine, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGAddShaderDefineC1ERK10QByteArrayi',
        self._valueOf(name), value,
    ))

  @overload(THIS)
  def __init__(self, other: QSSGAddShaderDefine) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAddShaderDefine::QSSGAddShaderDefine(const QSSGAddShaderDefine
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgaddshaderdefine.html#QSSGAddShaderDefine

    Parameters
    ----------

    other : QSSGAddShaderDefine
      Passed on as a value: Qt reads the C++ QSSGAddShaderDefine, which stays
      Python's own.
    """
    #  QSSGAddShaderDefine::QSSGAddShaderDefine(const QSSGAddShaderDefine
    #      &other)
    self._noteCreation(QSSGAddShaderDefine, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGAddShaderDefineC1ERKS_',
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGAddShaderDefine::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgaddshaderdefine.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGAddShaderDefine::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK19QSSGAddShaderDefine8addDebugER6QDebug',
        self._addressOf(stream),
    )
