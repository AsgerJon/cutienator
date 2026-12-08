"""
QGles2SamplerDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2SamplerDescription to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGles2SamplerDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGles2SamplerDescription: a plain Python object
  standing in front of one C++ QGles2SamplerDescription.

  C++ hands a QGles2SamplerDescription around as a copy, so every C++
  QGles2SamplerDescription behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGles2SamplerDescription yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGles2SamplerDescription that Python can read are attributes, 4 in all:
  'glslLocation', 'combinedBinding', 'tbinding', 'sbinding'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2SamplerDescription::~QGles2SamplerDescription()': the
    destructor: Python removes its C++ QGles2SamplerDescription by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGles2SamplerDescription is created at the first use, not by
    'QGles2SamplerDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGles2SamplerDescription back gives a copy the ritual
    made for Python, in a new cute QGles2SamplerDescription.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2SamplerDescription'

  #  Qt's '~QGles2SamplerDescription()'. Naming it makes this a value class:
  #  Python owns every C++ QGles2SamplerDescription behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QGles2SamplerDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2SamplerDescription, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  glslLocation = Field()
  combinedBinding = Field()
  tbinding = Field()
  sbinding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glslLocation.GET
  def _getGlslLocation(self) -> int:
    """
    Reads Qt's data member 'int QGles2SamplerDescription::glslLocation'.
    """
    #  reads the data member int QGles2SamplerDescription::glslLocation
    return self.uglySide.call(
        'ritual_get_24QGles2SamplerDescription12glslLocation',
    )

  @combinedBinding.GET
  def _getCombinedBinding(self) -> int:
    """
    Reads Qt's data member 'int QGles2SamplerDescription::combinedBinding'.
    """
    #  reads the data member int QGles2SamplerDescription::combinedBinding
    return self.uglySide.call(
        'ritual_get_24QGles2SamplerDescription15combinedBinding',
    )

  @tbinding.GET
  def _getTbinding(self) -> int:
    """
    Reads Qt's data member 'int QGles2SamplerDescription::tbinding'.
    """
    #  reads the data member int QGles2SamplerDescription::tbinding
    return self.uglySide.call(
        'ritual_get_24QGles2SamplerDescription8tbinding',
    )

  @sbinding.GET
  def _getSbinding(self) -> int:
    """
    Reads Qt's data member 'int QGles2SamplerDescription::sbinding'.
    """
    #  reads the data member int QGles2SamplerDescription::sbinding
    return self.uglySide.call(
        'ritual_get_24QGles2SamplerDescription8sbinding',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @glslLocation.SET
  def _setGlslLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2SamplerDescription::glslLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glslLocation', value, int)
    #  writes the data member int QGles2SamplerDescription::glslLocation
    self.uglySide.call(
        'ritual_set_24QGles2SamplerDescription12glslLocation', value,
    )

  @combinedBinding.SET
  def _setCombinedBinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2SamplerDescription::combinedBinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('combinedBinding', value, int)
    #  writes the data member int QGles2SamplerDescription::combinedBinding
    self.uglySide.call(
        'ritual_set_24QGles2SamplerDescription15combinedBinding', value,
    )

  @tbinding.SET
  def _setTbinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2SamplerDescription::tbinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tbinding', value, int)
    #  writes the data member int QGles2SamplerDescription::tbinding
    self.uglySide.call(
        'ritual_set_24QGles2SamplerDescription8tbinding', value,
    )

  @sbinding.SET
  def _setSbinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2SamplerDescription::sbinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sbinding', value, int)
    #  writes the data member int QGles2SamplerDescription::sbinding
    self.uglySide.call(
        'ritual_set_24QGles2SamplerDescription8sbinding', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGles2SamplerDescription:
    """
    Gives a new QGles2SamplerDescription made by Qt's copy constructor: a C++
    QGles2SamplerDescription of its own, which Python owns, holding what this
    one holds.
    """
    return QGles2SamplerDescription(self)

  def __deepcopy__(self, memo: dict) -> QGles2SamplerDescription:
    """As '__copy__': C++ copies a QGles2SamplerDescription whole."""
    return QGles2SamplerDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGles2SamplerDescription::QGles2SamplerDescription()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2samplerdescription.html
    """
    #  QGles2SamplerDescription::QGles2SamplerDescription()
    self._noteCreation(QGles2SamplerDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGles2SamplerDescriptionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGles2SamplerDescription) -> None:
    """
    Notes what was given, for Qt's
    'QGles2SamplerDescription::QGles2SamplerDescription(const
    QGles2SamplerDescription &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2samplerdescription.html

    Parameters
    ----------

    other : QGles2SamplerDescription
      Passed on as a value: Qt reads the C++ QGles2SamplerDescription, which
      stays Python's own.
    """
    #  QGles2SamplerDescription::QGles2SamplerDescription(const
    #      QGles2SamplerDescription &other)
    self._noteCreation(QGles2SamplerDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGles2SamplerDescriptionC1ERKS_',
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
