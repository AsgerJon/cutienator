"""
QLottieFreeFormShape binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qlottiefreeformshape_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QLottieFreeFormShape to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QLottieBase, QLottieShape
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QLottieRenderer
  from ..QtCore import QJsonArray, QJsonObject, QPointF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonArray = WAIT['QJsonArray']
  QJsonObject = WAIT['QJsonObject']
  QLottieRenderer = WAIT['QLottieRenderer']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLottieFreeFormShape(QLottieShape):
  """
  The cute side of Qt's QLottieFreeFormShape: a plain Python object standing
  in front of one C++ QLottieFreeFormShape.

  It is built on the cute 'QLottieShape', as Qt's QLottieFreeFormShape is
  built on Qt's QLottieShape, and has everything that class has.

  C++ hands a QLottieFreeFormShape around as a copy, so every C++
  QLottieFreeFormShape behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLottieFreeFormShape that has a ritual and that
  Python can call so far, 12 names in all: 'clone', 'parse',
  'updateProperties', 'render', 'acceptsTrim', 'isAnimated',
  'parseShapeKeyframes', 'buildShape', 'parseEasedVertices',
  'finalizeVertices', 'createKeyframe', 'addCurve'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QLottieFreeFormShape that Python can read are attributes, 2 in all:
  'm_vertexMap', 'm_vertexList'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLottieProperty2D<QPointF>
    QLottieFreeFormShape::startPointProperty() const': gives a type Python
    has no way to take yet.
  - Qt's 'QLottieFreeFormShape::~QLottieFreeFormShape()': the destructor:
    Python removes its C++ QLottieFreeFormShape by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QLottieFreeFormShape is created at the first use, not by
    'QLottieFreeFormShape(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLottieFreeFormShape back gives a copy the ritual
    made for Python, in a new cute QLottieFreeFormShape.
  - Each name of Qt's QLottieFreeFormShape that has no cute function yet,
    'startPointProperty', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QLottieFreeFormShape, each a class in here
  #  as in C++.

  class VertexBuildInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLottieFreeFormShape::VertexBuildInfo: a plain
    Python object standing in front of one C++
    QLottieFreeFormShape::VertexBuildInfo.

    C++ hands a QLottieFreeFormShape::VertexBuildInfo around as a copy, so
    every C++ QLottieFreeFormShape::VertexBuildInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QLottieFreeFormShape::VertexBuildInfo yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLottieFreeFormShape::VertexBuildInfo that Python can read are
    attributes, 3 in all: 'posKeyframes', 'ciKeyframes', 'coKeyframes'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLottieFreeFormShape::VertexBuildInfo::~VertexBuildInfo()': the
      destructor: Python removes its C++
      QLottieFreeFormShape::VertexBuildInfo by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QLottieFreeFormShape::VertexBuildInfo is created at the first
      use, not by 'QLottieFreeFormShape::VertexBuildInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLottieFreeFormShape::VertexBuildInfo back gives a
      copy the ritual made for Python, in a new cute
      QLottieFreeFormShape::VertexBuildInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLottieFreeFormShape::VertexBuildInfo'

    #  Qt's '~QLottieFreeFormShape::VertexBuildInfo()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QLottieFreeFormShape::VertexBuildInfo behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QLottieFreeFormShape15VertexBuildInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLottieFreeFormShape::VertexBuildInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    posKeyframes = Field()
    ciKeyframes = Field()
    coKeyframes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @posKeyframes.GET
    def _getPosKeyframes(self) -> QJsonArray:
      """
      Reads Qt's data member 'QJsonArray
      QLottieFreeFormShape::VertexBuildInfo::posKeyframes' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QLottieFreeFormShape::VertexBuildInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QJsonArray
      #      QLottieFreeFormShape::VertexBuildInfo::posKeyframes
      address = self.uglySide.call(
          'ritual_get_20QLottieFreeFormShape15VertexBuildInfo12posKeyframes',
      )
      from ..QtCore import QJsonArray
      return QJsonArray._cuteInside(address, self)

    @ciKeyframes.GET
    def _getCiKeyframes(self) -> QJsonArray:
      """
      Reads Qt's data member 'QJsonArray
      QLottieFreeFormShape::VertexBuildInfo::ciKeyframes' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QLottieFreeFormShape::VertexBuildInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QJsonArray
      #      QLottieFreeFormShape::VertexBuildInfo::ciKeyframes
      address = self.uglySide.call(
          'ritual_get_20QLottieFreeFormShape15VertexBuildInfo11ciKeyframes',
      )
      from ..QtCore import QJsonArray
      return QJsonArray._cuteInside(address, self)

    @coKeyframes.GET
    def _getCoKeyframes(self) -> QJsonArray:
      """
      Reads Qt's data member 'QJsonArray
      QLottieFreeFormShape::VertexBuildInfo::coKeyframes' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QLottieFreeFormShape::VertexBuildInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QJsonArray
      #      QLottieFreeFormShape::VertexBuildInfo::coKeyframes
      address = self.uglySide.call(
          'ritual_get_20QLottieFreeFormShape15VertexBuildInfo11coKeyframes',
      )
      from ..QtCore import QJsonArray
      return QJsonArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @posKeyframes.SET
    def _setPosKeyframes(self, value: QJsonArray) -> None:
      """
      Writes Qt's data member 'QJsonArray
      QLottieFreeFormShape::VertexBuildInfo::posKeyframes'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QJsonArray
      if not isinstance(value, QJsonArray):
        raise TypeException('posKeyframes', value, QJsonArray)
      #  writes the data member QJsonArray
      #      QLottieFreeFormShape::VertexBuildInfo::posKeyframes
      self.uglySide.call(
          'ritual_set_20QLottieFreeFormShape15VertexBuildInfo12posKeyframes',
          self._valueOf(value),
      )

    @ciKeyframes.SET
    def _setCiKeyframes(self, value: QJsonArray) -> None:
      """
      Writes Qt's data member 'QJsonArray
      QLottieFreeFormShape::VertexBuildInfo::ciKeyframes'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QJsonArray
      if not isinstance(value, QJsonArray):
        raise TypeException('ciKeyframes', value, QJsonArray)
      #  writes the data member QJsonArray
      #      QLottieFreeFormShape::VertexBuildInfo::ciKeyframes
      self.uglySide.call(
          'ritual_set_20QLottieFreeFormShape15VertexBuildInfo11ciKeyframes',
          self._valueOf(value),
      )

    @coKeyframes.SET
    def _setCoKeyframes(self, value: QJsonArray) -> None:
      """
      Writes Qt's data member 'QJsonArray
      QLottieFreeFormShape::VertexBuildInfo::coKeyframes'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QJsonArray
      if not isinstance(value, QJsonArray):
        raise TypeException('coKeyframes', value, QJsonArray)
      #  writes the data member QJsonArray
      #      QLottieFreeFormShape::VertexBuildInfo::coKeyframes
      self.uglySide.call(
          'ritual_set_20QLottieFreeFormShape15VertexBuildInfo11coKeyframes',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VertexBuildInfo:
      """
      Gives a new QLottieFreeFormShape::VertexBuildInfo made by Qt's copy
      constructor: a C++ QLottieFreeFormShape::VertexBuildInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QLottieFreeFormShape.VertexBuildInfo(self)

    def __deepcopy__(self, memo: dict) -> VertexBuildInfo:
      """As '__copy__': C++ copies a QLottieFreeFormShape::VertexBuildInfo whole."""
      return QLottieFreeFormShape.VertexBuildInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLottieFreeFormShape::VertexBuildInfo::VertexBuildInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottiefreeformshape-vertexbuildinfo.html
      """
      #  QLottieFreeFormShape::VertexBuildInfo::VertexBuildInfo()
      self._noteCreation(
          QLottieFreeFormShape.VertexBuildInfo, lambda: Rituals.callFrom(
              'QtLottie',
              'ritual_ZN20QLottieFreeFormShape15VertexBuildInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLottieFreeFormShape.VertexBuildInfo) -> None:
      """
      Notes what was given, for Qt's
      'QLottieFreeFormShape::VertexBuildInfo::VertexBuildInfo(const
      QLottieFreeFormShape::VertexBuildInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottiefreeformshape-vertexbuildinfo.html

      Parameters
      ----------

      other : QLottieFreeFormShape.VertexBuildInfo
        Passed on as a value: Qt reads the C++
        QLottieFreeFormShape::VertexBuildInfo, which stays Python's own.
      """
      #  QLottieFreeFormShape::VertexBuildInfo::VertexBuildInfo(const
      #      QLottieFreeFormShape::VertexBuildInfo &other)
      self._noteCreation(
          QLottieFreeFormShape.VertexBuildInfo, lambda: Rituals.callFrom(
              'QtLottie',
              'ritual_ZN20QLottieFreeFormShape15VertexBuildInfoC1ERKS0_',
              self._valueOf(other),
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

  class VertexInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLottieFreeFormShape::VertexInfo: a plain Python
    object standing in front of one C++ QLottieFreeFormShape::VertexInfo.

    C++ hands a QLottieFreeFormShape::VertexInfo around as a copy, so every
    C++ QLottieFreeFormShape::VertexInfo behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QLottieFreeFormShape::VertexInfo yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLottieFreeFormShape::VertexInfo::~VertexInfo()': the destructor:
      Python removes its C++ QLottieFreeFormShape::VertexInfo by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QLottieFreeFormShape::VertexInfo is created at the first use,
      not by 'QLottieFreeFormShape::VertexInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLottieFreeFormShape::VertexInfo back gives a copy
      the ritual made for Python, in a new cute
      QLottieFreeFormShape::VertexInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLottieFreeFormShape::VertexInfo'

    #  Qt's '~QLottieFreeFormShape::VertexInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QLottieFreeFormShape::VertexInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QLottieFreeFormShape10VertexInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VertexInfo:
      """
      Gives a new QLottieFreeFormShape::VertexInfo made by Qt's copy
      constructor: a C++ QLottieFreeFormShape::VertexInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QLottieFreeFormShape.VertexInfo(self)

    def __deepcopy__(self, memo: dict) -> VertexInfo:
      """As '__copy__': C++ copies a QLottieFreeFormShape::VertexInfo whole."""
      return QLottieFreeFormShape.VertexInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLottieFreeFormShape::VertexInfo::VertexInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottiefreeformshape-vertexinfo.html#VertexInfo
      """
      #  QLottieFreeFormShape::VertexInfo::VertexInfo()
      self._noteCreation(
          QLottieFreeFormShape.VertexInfo, lambda: Rituals.callFrom(
              'QtLottie', 'ritual_ZN20QLottieFreeFormShape10VertexInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLottieFreeFormShape.VertexInfo) -> None:
      """
      Notes what was given, for Qt's
      'QLottieFreeFormShape::VertexInfo::VertexInfo(const
      QLottieFreeFormShape::VertexInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottiefreeformshape-vertexinfo.html#VertexInfo

      Parameters
      ----------

      other : QLottieFreeFormShape.VertexInfo
        Passed on as a value: Qt reads the C++
        QLottieFreeFormShape::VertexInfo, which stays Python's own.
      """
      #  QLottieFreeFormShape::VertexInfo::VertexInfo(const
      #      QLottieFreeFormShape::VertexInfo &other)
      self._noteCreation(
          QLottieFreeFormShape.VertexInfo, lambda: Rituals.callFrom(
              'QtLottie',
              'ritual_ZN20QLottieFreeFormShape10VertexInfoC1ERKS0_',
              self._valueOf(other),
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

  #  Qt's 'QList<QLottieFreeFormShape::VertexInfo>': the list of
  #  QLottieFreeFormShape::VertexInfo, which 'QList[VertexInfo]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QLottieFreeFormShape::VertexInfo.
  QList.createSpecialization(
      VertexInfo, 'value',
      make='ritual_list_make_QLottieFreeFormShape__VertexInfo',
      add='ritual_list_add_QLottieFreeFormShape__VertexInfo',
      size='ritual_list_size_QLottieFreeFormShape__VertexInfo',
      at='ritual_list_at_QLottieFreeFormShape__VertexInfo',
      drop='ritual_list_drop_QLottieFreeFormShape__VertexInfo',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLottieFreeFormShape'

  #  What C++ makes a QLottieFreeFormShape of, unasked, where a
  #  QLottieFreeFormShape is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QLottieFreeFormShape is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QLottieBase',)

  #  Qt's '~QLottieFreeFormShape()'. Naming it makes this a value class:
  #  Python owns every C++ QLottieFreeFormShape behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QLottieFreeFormShapeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLottieFreeFormShape, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_vertexMap = Field()
  m_vertexList = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexMap.GET
  def _getM_vertexMap(self) -> QHash[int, QJsonObject]:
    """
    Reads Qt's data member 'QHash<int, QJsonObject>
    QLottieFreeFormShape::m_vertexMap' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QLottieFreeFormShape. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QJsonObject>
    #      QLottieFreeFormShape::m_vertexMap
    address = self.uglySide.call(
        'ritual_get_20QLottieFreeFormShape11m_vertexMap',
    )
    from ..QtCore import QJsonObject
    return QHash[int, QJsonObject]._cuteInside(address, self)

  @m_vertexList.GET
  def _getM_vertexList(self) -> QList[VertexInfo]:
    """
    Reads Qt's data member 'QList<QLottieFreeFormShape::VertexInfo>
    QLottieFreeFormShape::m_vertexList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QLottieFreeFormShape. It keeps this object alive while it is held.
    """
    #  reads the data member QList<VertexInfo>
    #      QLottieFreeFormShape::m_vertexList
    address = self.uglySide.call(
        'ritual_get_20QLottieFreeFormShape12m_vertexList',
    )
    return QList[QLottieFreeFormShape.VertexInfo]._cuteInside(address, self)

  def clone(self) -> Optional[QLottieBase]:
    """
    Calls Qt's 'QLottieBase *QLottieFreeFormShape::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiefreeformshape.html#clone

    Returns
    -------

    Optional[QLottieBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBase *QLottieFreeFormShape::clone() const
    ritual = 'ritual_ZNK20QLottieFreeFormShape5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QLottieFreeFormShape5cloneEv'
    address = self.uglySide.call(ritual)
    return QLottieBase._cuteAt(address)

  def acceptsTrim(self) -> bool:
    """
    Calls Qt's 'bool QLottieFreeFormShape::acceptsTrim() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#acceptsTrim
    """
    #  bool QLottieFreeFormShape::acceptsTrim() const
    ritual = 'ritual_ZNK20QLottieFreeFormShape11acceptsTrimEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QLottieFreeFormShape11acceptsTrimEv'
    return self.uglySide.call(ritual)

  def isAnimated(self) -> bool:
    """
    Calls Qt's 'bool QLottieFreeFormShape::isAnimated() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#isAnimated
    """
    #  bool QLottieFreeFormShape::isAnimated() const
    ritual = 'ritual_ZNK20QLottieFreeFormShape10isAnimatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QLottieFreeFormShape10isAnimatedEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexMap.SET
  def _setM_vertexMap(self, value: QHash[int, QJsonObject]) -> None:
    """
    Writes Qt's data member 'QHash<int, QJsonObject>
    QLottieFreeFormShape::m_vertexMap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QJsonObject
    if isinstance(value, (list, tuple)):
      value = QHash[int, QJsonObject](value)
    if not isinstance(value, QHash[int, QJsonObject]):
      raise TypeException('m_vertexMap', value, QHash[int, QJsonObject])
    #  writes the data member QHash<int, QJsonObject>
    #      QLottieFreeFormShape::m_vertexMap
    self.uglySide.call(
        'ritual_set_20QLottieFreeFormShape11m_vertexMap',
        self._valueOf(value),
    )

  @m_vertexList.SET
  def _setM_vertexList(self, value: QList[VertexInfo]) -> None:
    """
    Writes Qt's data member 'QList<QLottieFreeFormShape::VertexInfo>
    QLottieFreeFormShape::m_vertexList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QLottieFreeFormShape.VertexInfo](value)
    if not isinstance(value, QList[QLottieFreeFormShape.VertexInfo]):
      raise TypeException(
          'm_vertexList', value, QList[QLottieFreeFormShape.VertexInfo])
    #  writes the data member QList<VertexInfo>
    #      QLottieFreeFormShape::m_vertexList
    self.uglySide.call(
        'ritual_set_20QLottieFreeFormShape12m_vertexList',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLottieFreeFormShape:
    """
    Gives a new QLottieFreeFormShape made by Qt's copy constructor: a C++
    QLottieFreeFormShape of its own, which Python owns, holding what this one
    holds.
    """
    return QLottieFreeFormShape(self)

  def __deepcopy__(self, memo: dict) -> QLottieFreeFormShape:
    """As '__copy__': C++ copies a QLottieFreeFormShape whole."""
    return QLottieFreeFormShape(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QLottieFreeFormShape) -> None:
    """
    Notes what was given, for Qt's
    'QLottieFreeFormShape::QLottieFreeFormShape(const QLottieFreeFormShape
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#QLottieFreeFormShape

    Parameters
    ----------

    other : QLottieFreeFormShape
      Passed on as a value: Qt reads the C++ QLottieFreeFormShape, which
      stays Python's own.
    """
    #  QLottieFreeFormShape::QLottieFreeFormShape(const QLottieFreeFormShape
    #      &other)
    self._noteCreation(QLottieFreeFormShape, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN20QLottieFreeFormShapeC1ERKS_',
        self._valueOf(other),
    ))

  @overload()
  @overload(QLottieBase)
  @overload(NoneType)
  def __init__(self, parent: Optional[QLottieBase] = None) -> None:
    """
    Notes what was given, for Qt's
    'QLottieFreeFormShape::QLottieFreeFormShape(QLottieBase *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#QLottieFreeFormShape

    Parameters
    ----------

    parent : Optional[QLottieBase]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QLottieFreeFormShape::QLottieFreeFormShape(QLottieBase *parent)
    self._noteCreation(QLottieFreeFormShape, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN20QLottieFreeFormShapeC1EP11QLottieBase',
        self._addressOf(parent),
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

  @overload(QJsonObject)
  def parse(self, definition: QJsonObject) -> int:
    """
    Calls Qt's 'int QLottieFreeFormShape::parse(const QJsonObject
    &definition)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiefreeformshape.html#parse

    Parameters
    ----------

    definition : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  int QLottieFreeFormShape::parse(const QJsonObject &definition)
    ritual = 'ritual_ZN20QLottieFreeFormShape5parseERK11QJsonObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLottieFreeFormShape5parseERK11QJsonObject'
    return self.uglySide.call(ritual, self._valueOf(definition))

  @overload(int)
  def updateProperties(self, frame: int) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::updateProperties(int frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#updateProperties

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QLottieFreeFormShape::updateProperties(int frame)
    ritual = 'ritual_ZN20QLottieFreeFormShape16updatePropertiesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QLottieFreeFormShape16updatePropertiesEi'
    self.uglySide.call(ritual, frame)

  @overload(QLottieRenderer)
  def render(self, renderer: QLottieRenderer) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::render(QLottieRenderer &renderer)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiefreeformshape.html#render

    Parameters
    ----------

    renderer : QLottieRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieFreeFormShape::render(QLottieRenderer &renderer) const
    ritual = 'ritual_ZNK20QLottieFreeFormShape6renderER15QLottieRenderer'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK20QLottieFreeFormShape6renderER15QLottieRenderer')
    self.uglySide.call(ritual, self._addressOf(renderer))

  @overload(QJsonObject)
  def parseShapeKeyframes(self, keyframes: QJsonObject) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::parseShapeKeyframes(QJsonObject
    &keyframes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#parseShapeKeyframes

    Parameters
    ----------

    keyframes : QJsonObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieFreeFormShape::parseShapeKeyframes(QJsonObject &keyframes)
    self.uglySide.call(
        'ritual_ZN20QLottieFreeFormShape19parseShapeKeyframesER11QJsonObjec'
        't',
        self._addressOf(keyframes),
    )

  @overload(QJsonObject)
  def buildShape(self, keyframe: QJsonObject) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::buildShape(const QJsonObject
    &keyframe)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#buildShape

    Parameters
    ----------

    keyframe : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void QLottieFreeFormShape::buildShape(const QJsonObject &keyframe)
    self.uglySide.call(
        'ritual_ZN20QLottieFreeFormShape10buildShapeERK11QJsonObject',
        self._valueOf(keyframe),
    )

  @overload(int)
  def buildShape(self, frame: int) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::buildShape(int frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#buildShape

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QLottieFreeFormShape::buildShape(int frame)
    self.uglySide.call(
        'ritual_ZN20QLottieFreeFormShape10buildShapeEi', frame,
    )

  @overload(QJsonObject, int)
  def parseEasedVertices(
      self,
      keyframe: QJsonObject,
      startFrame: int,
  ) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::parseEasedVertices(const
    QJsonObject &keyframe, int startFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#parseEasedVertices

    Parameters
    ----------

    keyframe : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    startFrame : int
      Passed on as it is.
    """
    #  void QLottieFreeFormShape::parseEasedVertices(const QJsonObject
    #      &keyframe, int startFrame)
    self.uglySide.call(
        'ritual_ZN20QLottieFreeFormShape18parseEasedVerticesERK11QJsonObjec'
        'ti',
        self._valueOf(keyframe), startFrame,
    )

  def finalizeVertices(self) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::finalizeVertices()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#finalizeVertices
    """
    #  void QLottieFreeFormShape::finalizeVertices()
    self.uglySide.call('ritual_ZN20QLottieFreeFormShape16finalizeVerticesEv')

  @overload(QJsonArray, QJsonArray, int, QJsonObject, QJsonObject)
  def createKeyframe(
      self,
      startValue: QJsonArray,
      endValue: QJsonArray,
      startFrame: int,
      easingIn: QJsonObject,
      easingOut: QJsonObject,
  ) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QLottieFreeFormShape::createKeyframe(QJsonArray
    startValue, QJsonArray endValue, int startFrame, QJsonObject easingIn,
    QJsonObject easingOut)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottiefreeformshape.html#createKeyframe

    Parameters
    ----------

    startValue : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    endValue : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    startFrame : int
      Passed on as it is.

    easingIn : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    easingOut : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QLottieFreeFormShape::createKeyframe(QJsonArray
    #      startValue, QJsonArray endValue, int startFrame, QJsonObject
    #      easingIn, QJsonObject easingOut)
    address = self.uglySide.call(
        'ritual_ZN20QLottieFreeFormShape14createKeyframeE10QJsonArrayS0_i11'
        'QJsonObjectS1_',
        self._valueOf(startValue), self._valueOf(endValue), startFrame,
        self._valueOf(easingIn), self._valueOf(easingOut),
    )
    from ..QtCore import QJsonObject
    return QJsonObject._cuteOwning(address)

  @overload(QPointF, QPointF, QPointF, QPointF)
  def addCurve(
      self,
      start: QPointF,
      ctlOffset1: QPointF,
      ctlOffset2: QPointF,
      end: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QLottieFreeFormShape::addCurve(QPointF start, QPointF
    ctlOffset1, QPointF ctlOffset2, QPointF end)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottiefreeformshape.html#addCurve

    Parameters
    ----------

    start : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    ctlOffset1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    ctlOffset2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    end : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QLottieFreeFormShape::addCurve(QPointF start, QPointF ctlOffset1,
    #      QPointF ctlOffset2, QPointF end)
    self.uglySide.call(
        'ritual_ZN20QLottieFreeFormShape8addCurveE7QPointFS0_S0_S0_',
        self._valueOf(start, 'QPointF'), self._valueOf(ctlOffset1,
        'QPointF'), self._valueOf(ctlOffset2, 'QPointF'), self._valueOf(end,
        'QPointF'),
    )

  @staticmethod
  def startPointProperty(*__, **_) -> Never:
    """
    Qt's 'QLottieProperty2D<QPointF>
    QLottieFreeFormShape::startPointProperty() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QLottieFreeFormShape.startPointProperty' has no cute function "
        "yet. Qt's 'QLottieProperty2D<QPointF> "
        "QLottieFreeFormShape::startPointProperty() const': gives a type "
        "Python has no way to take yet.")
