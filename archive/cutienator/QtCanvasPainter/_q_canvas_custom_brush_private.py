"""
QCanvasCustomBrushPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvascustombrush_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasCustomBrushPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QCanvasBrushPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCPaint, QCanvasBrush, QCanvasCustomBrush, QCanvasPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasBrush = WAIT['QCanvasBrush']
  QCanvasCustomBrush = WAIT['QCanvasCustomBrush']
  QCanvasPainter = WAIT['QCanvasPainter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasCustomBrushPrivate(QCanvasBrushPrivate):
  """
  The cute side of Qt's QCanvasCustomBrushPrivate: a plain Python object
  standing in front of one C++ QCanvasCustomBrushPrivate.

  It is built on the cute 'QCanvasBrushPrivate', as Qt's
  QCanvasCustomBrushPrivate is built on Qt's QCanvasBrushPrivate, and has
  everything that class has.

  C++ hands a QCanvasCustomBrushPrivate around as a copy, so every C++
  QCanvasCustomBrushPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanvasCustomBrushPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'clone', 'equals', 'createPaint',
  'get', 'create', 'getFromCanvasBrush'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCanvasCustomBrushPrivate
  that Python can read are attributes, 4 in all: 'fragmentShader',
  'vertexShader', 'timeRunning', 'time'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCanvasCustomBrushPrivate
    *QCanvasCustomBrushPrivate::get(const QCanvasCustomBrush *brush)': takes
    in Python what 'QCanvasCustomBrushPrivate
    *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush *brush)' takes.
  - Qt's 'QCanvasCustomBrushPrivate
    *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush &brush)': takes in
    Python what 'QCanvasCustomBrushPrivate
    *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush *brush)' takes.
  - Qt's 'const QCanvasCustomBrushPrivate
    *QCanvasCustomBrushPrivate::get(const QCanvasCustomBrush &brush)': takes
    in Python what 'QCanvasCustomBrushPrivate
    *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush *brush)' takes.
  - Qt's 'QCanvasCustomBrushPrivate::~QCanvasCustomBrushPrivate()': the
    destructor: Python removes its C++ QCanvasCustomBrushPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCanvasCustomBrushPrivate is created at the first use, not by
    'QCanvasCustomBrushPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanvasCustomBrushPrivate back gives a copy the
    ritual made for Python, in a new cute QCanvasCustomBrushPrivate.
  """

  #  The classes Qt writes inside QCanvasCustomBrushPrivate, each a class in
  #  here as in C++.

  class CommonUniforms(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCanvasCustomBrushPrivate::CommonUniforms: a plain
    Python object standing in front of one C++
    QCanvasCustomBrushPrivate::CommonUniforms.

    C++ hands a QCanvasCustomBrushPrivate::CommonUniforms around as a copy,
    so every C++ QCanvasCustomBrushPrivate::CommonUniforms behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCanvasCustomBrushPrivate::CommonUniforms yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCanvasCustomBrushPrivate::CommonUniforms that Python can read are
    attributes, 12 in all: 'alphaMult', 'strokeThr', 'fontAlphaMin',
    'fontAlphaMax', 'texType', 'type', 'globalAlpha', 'unusedInt', 'iTime',
    'alphaIsRed', 'unused1', 'unused3'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCanvasCustomBrushPrivate::CommonUniforms::~CommonUniforms()':
      the destructor: Python removes its C++
      QCanvasCustomBrushPrivate::CommonUniforms by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QCanvasCustomBrushPrivate::CommonUniforms is created at the
      first use, not by 'QCanvasCustomBrushPrivate::CommonUniforms(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCanvasCustomBrushPrivate::CommonUniforms back
      gives a copy the ritual made for Python, in a new cute
      QCanvasCustomBrushPrivate::CommonUniforms.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCanvasCustomBrushPrivate::CommonUniforms'

    #  Qt's '~QCanvasCustomBrushPrivate::CommonUniforms()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QCanvasCustomBrushPrivate::CommonUniforms behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QCanvasCustomBrushPrivate14CommonUniformsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCanvasCustomBrushPrivate::CommonUniforms,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    alphaMult = Field()
    strokeThr = Field()
    fontAlphaMin = Field()
    fontAlphaMax = Field()
    texType = Field()
    type = Field()
    globalAlpha = Field()
    unusedInt = Field()
    iTime = Field()
    alphaIsRed = Field()
    unused1 = Field()
    unused3 = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @alphaMult.GET
    def _getAlphaMult(self) -> float:
      """
      Reads Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::alphaMult'.
      """
      #  reads the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::alphaMult
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms9alphaMult',
      )

    @strokeThr.GET
    def _getStrokeThr(self) -> float:
      """
      Reads Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::strokeThr'.
      """
      #  reads the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::strokeThr
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms9strokeThr',
      )

    @fontAlphaMin.GET
    def _getFontAlphaMin(self) -> float:
      """
      Reads Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMin'.
      """
      #  reads the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMin
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms12fontAlph'
          'aMin',
      )

    @fontAlphaMax.GET
    def _getFontAlphaMax(self) -> float:
      """
      Reads Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMax'.
      """
      #  reads the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMax
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms12fontAlph'
          'aMax',
      )

    @texType.GET
    def _getTexType(self) -> int:
      """
      Reads Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::texType'.
      """
      #  reads the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::texType
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms7texType',
      )

    @type.GET
    def _getType(self) -> int:
      """
      Reads Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::type'.
      """
      #  reads the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::type
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms4type',
      )

    @globalAlpha.GET
    def _getGlobalAlpha(self) -> float:
      """
      Reads Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::globalAlpha'.
      """
      #  reads the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::globalAlpha
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms11globalAl'
          'pha',
      )

    @unusedInt.GET
    def _getUnusedInt(self) -> int:
      """
      Reads Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::unusedInt'.
      """
      #  reads the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::unusedInt
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms9unusedInt',
      )

    @iTime.GET
    def _getITime(self) -> float:
      """
      Reads Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::iTime'.
      """
      #  reads the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::iTime
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms5iTime',
      )

    @alphaIsRed.GET
    def _getAlphaIsRed(self) -> int:
      """
      Reads Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::alphaIsRed'.
      """
      #  reads the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::alphaIsRed
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms10alphaIsR'
          'ed',
      )

    @unused1.GET
    def _getUnused1(self) -> int:
      """
      Reads Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::unused1'.
      """
      #  reads the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::unused1
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms7unused1',
      )

    @unused3.GET
    def _getUnused3(self) -> float:
      """
      Reads Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::unused3'.
      """
      #  reads the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::unused3
      return self.uglySide.call(
          'ritual_get_25QCanvasCustomBrushPrivate14CommonUniforms7unused3',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @alphaMult.SET
    def _setAlphaMult(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::alphaMult'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('alphaMult', value, int, float)
      #  writes the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::alphaMult
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms9alphaMult',
          value,
      )

    @strokeThr.SET
    def _setStrokeThr(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::strokeThr'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('strokeThr', value, int, float)
      #  writes the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::strokeThr
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms9strokeThr',
          value,
      )

    @fontAlphaMin.SET
    def _setFontAlphaMin(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMin'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('fontAlphaMin', value, int, float)
      #  writes the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMin
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms12fontAlph'
          'aMin',
          value,
      )

    @fontAlphaMax.SET
    def _setFontAlphaMax(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMax'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('fontAlphaMax', value, int, float)
      #  writes the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::fontAlphaMax
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms12fontAlph'
          'aMax',
          value,
      )

    @texType.SET
    def _setTexType(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::texType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('texType', value, int)
      #  writes the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::texType
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms7texType',
          value,
      )

    @type.SET
    def _setType(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('type', value, int)
      #  writes the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::type
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms4type',
          value,
      )

    @globalAlpha.SET
    def _setGlobalAlpha(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::globalAlpha'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('globalAlpha', value, int, float)
      #  writes the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::globalAlpha
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms11globalAl'
          'pha',
          value,
      )

    @unusedInt.SET
    def _setUnusedInt(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::unusedInt'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('unusedInt', value, int)
      #  writes the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::unusedInt
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms9unusedInt',
          value,
      )

    @iTime.SET
    def _setITime(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::iTime'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('iTime', value, int, float)
      #  writes the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::iTime
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms5iTime',
          value,
      )

    @alphaIsRed.SET
    def _setAlphaIsRed(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::alphaIsRed'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('alphaIsRed', value, int)
      #  writes the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::alphaIsRed
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms10alphaIsR'
          'ed',
          value,
      )

    @unused1.SET
    def _setUnused1(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCanvasCustomBrushPrivate::CommonUniforms::unused1'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('unused1', value, int)
      #  writes the data member int
      #      QCanvasCustomBrushPrivate::CommonUniforms::unused1
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms7unused1',
          value,
      )

    @unused3.SET
    def _setUnused3(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCanvasCustomBrushPrivate::CommonUniforms::unused3'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('unused3', value, int, float)
      #  writes the data member float
      #      QCanvasCustomBrushPrivate::CommonUniforms::unused3
      self.uglySide.call(
          'ritual_set_25QCanvasCustomBrushPrivate14CommonUniforms7unused3',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CommonUniforms:
      """
      Gives a new QCanvasCustomBrushPrivate::CommonUniforms made by Qt's copy
      constructor: a C++ QCanvasCustomBrushPrivate::CommonUniforms of its
      own, which Python owns, holding what this one holds.
      """
      return QCanvasCustomBrushPrivate.CommonUniforms(self)

    def __deepcopy__(self, memo: dict) -> CommonUniforms:
      """As '__copy__': C++ copies a QCanvasCustomBrushPrivate::CommonUniforms whole."""
      return QCanvasCustomBrushPrivate.CommonUniforms(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCanvasCustomBrushPrivate::CommonUniforms::CommonUniforms()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanvascustombrushprivate-commonuniforms.html
      """
      #  QCanvasCustomBrushPrivate::CommonUniforms::CommonUniforms()
      self._noteCreation(
          QCanvasCustomBrushPrivate.CommonUniforms, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN25QCanvasCustomBrushPrivate14CommonUniformsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCanvasCustomBrushPrivate.CommonUniforms,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCanvasCustomBrushPrivate::CommonUniforms::CommonUniforms(const
      QCanvasCustomBrushPrivate::CommonUniforms &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanvascustombrushprivate-commonuniforms.html

      Parameters
      ----------

      other : QCanvasCustomBrushPrivate.CommonUniforms
        Passed on as a value: Qt reads the C++
        QCanvasCustomBrushPrivate::CommonUniforms, which stays Python's own.
      """
      #  QCanvasCustomBrushPrivate::CommonUniforms::CommonUniforms(const
      #      QCanvasCustomBrushPrivate::CommonUniforms &other)
      self._noteCreation(
          QCanvasCustomBrushPrivate.CommonUniforms, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN25QCanvasCustomBrushPrivate14CommonUniformsC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanvasCustomBrush)
  @overload(NoneType)
  def get(
      brush: Optional[QCanvasCustomBrush],
  ) -> Optional[QCanvasCustomBrushPrivate]:
    """
    Calls Qt's 'QCanvasCustomBrushPrivate
    *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush *brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvascustombrushprivate.html#get

    Parameters
    ----------

    brush : Optional[QCanvasCustomBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCanvasCustomBrushPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasCustomBrushPrivate
    #      *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush *brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN25QCanvasCustomBrushPrivate3getEP18QCanvasCustomBrush',
        CuteMixin._addressOf(brush),
    )
    return QCanvasCustomBrushPrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def create(p: Optional[QCanvasCustomBrushPrivate]) -> QCanvasCustomBrush:
    """
    Calls Qt's 'QCanvasCustomBrush
    QCanvasCustomBrushPrivate::create(QCanvasCustomBrushPrivate *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvascustombrushprivate.html#create

    Parameters
    ----------

    p : Optional[QCanvasCustomBrushPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCanvasCustomBrush
      A new cute QCanvasCustomBrush around the copy Qt gave back. Python owns
      it.
    """
    #  QCanvasCustomBrush
    #      QCanvasCustomBrushPrivate::create(QCanvasCustomBrushPrivate *p)
    address = Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN25QCanvasCustomBrushPrivate6createEPS_',
        CuteMixin._addressOf(p),
    )
    from . import QCanvasCustomBrush
    return QCanvasCustomBrush._cuteOwning(address)

  @staticmethod
  @overload(QCanvasBrush)
  def getFromCanvasBrush(brush: QCanvasBrush) -> QCanvasCustomBrush:
    """
    Calls Qt's 'QCanvasCustomBrush
    QCanvasCustomBrushPrivate::getFromCanvasBrush(const QCanvasBrush
    &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvascustombrushprivate.html#getFromCanvasBrush

    Parameters
    ----------

    brush : QCanvasBrush
      Passed on as a value: Qt reads the C++ QCanvasBrush, which stays
      Python's own.

    Returns
    -------

    QCanvasCustomBrush
      A new cute QCanvasCustomBrush around the copy Qt gave back. Python owns
      it.
    """
    #  QCanvasCustomBrush QCanvasCustomBrushPrivate::getFromCanvasBrush(const
    #      QCanvasBrush &brush)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN25QCanvasCustomBrushPrivate18getFromCanvasBrushERK12QCanv'
        'asBrush',
        CuteMixin._valueOf(brush),
    )
    from . import QCanvasCustomBrush
    return QCanvasCustomBrush._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasCustomBrushPrivate'

  #  A C++ QCanvasCustomBrushPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasCustomBrushPrivate'

  #  Qt's '~QCanvasCustomBrushPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCanvasCustomBrushPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QCanvasCustomBrushPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasCustomBrushPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fragmentShader = Field()
  vertexShader = Field()
  timeRunning = Field()
  time = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fragmentShader.GET
  def _getFragmentShader(self) -> QShader:
    """
    Reads Qt's data member 'QShader
    QCanvasCustomBrushPrivate::fragmentShader' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCanvasCustomBrushPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QShader
    #      QCanvasCustomBrushPrivate::fragmentShader
    address = self.uglySide.call(
        'ritual_get_25QCanvasCustomBrushPrivate14fragmentShader',
    )
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @vertexShader.GET
  def _getVertexShader(self) -> QShader:
    """
    Reads Qt's data member 'QShader QCanvasCustomBrushPrivate::vertexShader'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCanvasCustomBrushPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QShader QCanvasCustomBrushPrivate::vertexShader
    address = self.uglySide.call(
        'ritual_get_25QCanvasCustomBrushPrivate12vertexShader',
    )
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @timeRunning.GET
  def _getTimeRunning(self) -> bool:
    """
    Reads Qt's data member 'bool QCanvasCustomBrushPrivate::timeRunning'.
    """
    #  reads the data member bool QCanvasCustomBrushPrivate::timeRunning
    return self.uglySide.call(
        'ritual_get_25QCanvasCustomBrushPrivate11timeRunning',
    )

  @time.GET
  def _getTime(self) -> float:
    """
    Reads Qt's data member 'float QCanvasCustomBrushPrivate::time'.
    """
    #  reads the data member float QCanvasCustomBrushPrivate::time
    return self.uglySide.call('ritual_get_25QCanvasCustomBrushPrivate4time')

  @overload(QCanvasBrushPrivate)
  def equals(self, other: QCanvasBrushPrivate) -> bool:
    """
    Calls Qt's 'bool QCanvasCustomBrushPrivate::equals(const
    QCanvasBrushPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvascustombrushprivate.html#equals

    Parameters
    ----------

    other : QCanvasBrushPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCanvasCustomBrushPrivate::equals(const QCanvasBrushPrivate
    #      &other) const
    ritual = (
        'ritual_ZNK25QCanvasCustomBrushPrivate6equalsERK19QCanvasBrushPriva'
        'te')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QCanvasCustomBrushPrivate6equalsERK19QCanvasBrus'
          'hPrivate')
    return self.uglySide.call(ritual, self._addressOf(other))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def createPaint(self, painter: Optional[QCanvasPainter]) -> QCPaint:
    """
    Calls Qt's 'QCPaint QCanvasCustomBrushPrivate::createPaint(QCanvasPainter
    *painter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvascustombrushprivate.html#createPaint

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCPaint
      A new cute QCPaint around the copy Qt gave back. Python owns it.
    """
    #  QCPaint QCanvasCustomBrushPrivate::createPaint(QCanvasPainter
    #      *painter) const
    ritual = (
        'ritual_ZNK25QCanvasCustomBrushPrivate11createPaintEP14QCanvasPaint'
        'er')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QCanvasCustomBrushPrivate11createPaintEP14QCanva'
          'sPainter')
    address = self.uglySide.call(ritual, self._addressOf(painter))
    from . import QCPaint
    return QCPaint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fragmentShader.SET
  def _setFragmentShader(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader
    QCanvasCustomBrushPrivate::fragmentShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('fragmentShader', value, QShader)
    #  writes the data member QShader
    #      QCanvasCustomBrushPrivate::fragmentShader
    self.uglySide.call(
        'ritual_set_25QCanvasCustomBrushPrivate14fragmentShader',
        self._valueOf(value),
    )

  @vertexShader.SET
  def _setVertexShader(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader
    QCanvasCustomBrushPrivate::vertexShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('vertexShader', value, QShader)
    #  writes the data member QShader QCanvasCustomBrushPrivate::vertexShader
    self.uglySide.call(
        'ritual_set_25QCanvasCustomBrushPrivate12vertexShader',
        self._valueOf(value),
    )

  @timeRunning.SET
  def _setTimeRunning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCanvasCustomBrushPrivate::timeRunning'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('timeRunning', value, bool)
    #  writes the data member bool QCanvasCustomBrushPrivate::timeRunning
    self.uglySide.call(
        'ritual_set_25QCanvasCustomBrushPrivate11timeRunning', value,
    )

  @time.SET
  def _setTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCanvasCustomBrushPrivate::time'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('time', value, int, float)
    #  writes the data member float QCanvasCustomBrushPrivate::time
    self.uglySide.call('ritual_set_25QCanvasCustomBrushPrivate4time', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanvasCustomBrushPrivate:
    """
    Gives a new QCanvasCustomBrushPrivate made by Qt's copy constructor: a
    C++ QCanvasCustomBrushPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QCanvasCustomBrushPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanvasCustomBrushPrivate:
    """As '__copy__': C++ copies a QCanvasCustomBrushPrivate whole."""
    return QCanvasCustomBrushPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasCustomBrushPrivate::QCanvasCustomBrushPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvascustombrushprivate.html
    """
    #  QCanvasCustomBrushPrivate::QCanvasCustomBrushPrivate()
    self._noteCreation(QCanvasCustomBrushPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN25QCanvasCustomBrushPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QCanvasCustomBrushPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasCustomBrushPrivate::QCanvasCustomBrushPrivate(const
    QCanvasCustomBrushPrivate &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvascustombrushprivate.html

    Parameters
    ----------

    a0 : QCanvasCustomBrushPrivate
      Passed on as a value: Qt reads the C++ QCanvasCustomBrushPrivate, which
      stays Python's own.
    """
    #  QCanvasCustomBrushPrivate::QCanvasCustomBrushPrivate(const
    #      QCanvasCustomBrushPrivate &a0)
    self._noteCreation(QCanvasCustomBrushPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN25QCanvasCustomBrushPrivateC1ERKS_',
        self._valueOf(a0),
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

  def clone(self) -> Optional[QCanvasBrushPrivate]:
    """
    Calls Qt's 'QCanvasBrushPrivate *QCanvasCustomBrushPrivate::clone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvascustombrushprivate.html#clone

    Returns
    -------

    Optional[QCanvasBrushPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasBrushPrivate *QCanvasCustomBrushPrivate::clone()
    ritual = 'ritual_ZN25QCanvasCustomBrushPrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QCanvasCustomBrushPrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QCanvasBrushPrivate._cuteAt(address)
