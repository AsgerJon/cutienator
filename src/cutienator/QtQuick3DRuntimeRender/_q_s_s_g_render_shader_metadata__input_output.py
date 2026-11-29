"""
QSSGRenderShaderMetadata::InputOutput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderShaderMetadata::InputOutput to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class InputOutput(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderShaderMetadata::InputOutput: a plain Python
  object standing in front of one C++ QSSGRenderShaderMetadata::InputOutput.

  C++ hands a QSSGRenderShaderMetadata::InputOutput around as a copy, so
  every C++ QSSGRenderShaderMetadata::InputOutput behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRenderShaderMetadata::InputOutput yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRenderShaderMetadata::InputOutput that Python can read are attributes,
  3 in all: 'type', 'name', 'flat'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderGeneratorStage
    QSSGRenderShaderMetadata::InputOutput::stageFromString(const QString
    &stage)': gives the enum 'QSSGShaderGeneratorStage', whose class cannot
    be named here.
  - Qt's 'QSSGRenderShaderMetadata::InputOutput::~InputOutput()': the
    destructor: Python removes its C++ QSSGRenderShaderMetadata::InputOutput
    by it, and has no other use for it.
  - Qt's 'reads the data member QSSGShaderGeneratorStage
    QSSGRenderShaderMetadata::InputOutput::stage': gives the enum
    'QSSGShaderGeneratorStage', whose class cannot be named here.

  What to expect
  --------------

  - The C++ QSSGRenderShaderMetadata::InputOutput is created at the first
    use, not by 'QSSGRenderShaderMetadata::InputOutput(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderShaderMetadata::InputOutput back gives a
    copy the ritual made for Python, in a new cute
    QSSGRenderShaderMetadata::InputOutput.
  - Each name of Qt's QSSGRenderShaderMetadata::InputOutput that has no cute
    function yet, 'stageFromString', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderShaderMetadata::InputOutput'

  #  Qt's '~QSSGRenderShaderMetadata::InputOutput()'. Naming it makes this a
  #  value class: Python owns every C++ QSSGRenderShaderMetadata::InputOutput
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSSGRenderShaderMetadata11InputOutputD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderShaderMetadata::InputOutput, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  type = Field()
  name = Field()
  flat = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::InputOutput::type' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::InputOutput. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderShaderMetadata::InputOutput::type
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata11InputOutput4type',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::InputOutput::name' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::InputOutput. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderShaderMetadata::InputOutput::name
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata11InputOutput4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @flat.GET
  def _getFlat(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderShaderMetadata::InputOutput::flat'.
    """
    #  reads the data member bool QSSGRenderShaderMetadata::InputOutput::flat
    return self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata11InputOutput4flat',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::InputOutput::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('type', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderShaderMetadata::InputOutput::type
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata11InputOutput4type',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::InputOutput::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderShaderMetadata::InputOutput::name
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata11InputOutput4name',
        self._valueOf(value),
    )

  @flat.SET
  def _setFlat(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderShaderMetadata::InputOutput::flat'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flat', value, bool)
    #  writes the data member bool
    #      QSSGRenderShaderMetadata::InputOutput::flat
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata11InputOutput4flat', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InputOutput:
    """
    Gives a new QSSGRenderShaderMetadata::InputOutput made by Qt's copy
    constructor: a C++ QSSGRenderShaderMetadata::InputOutput of its own,
    which Python owns, holding what this one holds.
    """
    return InputOutput(self)

  def __deepcopy__(self, memo: dict) -> InputOutput:
    """As '__copy__': C++ copies a QSSGRenderShaderMetadata::InputOutput whole."""
    return InputOutput(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::InputOutput::InputOutput()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-inputoutput.html
    """
    #  QSSGRenderShaderMetadata::InputOutput::InputOutput()
    self._noteCreation(InputOutput, lambda: Rituals.call(
        'ritual_ZN24QSSGRenderShaderMetadata11InputOutputC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: InputOutput) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::InputOutput::InputOutput(const
    QSSGRenderShaderMetadata::InputOutput &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-inputoutput.html

    Parameters
    ----------

    other : InputOutput
      Passed on as a value: Qt reads the C++
      QSSGRenderShaderMetadata::InputOutput, which stays Python's own.
    """
    #  QSSGRenderShaderMetadata::InputOutput::InputOutput(const
    #      QSSGRenderShaderMetadata::InputOutput &other)
    self._noteCreation(InputOutput, lambda: Rituals.call(
        'ritual_ZN24QSSGRenderShaderMetadata11InputOutputC1ERKS0_',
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

  @staticmethod
  def stageFromString(*__, **_) -> Never:
    """
    Qt's 'QSSGShaderGeneratorStage
    QSSGRenderShaderMetadata::InputOutput::stageFromString(const QString
    &stage)': gives the enum 'QSSGShaderGeneratorStage', whose class cannot
    be named here.
    """
    raise NotImplementedError(
        "'QSSGRenderShaderMetadata.InputOutput.stageFromString' has no cute "
        "function yet. Qt's 'QSSGShaderGeneratorStage "
        "QSSGRenderShaderMetadata::InputOutput::stageFromString(const "
        "QString &stage)': gives the enum 'QSSGShaderGeneratorStage', whose "
        "class cannot be named here.")
