"""
Qt3DRender::QShaderProgramBuilderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshaderprogrambuilder_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QShaderProgramBuilderPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShaderProgramBuilderPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QShaderProgramBuilderPrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QShaderProgramBuilderPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QShaderProgramBuilderPrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderProgramBuilderPrivate that has a
  ritual and that Python can call so far, 2 names in all: 'q_func',
  'setShaderCode'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's Qt3DRender::QShaderProgramBuilderPrivate that Python
  can read are attributes, 14 in all: 'm_shaderProgram', 'm_enabledLayers',
  'm_vertexShaderGraph', 'm_tessControlShaderGraph', 'm_tessEvalShaderGraph',
  'm_geometryShaderGraph', 'm_fragmentShaderGraph', 'm_computeShaderGraph',
  'm_vertexShaderCode', 'm_tessControlShaderCode', 'm_tessEvalShaderCode',
  'm_geometryShaderCode', 'm_fragmentShaderCode', 'm_computeShaderCode'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QShaderProgramBuilder
    *Qt3DRender::QShaderProgramBuilderPrivate::q_func() const': takes in
    Python what 'QShaderProgramBuilder
    *Qt3DRender::QShaderProgramBuilderPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderProgramBuilderPrivate is created at the first
    use, not by 'Qt3DRender::QShaderProgramBuilderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QShaderProgramBuilderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderProgramBuilderPrivate'

  #  A C++ Qt3DRender::QShaderProgramBuilderPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QShaderProgramBuilderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderProgramBuilderPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_shaderProgram = Field()
  m_enabledLayers = Field()
  m_vertexShaderGraph = Field()
  m_tessControlShaderGraph = Field()
  m_tessEvalShaderGraph = Field()
  m_geometryShaderGraph = Field()
  m_fragmentShaderGraph = Field()
  m_computeShaderGraph = Field()
  m_vertexShaderCode = Field()
  m_tessControlShaderCode = Field()
  m_tessEvalShaderCode = Field()
  m_geometryShaderCode = Field()
  m_fragmentShaderCode = Field()
  m_computeShaderCode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderProgram.GET
  def _getM_shaderProgram(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DRender::QShaderProgramBuilderPrivate::m_shaderProgram'.
    """
    #  reads the data member QShaderProgram *
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_shaderProgram
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate15m_shaderPro'
        'gram',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  @m_enabledLayers.GET
  def _getM_enabledLayers(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    Qt3DRender::QShaderProgramBuilderPrivate::m_enabledLayers' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QStringList
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_enabledLayers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate15m_enabledLa'
        'yers',
    )
    return QStringList._cuteInside(address, self)

  @m_vertexShaderGraph.GET
  def _getM_vertexShaderGraph(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderGraph' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderGraph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate19m_vertexSha'
        'derGraph',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_tessControlShaderGraph.GET
  def _getM_tessControlShaderGraph(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderGraph' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QShaderProgramBuilderPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderGraph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate24m_tessContr'
        'olShaderGraph',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_tessEvalShaderGraph.GET
  def _getM_tessEvalShaderGraph(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderGraph' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QShaderProgramBuilderPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderGraph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate21m_tessEvalS'
        'haderGraph',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_geometryShaderGraph.GET
  def _getM_geometryShaderGraph(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderGraph' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QShaderProgramBuilderPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderGraph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate21m_geometryS'
        'haderGraph',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_fragmentShaderGraph.GET
  def _getM_fragmentShaderGraph(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderGraph' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QShaderProgramBuilderPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderGraph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate21m_fragmentS'
        'haderGraph',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_computeShaderGraph.GET
  def _getM_computeShaderGraph(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderGraph' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderGraph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_computeSh'
        'aderGraph',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_vertexShaderCode.GET
  def _getM_vertexShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderCode' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate18m_vertexSha'
        'derCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_tessControlShaderCode.GET
  def _getM_tessControlShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderCode' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QShaderProgramBuilderPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate23m_tessContr'
        'olShaderCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_tessEvalShaderCode.GET
  def _getM_tessEvalShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderCode' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_tessEvalS'
        'haderCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_geometryShaderCode.GET
  def _getM_geometryShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderCode' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_geometryS'
        'haderCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_fragmentShaderCode.GET
  def _getM_fragmentShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderCode' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_fragmentS'
        'haderCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_computeShaderCode.GET
  def _getM_computeShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderCode' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate19m_computeSh'
        'aderCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderProgram.SET
  def _setM_shaderProgram(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DRender::QShaderProgramBuilderPrivate::m_shaderProgram'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_shaderProgram', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member QShaderProgram *
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_shaderProgram
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate15m_shaderPro'
        'gram',
        self._addressOf(value),
    )

  @m_enabledLayers.SET
  def _setM_enabledLayers(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    Qt3DRender::QShaderProgramBuilderPrivate::m_enabledLayers'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_enabledLayers', value, QStringList)
    #  writes the data member QStringList
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_enabledLayers
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate15m_enabledLa'
        'yers',
        self._valueOf(value),
    )

  @m_vertexShaderGraph.SET
  def _setM_vertexShaderGraph(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderGraph'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_vertexShaderGraph', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderGraph
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate19m_vertexSha'
        'derGraph',
        self._valueOf(value),
    )

  @m_tessControlShaderGraph.SET
  def _setM_tessControlShaderGraph(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderGraph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_tessControlShaderGraph', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderGraph
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate24m_tessContr'
        'olShaderGraph',
        self._valueOf(value),
    )

  @m_tessEvalShaderGraph.SET
  def _setM_tessEvalShaderGraph(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderGraph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_tessEvalShaderGraph', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderGraph
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate21m_tessEvalS'
        'haderGraph',
        self._valueOf(value),
    )

  @m_geometryShaderGraph.SET
  def _setM_geometryShaderGraph(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderGraph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_geometryShaderGraph', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderGraph
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate21m_geometryS'
        'haderGraph',
        self._valueOf(value),
    )

  @m_fragmentShaderGraph.SET
  def _setM_fragmentShaderGraph(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderGraph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_fragmentShaderGraph', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderGraph
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate21m_fragmentS'
        'haderGraph',
        self._valueOf(value),
    )

  @m_computeShaderGraph.SET
  def _setM_computeShaderGraph(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderGraph'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_computeShaderGraph', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderGraph
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_computeSh'
        'aderGraph',
        self._valueOf(value),
    )

  @m_vertexShaderCode.SET
  def _setM_vertexShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderCode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_vertexShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate18m_vertexSha'
        'derCode',
        self._valueOf(value),
    )

  @m_tessControlShaderCode.SET
  def _setM_tessControlShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderCode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_tessControlShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate23m_tessContr'
        'olShaderCode',
        self._valueOf(value),
    )

  @m_tessEvalShaderCode.SET
  def _setM_tessEvalShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderCode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_tessEvalShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_tessEvalS'
        'haderCode',
        self._valueOf(value),
    )

  @m_geometryShaderCode.SET
  def _setM_geometryShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderCode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_geometryShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_geometryS'
        'haderCode',
        self._valueOf(value),
    )

  @m_fragmentShaderCode.SET
  def _setM_fragmentShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderCode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_fragmentShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_fragmentS'
        'haderCode',
        self._valueOf(value),
    )

  @m_computeShaderCode.SET
  def _setM_computeShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderCode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_computeShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate19m_computeSh'
        'aderCode',
        self._valueOf(value),
    )

  @overload(QByteArray, Qt3DRender.QShaderProgram.ShaderType)
  def setShaderCode(
      self,
      code: QByteArray,
      type: Qt3DRender.QShaderProgram.ShaderType,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QShaderProgramBuilderPrivate::setShaderCode(const QByteArray
    &code, QShaderProgram::ShaderType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogrambuilderprivate.html

    Parameters
    ----------

    code : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : Qt3DRender.QShaderProgram.ShaderType
      Passed on as its number.
    """
    #  void Qt3DRender::QShaderProgramBuilderPrivate::setShaderCode(const
    #      QByteArray &code, QShaderProgram::ShaderType type)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender28QShaderProgramBuilderPrivate13setShaderCode'
        'ERK10QByteArrayNS_14QShaderProgram10ShaderTypeE',
        self._valueOf(code), type.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderProgramBuilderPrivate::QShaderProgramBuilderPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogrambuilderprivate.html
    """
    #  Qt3DRender::QShaderProgramBuilderPrivate::
    #      QShaderProgramBuilderPrivate()
    self._noteCreation(
        QShaderProgramBuilderPrivate, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender28QShaderProgramBuilderPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QShaderProgramBuilder]:
    """
    Calls Qt's 'QShaderProgramBuilder
    *Qt3DRender::QShaderProgramBuilderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogrambuilderprivate.html

    Returns
    -------

    Optional[Qt3DRender.QShaderProgramBuilder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QShaderProgramBuilder
    #      *Qt3DRender::QShaderProgramBuilderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender28QShaderProgramBuilderPrivate6q_funcEv',
    )
    return Qt3DRender.QShaderProgramBuilder._cuteAt(address)
