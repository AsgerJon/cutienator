"""
QGles2UniformDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2UniformDescription to be private: it declares the class in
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
from . import QShaderDescription


class QGles2UniformDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGles2UniformDescription: a plain Python object
  standing in front of one C++ QGles2UniformDescription.

  C++ hands a QGles2UniformDescription around as a copy, so every C++
  QGles2UniformDescription behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGles2UniformDescription yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGles2UniformDescription that Python can read are attributes, 6 in all:
  'type', 'glslLocation', 'binding', 'offset', 'size', 'arrayDim'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2UniformDescription::~QGles2UniformDescription()': the
    destructor: Python removes its C++ QGles2UniformDescription by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGles2UniformDescription is created at the first use, not by
    'QGles2UniformDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGles2UniformDescription back gives a copy the ritual
    made for Python, in a new cute QGles2UniformDescription.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2UniformDescription'

  #  Qt's '~QGles2UniformDescription()'. Naming it makes this a value class:
  #  Python owns every C++ QGles2UniformDescription behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QGles2UniformDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2UniformDescription, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  type = Field()
  glslLocation = Field()
  binding = Field()
  offset = Field()
  size = Field()
  arrayDim = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QShaderDescription.VariableType:
    """
    Reads Qt's data member 'QShaderDescription::VariableType
    QGles2UniformDescription::type'.
    """
    #  reads the data member QShaderDescription::VariableType
    #      QGles2UniformDescription::type
    return QShaderDescription.VariableType(self.uglySide.call(
        'ritual_get_24QGles2UniformDescription4type',
    ))

  @glslLocation.GET
  def _getGlslLocation(self) -> int:
    """
    Reads Qt's data member 'int QGles2UniformDescription::glslLocation'.
    """
    #  reads the data member int QGles2UniformDescription::glslLocation
    return self.uglySide.call(
        'ritual_get_24QGles2UniformDescription12glslLocation',
    )

  @binding.GET
  def _getBinding(self) -> int:
    """
    Reads Qt's data member 'int QGles2UniformDescription::binding'.
    """
    #  reads the data member int QGles2UniformDescription::binding
    return self.uglySide.call(
        'ritual_get_24QGles2UniformDescription7binding',
    )

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QGles2UniformDescription::offset'.
    """
    #  reads the data member quint32 QGles2UniformDescription::offset
    return self.uglySide.call('ritual_get_24QGles2UniformDescription6offset')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'quint32 QGles2UniformDescription::size'.
    """
    #  reads the data member quint32 QGles2UniformDescription::size
    return self.uglySide.call('ritual_get_24QGles2UniformDescription4size')

  @arrayDim.GET
  def _getArrayDim(self) -> int:
    """
    Reads Qt's data member 'int QGles2UniformDescription::arrayDim'.
    """
    #  reads the data member int QGles2UniformDescription::arrayDim
    return self.uglySide.call(
        'ritual_get_24QGles2UniformDescription8arrayDim',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QShaderDescription.VariableType) -> None:
    """
    Writes Qt's data member 'QShaderDescription::VariableType
    QGles2UniformDescription::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QShaderDescription.VariableType):
      raise TypeException('type', value, QShaderDescription.VariableType)
    #  writes the data member QShaderDescription::VariableType
    #      QGles2UniformDescription::type
    self.uglySide.call(
        'ritual_set_24QGles2UniformDescription4type', value.value,
    )

  @glslLocation.SET
  def _setGlslLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2UniformDescription::glslLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glslLocation', value, int)
    #  writes the data member int QGles2UniformDescription::glslLocation
    self.uglySide.call(
        'ritual_set_24QGles2UniformDescription12glslLocation', value,
    )

  @binding.SET
  def _setBinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2UniformDescription::binding'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('binding', value, int)
    #  writes the data member int QGles2UniformDescription::binding
    self.uglySide.call(
        'ritual_set_24QGles2UniformDescription7binding', value,
    )

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGles2UniformDescription::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint32 QGles2UniformDescription::offset
    self.uglySide.call('ritual_set_24QGles2UniformDescription6offset', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGles2UniformDescription::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member quint32 QGles2UniformDescription::size
    self.uglySide.call('ritual_set_24QGles2UniformDescription4size', value)

  @arrayDim.SET
  def _setArrayDim(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2UniformDescription::arrayDim'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('arrayDim', value, int)
    #  writes the data member int QGles2UniformDescription::arrayDim
    self.uglySide.call(
        'ritual_set_24QGles2UniformDescription8arrayDim', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGles2UniformDescription:
    """
    Gives a new QGles2UniformDescription made by Qt's copy constructor: a C++
    QGles2UniformDescription of its own, which Python owns, holding what this
    one holds.
    """
    return QGles2UniformDescription(self)

  def __deepcopy__(self, memo: dict) -> QGles2UniformDescription:
    """As '__copy__': C++ copies a QGles2UniformDescription whole."""
    return QGles2UniformDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGles2UniformDescription::QGles2UniformDescription()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2uniformdescription.html
    """
    #  QGles2UniformDescription::QGles2UniformDescription()
    self._noteCreation(QGles2UniformDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGles2UniformDescriptionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGles2UniformDescription) -> None:
    """
    Notes what was given, for Qt's
    'QGles2UniformDescription::QGles2UniformDescription(const
    QGles2UniformDescription &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2uniformdescription.html

    Parameters
    ----------

    other : QGles2UniformDescription
      Passed on as a value: Qt reads the C++ QGles2UniformDescription, which
      stays Python's own.
    """
    #  QGles2UniformDescription::QGles2UniformDescription(const
    #      QGles2UniformDescription &other)
    self._noteCreation(QGles2UniformDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGles2UniformDescriptionC1ERKS_',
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
