"""
QLottieTextLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qlottietextlayer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QLottieTextLayer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QLottieBase, QLottieLayer
from ..QtCore import QList, QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QLottieRenderer
  from ..QtCore import QJsonObject
  from ..QtGui import QPainterPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonObject = WAIT['QJsonObject']
  QLottieRenderer = WAIT['QLottieRenderer']


class QLottieTextLayer(QLottieLayer):
  """
  The cute side of Qt's QLottieTextLayer: a plain Python object standing in
  front of one C++ QLottieTextLayer.

  It is built on the cute 'QLottieLayer', as Qt's QLottieTextLayer is built
  on Qt's QLottieLayer, and has everything that class has.

  C++ hands a QLottieTextLayer around as a copy, so every C++
  QLottieTextLayer behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLottieTextLayer that has a ritual and that Python
  can call so far, 6 names in all: 'clone', 'render', 'parse',
  'textDocument', 'setCharData', 'buildGlyphPaths'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QLottieTextLayer that Python can read are attributes, 1 in all:
  'm_textDocument'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLottieTextLayer::~QLottieTextLayer()': the destructor: Python
    removes its C++ QLottieTextLayer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLottieTextLayer is created at the first use, not by
    'QLottieTextLayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLottieTextLayer back gives a copy the ritual made
    for Python, in a new cute QLottieTextLayer.
  """

  #  The classes Qt writes inside QLottieTextLayer, each a class in here as
  #  in C++.

  class CharInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLottieTextLayer::CharInfo: a plain Python object
    standing in front of one C++ QLottieTextLayer::CharInfo.

    C++ hands a QLottieTextLayer::CharInfo around as a copy, so every C++
    QLottieTextLayer::CharInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QLottieTextLayer::CharInfo yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QLottieTextLayer::CharInfo that Python can read are attributes, 2 in all:
    'advanceWidth', 'glyphPath'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLottieTextLayer::CharInfo::~CharInfo()': the destructor: Python
      removes its C++ QLottieTextLayer::CharInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QLottieTextLayer::CharInfo is created at the first use, not by
      'QLottieTextLayer::CharInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLottieTextLayer::CharInfo back gives a copy the
      ritual made for Python, in a new cute QLottieTextLayer::CharInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLottieTextLayer::CharInfo'

    #  Qt's '~QLottieTextLayer::CharInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QLottieTextLayer::CharInfo behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QLottieTextLayer8CharInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLottieTextLayer::CharInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    advanceWidth = Field()
    glyphPath = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @advanceWidth.GET
    def _getAdvanceWidth(self) -> float:
      """
      Reads Qt's data member 'qreal
      QLottieTextLayer::CharInfo::advanceWidth'.
      """
      #  reads the data member qreal QLottieTextLayer::CharInfo::advanceWidth
      return self.uglySide.call(
          'ritual_get_16QLottieTextLayer8CharInfo12advanceWidth',
      )

    @glyphPath.GET
    def _getGlyphPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      QLottieTextLayer::CharInfo::glyphPath' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QLottieTextLayer::CharInfo. It keeps this object alive while it is
      held.
      """
      #  reads the data member QPainterPath
      #      QLottieTextLayer::CharInfo::glyphPath
      address = self.uglySide.call(
          'ritual_get_16QLottieTextLayer8CharInfo9glyphPath',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @advanceWidth.SET
    def _setAdvanceWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QLottieTextLayer::CharInfo::advanceWidth'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('advanceWidth', value, int, float)
      #  writes the data member qreal
      #      QLottieTextLayer::CharInfo::advanceWidth
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer8CharInfo12advanceWidth', value,
      )

    @glyphPath.SET
    def _setGlyphPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      QLottieTextLayer::CharInfo::glyphPath'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('glyphPath', value, QPainterPath)
      #  writes the data member QPainterPath
      #      QLottieTextLayer::CharInfo::glyphPath
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer8CharInfo9glyphPath',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CharInfo:
      """
      Gives a new QLottieTextLayer::CharInfo made by Qt's copy constructor: a
      C++ QLottieTextLayer::CharInfo of its own, which Python owns, holding
      what this one holds.
      """
      return QLottieTextLayer.CharInfo(self)

    def __deepcopy__(self, memo: dict) -> CharInfo:
      """As '__copy__': C++ copies a QLottieTextLayer::CharInfo whole."""
      return QLottieTextLayer.CharInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLottieTextLayer::CharInfo::CharInfo()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottietextlayer-charinfo.html#CharInfo
      """
      #  QLottieTextLayer::CharInfo::CharInfo()
      self._noteCreation(QLottieTextLayer.CharInfo, lambda: Rituals.callFrom(
          'QtLottie', 'ritual_ZN16QLottieTextLayer8CharInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QLottieTextLayer.CharInfo) -> None:
      """
      Notes what was given, for Qt's
      'QLottieTextLayer::CharInfo::CharInfo(const QLottieTextLayer::CharInfo
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottietextlayer-charinfo.html#CharInfo

      Parameters
      ----------

      other : QLottieTextLayer.CharInfo
        Passed on as a value: Qt reads the C++ QLottieTextLayer::CharInfo,
        which stays Python's own.
      """
      #  QLottieTextLayer::CharInfo::CharInfo(const
      #      QLottieTextLayer::CharInfo &other)
      self._noteCreation(QLottieTextLayer.CharInfo, lambda: Rituals.callFrom(
          'QtLottie', 'ritual_ZN16QLottieTextLayer8CharInfoC1ERKS0_',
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

  class TextDocument(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLottieTextLayer::TextDocument: a plain Python
    object standing in front of one C++ QLottieTextLayer::TextDocument.

    C++ hands a QLottieTextLayer::TextDocument around as a copy, so every C++
    QLottieTextLayer::TextDocument behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QLottieTextLayer::TextDocument yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLottieTextLayer::TextDocument that Python can read are attributes, 6 in
    all: 'text', 'fontFamily', 'fontSize', 'fillColor', 'justification',
    'tracking'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLottieTextLayer::TextDocument::~TextDocument()': the destructor:
      Python removes its C++ QLottieTextLayer::TextDocument by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QLottieTextLayer::TextDocument is created at the first use, not
      by 'QLottieTextLayer::TextDocument(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLottieTextLayer::TextDocument back gives a copy
      the ritual made for Python, in a new cute
      QLottieTextLayer::TextDocument.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLottieTextLayer::TextDocument'

    #  Qt's '~QLottieTextLayer::TextDocument()'. Naming it makes this a value
    #  class: Python owns every C++ QLottieTextLayer::TextDocument behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QLottieTextLayer12TextDocumentD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLottieTextLayer::TextDocument, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    text = Field()
    fontFamily = Field()
    fontSize = Field()
    fillColor = Field()
    justification = Field()
    tracking = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.GET
    def _getText(self) -> str:
      """
      Reads Qt's data member 'QString QLottieTextLayer::TextDocument::text'.
      """
      #  reads the data member QString QLottieTextLayer::TextDocument::text
      return self.uglySide.call(
          'ritual_get_16QLottieTextLayer12TextDocument4text',
      )

    @fontFamily.GET
    def _getFontFamily(self) -> str:
      """
      Reads Qt's data member 'QString
      QLottieTextLayer::TextDocument::fontFamily'.
      """
      #  reads the data member QString
      #      QLottieTextLayer::TextDocument::fontFamily
      return self.uglySide.call(
          'ritual_get_16QLottieTextLayer12TextDocument10fontFamily',
      )

    @fontSize.GET
    def _getFontSize(self) -> float:
      """
      Reads Qt's data member 'qreal
      QLottieTextLayer::TextDocument::fontSize'.
      """
      #  reads the data member qreal QLottieTextLayer::TextDocument::fontSize
      return self.uglySide.call(
          'ritual_get_16QLottieTextLayer12TextDocument8fontSize',
      )

    @fillColor.GET
    def _getFillColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QLottieTextLayer::TextDocument::fillColor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QLottieTextLayer::TextDocument. It keeps this object alive while it is
      held.
      """
      #  reads the data member QColor
      #      QLottieTextLayer::TextDocument::fillColor
      address = self.uglySide.call(
          'ritual_get_16QLottieTextLayer12TextDocument9fillColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @justification.GET
    def _getJustification(self) -> int:
      """
      Reads Qt's data member 'int
      QLottieTextLayer::TextDocument::justification'.
      """
      #  reads the data member int
      #      QLottieTextLayer::TextDocument::justification
      return self.uglySide.call(
          'ritual_get_16QLottieTextLayer12TextDocument13justification',
      )

    @tracking.GET
    def _getTracking(self) -> float:
      """
      Reads Qt's data member 'qreal
      QLottieTextLayer::TextDocument::tracking'.
      """
      #  reads the data member qreal QLottieTextLayer::TextDocument::tracking
      return self.uglySide.call(
          'ritual_get_16QLottieTextLayer12TextDocument8tracking',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.SET
    def _setText(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QLottieTextLayer::TextDocument::text'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('text', value, str)
      #  writes the data member QString QLottieTextLayer::TextDocument::text
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer12TextDocument4text', value,
      )

    @fontFamily.SET
    def _setFontFamily(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QLottieTextLayer::TextDocument::fontFamily'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('fontFamily', value, str)
      #  writes the data member QString
      #      QLottieTextLayer::TextDocument::fontFamily
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer12TextDocument10fontFamily', value,
      )

    @fontSize.SET
    def _setFontSize(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QLottieTextLayer::TextDocument::fontSize'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('fontSize', value, int, float)
      #  writes the data member qreal
      #      QLottieTextLayer::TextDocument::fontSize
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer12TextDocument8fontSize', value,
      )

    @fillColor.SET
    def _setFillColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QLottieTextLayer::TextDocument::fillColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('fillColor', value, QColor)
      #  writes the data member QColor
      #      QLottieTextLayer::TextDocument::fillColor
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer12TextDocument9fillColor',
          self._valueOf(value),
      )

    @justification.SET
    def _setJustification(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QLottieTextLayer::TextDocument::justification'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('justification', value, int)
      #  writes the data member int
      #      QLottieTextLayer::TextDocument::justification
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer12TextDocument13justification',
          value,
      )

    @tracking.SET
    def _setTracking(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QLottieTextLayer::TextDocument::tracking'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('tracking', value, int, float)
      #  writes the data member qreal
      #      QLottieTextLayer::TextDocument::tracking
      self.uglySide.call(
          'ritual_set_16QLottieTextLayer12TextDocument8tracking', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextDocument:
      """
      Gives a new QLottieTextLayer::TextDocument made by Qt's copy
      constructor: a C++ QLottieTextLayer::TextDocument of its own, which
      Python owns, holding what this one holds.
      """
      return QLottieTextLayer.TextDocument(self)

    def __deepcopy__(self, memo: dict) -> TextDocument:
      """As '__copy__': C++ copies a QLottieTextLayer::TextDocument whole."""
      return QLottieTextLayer.TextDocument(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLottieTextLayer::TextDocument::TextDocument()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottietextlayer-textdocument.html#TextDocument
      """
      #  QLottieTextLayer::TextDocument::TextDocument()
      self._noteCreation(
          QLottieTextLayer.TextDocument, lambda: Rituals.callFrom(
              'QtLottie', 'ritual_ZN16QLottieTextLayer12TextDocumentC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLottieTextLayer.TextDocument) -> None:
      """
      Notes what was given, for Qt's
      'QLottieTextLayer::TextDocument::TextDocument(const
      QLottieTextLayer::TextDocument &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlottietextlayer-textdocument.html#TextDocument

      Parameters
      ----------

      other : QLottieTextLayer.TextDocument
        Passed on as a value: Qt reads the C++
        QLottieTextLayer::TextDocument, which stays Python's own.
      """
      #  QLottieTextLayer::TextDocument::TextDocument(const
      #      QLottieTextLayer::TextDocument &other)
      self._noteCreation(
          QLottieTextLayer.TextDocument, lambda: Rituals.callFrom(
              'QtLottie',
              'ritual_ZN16QLottieTextLayer12TextDocumentC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLottieTextLayer'

  #  Qt's '~QLottieTextLayer()'. Naming it makes this a value class: Python
  #  owns every C++ QLottieTextLayer behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QLottieTextLayerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLottieTextLayer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_textDocument = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textDocument.GET
  def _getM_textDocument(self) -> TextDocument:
    """
    Reads Qt's data member 'QLottieTextLayer::TextDocument
    QLottieTextLayer::m_textDocument' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QLottieTextLayer. It keeps this object alive while it is held.
    """
    #  reads the data member TextDocument QLottieTextLayer::m_textDocument
    address = self.uglySide.call(
        'ritual_get_16QLottieTextLayer14m_textDocument',
    )
    return QLottieTextLayer.TextDocument._cuteInside(address, self)

  def clone(self) -> Optional[QLottieBase]:
    """
    Calls Qt's 'QLottieBase *QLottieTextLayer::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottietextlayer.html#clone

    Returns
    -------

    Optional[QLottieBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBase *QLottieTextLayer::clone() const
    ritual = 'ritual_ZNK16QLottieTextLayer5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QLottieTextLayer5cloneEv'
    address = self.uglySide.call(ritual)
    return QLottieBase._cuteAt(address)

  def textDocument(self) -> TextDocument:
    """
    Calls Qt's 'const TextDocument &QLottieTextLayer::textDocument() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottietextlayer.html#textDocument

    Returns
    -------

    TextDocument
      A new cute QLottieTextLayer::TextDocument around the copy Qt gave back.
      Python owns it.
    """
    #  const TextDocument &QLottieTextLayer::textDocument() const
    address = self.uglySide.call(
        'ritual_ZNK16QLottieTextLayer12textDocumentEv',
    )
    return QLottieTextLayer.TextDocument._cuteOwning(address)

  def buildGlyphPaths(self) -> QList[QPainterPath]:
    """
    Calls Qt's 'QList<QPainterPath> QLottieTextLayer::buildGlyphPaths()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottietextlayer.html#buildGlyphPaths

    Returns
    -------

    QList[QPainterPath]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPainterPath> QLottieTextLayer::buildGlyphPaths() const
    address = self.uglySide.call(
        'ritual_ZNK16QLottieTextLayer15buildGlyphPathsEv',
    )
    from ..QtGui import QPainterPath
    return QList[QPainterPath]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textDocument.SET
  def _setM_textDocument(self, value: TextDocument) -> None:
    """
    Writes Qt's data member 'QLottieTextLayer::TextDocument
    QLottieTextLayer::m_textDocument'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLottieTextLayer.TextDocument):
      raise TypeException(
          'm_textDocument', value, QLottieTextLayer.TextDocument)
    #  writes the data member TextDocument QLottieTextLayer::m_textDocument
    self.uglySide.call(
        'ritual_set_16QLottieTextLayer14m_textDocument',
        self._valueOf(value),
    )

  @overload(QMap[str, QJsonObject])
  def setCharData(self, chars: QMap[str, QJsonObject]) -> None:
    """
    Calls Qt's 'void QLottieTextLayer::setCharData(const QMap<QString,
    QJsonObject> &chars)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottietextlayer.html#setCharData

    Parameters
    ----------

    chars : QMap[str, QJsonObject]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QLottieTextLayer::setCharData(const QMap<QString, QJsonObject>
    #      &chars)
    self.uglySide.call(
        'ritual_ZN16QLottieTextLayer11setCharDataERK4QMapI7QString11QJsonOb'
        'jectE',
        self._valueOf(chars),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLottieTextLayer:
    """
    Gives a new QLottieTextLayer made by Qt's copy constructor: a C++
    QLottieTextLayer of its own, which Python owns, holding what this one
    holds.
    """
    return QLottieTextLayer(self)

  def __deepcopy__(self, memo: dict) -> QLottieTextLayer:
    """As '__copy__': C++ copies a QLottieTextLayer whole."""
    return QLottieTextLayer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLottieTextLayer::QLottieTextLayer()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottietextlayer.html#QLottieTextLayer
    """
    #  QLottieTextLayer::QLottieTextLayer()
    self._noteCreation(QLottieTextLayer, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN16QLottieTextLayerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLottieTextLayer) -> None:
    """
    Notes what was given, for Qt's 'QLottieTextLayer::QLottieTextLayer(const
    QLottieTextLayer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottietextlayer.html#QLottieTextLayer

    Parameters
    ----------

    other : QLottieTextLayer
      Passed on as a value: Qt reads the C++ QLottieTextLayer, which stays
      Python's own.
    """
    #  QLottieTextLayer::QLottieTextLayer(const QLottieTextLayer &other)
    self._noteCreation(QLottieTextLayer, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN16QLottieTextLayerC1ERKS_',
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

  @overload(QLottieRenderer)
  def render(self, renderer: QLottieRenderer) -> None:
    """
    Calls Qt's 'void QLottieTextLayer::render(QLottieRenderer &renderer)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottietextlayer.html#render

    Parameters
    ----------

    renderer : QLottieRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieTextLayer::render(QLottieRenderer &renderer) const
    ritual = 'ritual_ZNK16QLottieTextLayer6renderER15QLottieRenderer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QLottieTextLayer6renderER15QLottieRenderer'
    self.uglySide.call(ritual, self._addressOf(renderer))

  @overload(QJsonObject)
  def parse(self, definition: QJsonObject) -> int:
    """
    Calls Qt's 'int QLottieTextLayer::parse(const QJsonObject &definition)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottietextlayer.html#parse

    Parameters
    ----------

    definition : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  int QLottieTextLayer::parse(const QJsonObject &definition)
    ritual = 'ritual_ZN16QLottieTextLayer5parseERK11QJsonObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QLottieTextLayer5parseERK11QJsonObject'
    return self.uglySide.call(ritual, self._valueOf(definition))
