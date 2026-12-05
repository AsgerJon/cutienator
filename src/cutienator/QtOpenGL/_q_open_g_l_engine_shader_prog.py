"""
QOpenGLEngineShaderProg binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglengineshadermanager_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QOpenGLEngineShaderProg to be private: it declares the class in a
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
from . import QOpenGLEngineSharedShaders

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLEngineShaderProg(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLEngineShaderProg: a plain Python object
  standing in front of one C++ QOpenGLEngineShaderProg.

  C++ hands a QOpenGLEngineShaderProg around as a copy, so every C++
  QOpenGLEngineShaderProg behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLEngineShaderProg that has a ritual and that
  Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLEngineShaderProg that Python can read are attributes, 12 in all:
  'mainVertexShader', 'positionVertexShader', 'mainFragShader',
  'srcPixelFragShader', 'maskFragShader', 'compositionFragShader',
  'customStageSource', 'program', 'uniformLocations', 'useTextureCoords',
  'useOpacityAttribute', 'usePmvMatrixAttribute'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLEngineShaderProg::~QOpenGLEngineShaderProg()': the
    destructor: Python removes its C++ QOpenGLEngineShaderProg by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLEngineShaderProg is created at the first use, not by
    'QOpenGLEngineShaderProg(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLEngineShaderProg back gives a copy the ritual
    made for Python, in a new cute QOpenGLEngineShaderProg.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLEngineShaderProg'

  #  Qt's '~QOpenGLEngineShaderProg()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLEngineShaderProg behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QOpenGLEngineShaderProgD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLEngineShaderProg, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mainVertexShader = Field()
  positionVertexShader = Field()
  mainFragShader = Field()
  srcPixelFragShader = Field()
  maskFragShader = Field()
  compositionFragShader = Field()
  customStageSource = Field()
  program = Field()
  uniformLocations = Field()
  useTextureCoords = Field()
  useOpacityAttribute = Field()
  usePmvMatrixAttribute = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mainVertexShader.GET
  def _getMainVertexShader(self) -> QOpenGLEngineSharedShaders.SnippetName:
    """
    Reads Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::mainVertexShader'.
    """
    #  reads the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::mainVertexShader
    return QOpenGLEngineSharedShaders.SnippetName(self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg16mainVertexShader',
    ))

  @positionVertexShader.GET
  def _getPositionVertexShader(
      self,
  ) -> QOpenGLEngineSharedShaders.SnippetName:
    """
    Reads Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::positionVertexShader'.
    """
    #  reads the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::positionVertexShader
    return QOpenGLEngineSharedShaders.SnippetName(self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg20positionVertexShader',
    ))

  @mainFragShader.GET
  def _getMainFragShader(self) -> QOpenGLEngineSharedShaders.SnippetName:
    """
    Reads Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::mainFragShader'.
    """
    #  reads the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::mainFragShader
    return QOpenGLEngineSharedShaders.SnippetName(self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg14mainFragShader',
    ))

  @srcPixelFragShader.GET
  def _getSrcPixelFragShader(self) -> QOpenGLEngineSharedShaders.SnippetName:
    """
    Reads Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::srcPixelFragShader'.
    """
    #  reads the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::srcPixelFragShader
    return QOpenGLEngineSharedShaders.SnippetName(self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg18srcPixelFragShader',
    ))

  @maskFragShader.GET
  def _getMaskFragShader(self) -> QOpenGLEngineSharedShaders.SnippetName:
    """
    Reads Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::maskFragShader'.
    """
    #  reads the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::maskFragShader
    return QOpenGLEngineSharedShaders.SnippetName(self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg14maskFragShader',
    ))

  @compositionFragShader.GET
  def _getCompositionFragShader(
      self,
  ) -> QOpenGLEngineSharedShaders.SnippetName:
    """
    Reads Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::compositionFragShader'.
    """
    #  reads the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::compositionFragShader
    return QOpenGLEngineSharedShaders.SnippetName(self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg21compositionFragShader',
    ))

  @customStageSource.GET
  def _getCustomStageSource(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QOpenGLEngineShaderProg::customStageSource' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGLEngineShaderProg. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QOpenGLEngineShaderProg::customStageSource
    address = self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg17customStageSource',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @program.GET
  def _getProgram(self) -> Optional[QOpenGLShaderProgram]:
    """
    Reads Qt's data member 'QOpenGLShaderProgram *
    QOpenGLEngineShaderProg::program'.
    """
    #  reads the data member QOpenGLShaderProgram *
    #      QOpenGLEngineShaderProg::program
    address = self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg7program',
    )
    from . import QOpenGLShaderProgram
    return QOpenGLShaderProgram._cuteAt(address)

  @uniformLocations.GET
  def _getUniformLocations(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint>
    QOpenGLEngineShaderProg::uniformLocations' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpenGLEngineShaderProg. It keeps this object alive while it is held.
    """
    #  reads the data member QList<uint>
    #      QOpenGLEngineShaderProg::uniformLocations
    address = self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg16uniformLocations',
    )
    return QList['quint32']._cuteInside(address, self)

  @useTextureCoords.GET
  def _getUseTextureCoords(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGLEngineShaderProg::useTextureCoords'.
    """
    #  reads the data member bool QOpenGLEngineShaderProg::useTextureCoords
    return self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg16useTextureCoords',
    )

  @useOpacityAttribute.GET
  def _getUseOpacityAttribute(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLEngineShaderProg::useOpacityAttribute'.
    """
    #  reads the data member bool
    #      QOpenGLEngineShaderProg::useOpacityAttribute
    return self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg19useOpacityAttribute',
    )

  @usePmvMatrixAttribute.GET
  def _getUsePmvMatrixAttribute(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLEngineShaderProg::usePmvMatrixAttribute'.
    """
    #  reads the data member bool
    #      QOpenGLEngineShaderProg::usePmvMatrixAttribute
    return self.uglySide.call(
        'ritual_get_23QOpenGLEngineShaderProg21usePmvMatrixAttribute',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mainVertexShader.SET
  def _setMainVertexShader(
      self,
      value: QOpenGLEngineSharedShaders.SnippetName,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::mainVertexShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLEngineSharedShaders.SnippetName):
      raise TypeException(
          'mainVertexShader', value, QOpenGLEngineSharedShaders.SnippetName)
    #  writes the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::mainVertexShader
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg16mainVertexShader',
        value.value,
    )

  @positionVertexShader.SET
  def _setPositionVertexShader(
      self,
      value: QOpenGLEngineSharedShaders.SnippetName,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::positionVertexShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLEngineSharedShaders.SnippetName):
      raise TypeException(
          'positionVertexShader', value, QOpenGLEngineSharedShaders.SnippetName)
    #  writes the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::positionVertexShader
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg20positionVertexShader',
        value.value,
    )

  @mainFragShader.SET
  def _setMainFragShader(
      self,
      value: QOpenGLEngineSharedShaders.SnippetName,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::mainFragShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLEngineSharedShaders.SnippetName):
      raise TypeException(
          'mainFragShader', value, QOpenGLEngineSharedShaders.SnippetName)
    #  writes the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::mainFragShader
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg14mainFragShader', value.value,
    )

  @srcPixelFragShader.SET
  def _setSrcPixelFragShader(
      self,
      value: QOpenGLEngineSharedShaders.SnippetName,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::srcPixelFragShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLEngineSharedShaders.SnippetName):
      raise TypeException(
          'srcPixelFragShader', value, QOpenGLEngineSharedShaders.SnippetName)
    #  writes the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::srcPixelFragShader
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg18srcPixelFragShader',
        value.value,
    )

  @maskFragShader.SET
  def _setMaskFragShader(
      self,
      value: QOpenGLEngineSharedShaders.SnippetName,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::maskFragShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLEngineSharedShaders.SnippetName):
      raise TypeException(
          'maskFragShader', value, QOpenGLEngineSharedShaders.SnippetName)
    #  writes the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::maskFragShader
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg14maskFragShader', value.value,
    )

  @compositionFragShader.SET
  def _setCompositionFragShader(
      self,
      value: QOpenGLEngineSharedShaders.SnippetName,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLEngineSharedShaders::SnippetName
    QOpenGLEngineShaderProg::compositionFragShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLEngineSharedShaders.SnippetName):
      raise TypeException(
          'compositionFragShader', value, QOpenGLEngineSharedShaders.SnippetName)
    #  writes the data member QOpenGLEngineSharedShaders::SnippetName
    #      QOpenGLEngineShaderProg::compositionFragShader
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg21compositionFragShader',
        value.value,
    )

  @customStageSource.SET
  def _setCustomStageSource(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QOpenGLEngineShaderProg::customStageSource'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('customStageSource', value, QByteArray)
    #  writes the data member QByteArray
    #      QOpenGLEngineShaderProg::customStageSource
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg17customStageSource',
        self._valueOf(value),
    )

  @program.SET
  def _setProgram(self, value: QOpenGLShaderProgram) -> None:
    """
    Writes Qt's data member 'QOpenGLShaderProgram *
    QOpenGLEngineShaderProg::program'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGLShaderProgram
    if not isinstance(value, (QOpenGLShaderProgram, NoneType)):
      raise TypeException('program', value, QOpenGLShaderProgram, NoneType)
    #  writes the data member QOpenGLShaderProgram *
    #      QOpenGLEngineShaderProg::program
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg7program',
        self._addressOf(value),
    )

  @uniformLocations.SET
  def _setUniformLocations(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint>
    QOpenGLEngineShaderProg::uniformLocations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('uniformLocations', value, QList['quint32'])
    #  writes the data member QList<uint>
    #      QOpenGLEngineShaderProg::uniformLocations
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg16uniformLocations',
        self._valueOf(value),
    )

  @useTextureCoords.SET
  def _setUseTextureCoords(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOpenGLEngineShaderProg::useTextureCoords'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useTextureCoords', value, bool)
    #  writes the data member bool QOpenGLEngineShaderProg::useTextureCoords
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg16useTextureCoords', value,
    )

  @useOpacityAttribute.SET
  def _setUseOpacityAttribute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLEngineShaderProg::useOpacityAttribute'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useOpacityAttribute', value, bool)
    #  writes the data member bool
    #      QOpenGLEngineShaderProg::useOpacityAttribute
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg19useOpacityAttribute', value,
    )

  @usePmvMatrixAttribute.SET
  def _setUsePmvMatrixAttribute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLEngineShaderProg::usePmvMatrixAttribute'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('usePmvMatrixAttribute', value, bool)
    #  writes the data member bool
    #      QOpenGLEngineShaderProg::usePmvMatrixAttribute
    self.uglySide.call(
        'ritual_set_23QOpenGLEngineShaderProg21usePmvMatrixAttribute', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLEngineShaderProg:
    """
    Gives a new QOpenGLEngineShaderProg made by Qt's copy constructor: a C++
    QOpenGLEngineShaderProg of its own, which Python owns, holding what this
    one holds.
    """
    return QOpenGLEngineShaderProg(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLEngineShaderProg:
    """As '__copy__': C++ copies a QOpenGLEngineShaderProg whole."""
    return QOpenGLEngineShaderProg(self)

  @overload(THIS)
  def __eq__(self, other: QOpenGLEngineShaderProg) -> bool:
    """
    Calls Qt's 'bool QOpenGLEngineShaderProg::operator==(const
    QOpenGLEngineShaderProg &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglengineshaderprog.html#operator==

    Parameters
    ----------

    other : QOpenGLEngineShaderProg
      Passed on as a value: Qt reads the C++ QOpenGLEngineShaderProg, which
      stays Python's own.
    """
    #  bool QOpenGLEngineShaderProg::operator==(const QOpenGLEngineShaderProg
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK23QOpenGLEngineShaderProgeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLEngineShaderProg::QOpenGLEngineShaderProg()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglengineshaderprog.html
    """
    #  QOpenGLEngineShaderProg::QOpenGLEngineShaderProg()
    self._noteCreation(QOpenGLEngineShaderProg, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN23QOpenGLEngineShaderProgC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLEngineShaderProg) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLEngineShaderProg::QOpenGLEngineShaderProg(const
    QOpenGLEngineShaderProg &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglengineshaderprog.html

    Parameters
    ----------

    other : QOpenGLEngineShaderProg
      Passed on as a value: Qt reads the C++ QOpenGLEngineShaderProg, which
      stays Python's own.
    """
    #  QOpenGLEngineShaderProg::QOpenGLEngineShaderProg(const
    #      QOpenGLEngineShaderProg &other)
    self._noteCreation(QOpenGLEngineShaderProg, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN23QOpenGLEngineShaderProgC1ERKS_',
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


#  Qt's 'QList<QOpenGLEngineShaderProg *>': the list of
#  QOpenGLEngineShaderProg, which 'QList[QOpenGLEngineShaderProg]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QOpenGLEngineShaderProg.
QList.createSpecialization(
    QOpenGLEngineShaderProg, 'address',
    make='ritual_list_make_QOpenGLEngineShaderProg_ptr',
    add='ritual_list_add_QOpenGLEngineShaderProg_ptr',
    size='ritual_list_size_QOpenGLEngineShaderProg_ptr',
    at='ritual_list_at_QOpenGLEngineShaderProg_ptr',
    drop='ritual_list_drop_QOpenGLEngineShaderProg_ptr',
)
