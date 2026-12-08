"""
Qt3DRender::QShaderGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshadergenerator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QShaderGenerator to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray


class QShaderGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QShaderGenerator: a plain Python object
  standing in front of one C++ Qt3DRender::QShaderGenerator.

  C++ hands a Qt3DRender::QShaderGenerator around as a copy, so every C++
  Qt3DRender::QShaderGenerator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderGenerator that has a ritual and
  that Python can call so far, 1 name in all: 'createShaderCode'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QShaderGenerator that Python can read are attributes, 2 in all:
  'graph', 'format'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QShaderGenerator::~QShaderGenerator()': the destructor:
    Python removes its C++ Qt3DRender::QShaderGenerator by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderGenerator is created at the first use, not by
    'Qt3DRender::QShaderGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QShaderGenerator back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QShaderGenerator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderGenerator'

  #  Qt's '~Qt3DRender::QShaderGenerator()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QShaderGenerator behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender16QShaderGeneratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderGenerator, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  graph = Field()
  format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @graph.GET
  def _getGraph(self) -> Qt3DRender.QShaderGraph:
    """
    Reads Qt's data member 'Qt3DRender::QShaderGraph
    Qt3DRender::QShaderGenerator::graph' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DRender::QShaderGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QShaderGraph Qt3DRender::QShaderGenerator::graph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender16QShaderGenerator5graph',
    )
    return Qt3DRender.QShaderGraph._cuteInside(address, self)

  @format.GET
  def _getFormat(self) -> Qt3DRender.QShaderFormat:
    """
    Reads Qt's data member 'Qt3DRender::QShaderFormat
    Qt3DRender::QShaderGenerator::format' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DRender::QShaderGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QShaderFormat
    #      Qt3DRender::QShaderGenerator::format
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender16QShaderGenerator6format',
    )
    return Qt3DRender.QShaderFormat._cuteInside(address, self)

  @overload()
  @overload(QStringList)
  def createShaderCode(
      self,
      enabledLayers: Optional[QStringList] = None,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DRender::QShaderGenerator::createShaderCode(const QStringList
    &enabledLayers) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergenerator.html#createShaderCode

    Parameters
    ----------

    enabledLayers : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DRender::QShaderGenerator::createShaderCode(const
    #      QStringList &enabledLayers) const
    if enabledLayers is None:
      enabledLayers = QStringList()
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender16QShaderGenerator16createShaderCodeERK5QLis'
        'tI7QStringE',
        self._valueOf(enabledLayers),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @graph.SET
  def _setGraph(self, value: Qt3DRender.QShaderGraph) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderGraph
    Qt3DRender::QShaderGenerator::graph'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderGraph):
      raise TypeException('graph', value, Qt3DRender.QShaderGraph)
    #  writes the data member QShaderGraph
    #      Qt3DRender::QShaderGenerator::graph
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QShaderGenerator5graph',
        self._valueOf(value),
    )

  @format.SET
  def _setFormat(self, value: Qt3DRender.QShaderFormat) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderFormat
    Qt3DRender::QShaderGenerator::format'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderFormat):
      raise TypeException('format', value, Qt3DRender.QShaderFormat)
    #  writes the data member QShaderFormat
    #      Qt3DRender::QShaderGenerator::format
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QShaderGenerator6format',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderGenerator:
    """
    Gives a new Qt3DRender::QShaderGenerator made by Qt's copy constructor: a
    C++ Qt3DRender::QShaderGenerator of its own, which Python owns, holding
    what this one holds.
    """
    return QShaderGenerator(self)

  def __deepcopy__(self, memo: dict) -> QShaderGenerator:
    """As '__copy__': C++ copies a Qt3DRender::QShaderGenerator whole."""
    return QShaderGenerator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderGenerator::QShaderGenerator()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergenerator.html#QShaderGenerator
    """
    #  Qt3DRender::QShaderGenerator::QShaderGenerator()
    self._noteCreation(QShaderGenerator, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender16QShaderGeneratorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderGenerator) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderGenerator::QShaderGenerator(const
    Qt3DRender::QShaderGenerator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergenerator.html#QShaderGenerator

    Parameters
    ----------

    other : QShaderGenerator
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderGenerator,
      which stays Python's own.
    """
    #  Qt3DRender::QShaderGenerator::QShaderGenerator(const
    #      Qt3DRender::QShaderGenerator &other)
    self._noteCreation(QShaderGenerator, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender16QShaderGeneratorC1ERKS0_',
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
