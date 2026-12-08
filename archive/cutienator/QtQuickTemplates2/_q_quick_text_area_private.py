"""
QQuickTextAreaPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicktextarea_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickTextAreaPrivate to be private: it declares the class in a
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
from ..QtCore import Qt
from ..QtQuick import QQuickTextEditPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMarginsF, QRectF
  from ..QtGui import QFont, QPalette
  from ..QtQuick import QQuickFlickable, QQuickGeometryChange, QQuickItem
  from . import QQuickTextArea
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QQuickFlickable = WAIT['QQuickFlickable']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickTextArea = WAIT['QQuickTextArea']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextAreaPrivate(QQuickTextEditPrivate):
  """
  The cute side of Qt's QQuickTextAreaPrivate: a plain Python object standing
  in front of one C++ QQuickTextAreaPrivate.

  It is built on the cute 'QQuickTextEditPrivate', as Qt's
  QQuickTextAreaPrivate is built on Qt's QQuickTextEditPrivate, and has
  everything that class has. Qt's QQuickTextAreaPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickTextAreaPrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickTextAreaPrivate that has a ritual and that
  Python can call so far, 35 names in all: 'q_func', 'get', 'getInset',
  'getTopInset', 'getLeftInset', 'getRightInset', 'getBottomInset',
  'setTopInset', 'setLeftInset', 'setRightInset', 'setBottomInset',
  'resizeBackground', 'resolveFont', 'inheritFont', 'updateFont',
  'setFont_helper', 'updateHoverEnabled', 'attachFlickable',
  'detachFlickable', 'ensureCursorVisible', 'resizeFlickableControl',
  'resizeFlickableContent', 'itemGeometryChanged', 'getImplicitWidth',
  'getImplicitHeight', 'implicitWidthChanged', 'implicitHeightChanged',
  'accessibilityActiveChanged', 'cancelBackground', 'executeBackground',
  'itemImplicitWidthChanged', 'itemImplicitHeightChanged', 'itemDestroyed',
  'defaultPalette', 'setLastFocusChangeReason'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QQuickTextAreaPrivate that Python can read are attributes,
  7 in all: 'hovered', 'explicitHoverEnabled', 'initialized',
  'resizingBackground', 'placeholder', 'placeholderColor', 'flickable'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickTextArea *QQuickTextAreaPrivate::q_func() const': takes
    in Python what 'QQuickTextArea *QQuickTextAreaPrivate::q_func()' takes.
  - Qt's 'QQuickTextAreaPrivate::~QQuickTextAreaPrivate()': the destructor:
    Python never removes a C++ QQuickTextAreaPrivate.

  What has no ritual
  ------------------

  2 of the 39 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on 'non-virtual thunk
  to QQuickTextAreaPrivate.

  What to expect
  --------------

  - The C++ QQuickTextAreaPrivate is created at the first use, not by
    'QQuickTextAreaPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTextAreaPrivate.
  - Each name of Qt's QQuickTextAreaPrivate that has no cute function yet,
    '__init__', 'readOnlyChanged', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQuickTextAreaPrivate, each a class in here
  #  as in C++.

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextAreaPrivate::ExtraData: a plain Python
    object standing in front of one C++ QQuickTextAreaPrivate::ExtraData.

    C++ hands a QQuickTextAreaPrivate::ExtraData around as a copy, so every
    C++ QQuickTextAreaPrivate::ExtraData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickTextAreaPrivate::ExtraData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextAreaPrivate::ExtraData that Python can read are attributes, 11
    in all: 'hasTopInset', 'hasLeftInset', 'hasRightInset', 'hasBottomInset',
    'hasBackgroundWidth', 'hasBackgroundHeight', 'topInset', 'leftInset',
    'rightInset', 'bottomInset', 'requestedFont'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextAreaPrivate::ExtraData::~ExtraData()': the destructor:
      Python removes its C++ QQuickTextAreaPrivate::ExtraData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickTextAreaPrivate::ExtraData is created at the first use,
      not by 'QQuickTextAreaPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextAreaPrivate::ExtraData back gives a copy
      the ritual made for Python, in a new cute
      QQuickTextAreaPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextAreaPrivate::ExtraData'

    #  Qt's '~QQuickTextAreaPrivate::ExtraData()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickTextAreaPrivate::ExtraData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuickTextAreaPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextAreaPrivate::ExtraData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    hasTopInset = Field()
    hasLeftInset = Field()
    hasRightInset = Field()
    hasBottomInset = Field()
    hasBackgroundWidth = Field()
    hasBackgroundHeight = Field()
    topInset = Field()
    leftInset = Field()
    rightInset = Field()
    bottomInset = Field()
    requestedFont = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hasTopInset.GET
    def _getHasTopInset(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasTopInset'.
      """
      #  reads the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasTopInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData11hasTopInset',
      )

    @hasLeftInset.GET
    def _getHasLeftInset(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasLeftInset'.
      """
      #  reads the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasLeftInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData12hasLeftInset',
      )

    @hasRightInset.GET
    def _getHasRightInset(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasRightInset'.
      """
      #  reads the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasRightInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData13hasRightInset',
      )

    @hasBottomInset.GET
    def _getHasBottomInset(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasBottomInset'.
      """
      #  reads the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasBottomInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData14hasBottomInset',
      )

    @hasBackgroundWidth.GET
    def _getHasBackgroundWidth(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasBackgroundWidth'.
      """
      #  reads the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasBackgroundWidth
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData18hasBackgroundWidth',
      )

    @hasBackgroundHeight.GET
    def _getHasBackgroundHeight(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasBackgroundHeight'.
      """
      #  reads the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasBackgroundHeight
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData19hasBackgroundHeigh'
          't',
      )

    @topInset.GET
    def _getTopInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::topInset'.
      """
      #  reads the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::topInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData8topInset',
      )

    @leftInset.GET
    def _getLeftInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::leftInset'.
      """
      #  reads the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::leftInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData9leftInset',
      )

    @rightInset.GET
    def _getRightInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::rightInset'.
      """
      #  reads the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::rightInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData10rightInset',
      )

    @bottomInset.GET
    def _getBottomInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::bottomInset'.
      """
      #  reads the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::bottomInset
      return self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData11bottomInset',
      )

    @requestedFont.GET
    def _getRequestedFont(self) -> QFont:
      """
      Reads Qt's data member 'QFont
      QQuickTextAreaPrivate::ExtraData::requestedFont' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickTextAreaPrivate::ExtraData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFont
      #      QQuickTextAreaPrivate::ExtraData::requestedFont
      address = self.uglySide.call(
          'ritual_get_21QQuickTextAreaPrivate9ExtraData13requestedFont',
      )
      from ..QtGui import QFont
      return QFont._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hasTopInset.SET
    def _setHasTopInset(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasTopInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasTopInset', value, bool)
      #  writes the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasTopInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData11hasTopInset', value,
      )

    @hasLeftInset.SET
    def _setHasLeftInset(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasLeftInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasLeftInset', value, bool)
      #  writes the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasLeftInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData12hasLeftInset',
          value,
      )

    @hasRightInset.SET
    def _setHasRightInset(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasRightInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasRightInset', value, bool)
      #  writes the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasRightInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData13hasRightInset',
          value,
      )

    @hasBottomInset.SET
    def _setHasBottomInset(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasBottomInset'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasBottomInset', value, bool)
      #  writes the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasBottomInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData14hasBottomInset',
          value,
      )

    @hasBackgroundWidth.SET
    def _setHasBackgroundWidth(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasBackgroundWidth'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasBackgroundWidth', value, bool)
      #  writes the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasBackgroundWidth
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData18hasBackgroundWidth',
          value,
      )

    @hasBackgroundHeight.SET
    def _setHasBackgroundHeight(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextAreaPrivate::ExtraData::hasBackgroundHeight'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasBackgroundHeight', value, bool)
      #  writes the data member bool
      #      QQuickTextAreaPrivate::ExtraData::hasBackgroundHeight
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData19hasBackgroundHeigh'
          't',
          value,
      )

    @topInset.SET
    def _setTopInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::topInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::topInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData8topInset', value,
      )

    @leftInset.SET
    def _setLeftInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::leftInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('leftInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::leftInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData9leftInset', value,
      )

    @rightInset.SET
    def _setRightInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::rightInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rightInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::rightInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData10rightInset', value,
      )

    @bottomInset.SET
    def _setBottomInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextAreaPrivate::ExtraData::bottomInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextAreaPrivate::ExtraData::bottomInset
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData11bottomInset', value,
      )

    @requestedFont.SET
    def _setRequestedFont(self, value: QFont) -> None:
      """
      Writes Qt's data member 'QFont
      QQuickTextAreaPrivate::ExtraData::requestedFont'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QFont
      if not isinstance(value, QFont):
        raise TypeException('requestedFont', value, QFont)
      #  writes the data member QFont
      #      QQuickTextAreaPrivate::ExtraData::requestedFont
      self.uglySide.call(
          'ritual_set_21QQuickTextAreaPrivate9ExtraData13requestedFont',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraData:
      """
      Gives a new QQuickTextAreaPrivate::ExtraData made by Qt's copy
      constructor: a C++ QQuickTextAreaPrivate::ExtraData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickTextAreaPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickTextAreaPrivate::ExtraData whole."""
      return QQuickTextAreaPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextAreaPrivate::ExtraData::ExtraData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextareaprivate-extradata.html#ExtraData
      """
      #  QQuickTextAreaPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickTextAreaPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuickTemplates2',
              'ritual_ZN21QQuickTextAreaPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextAreaPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextAreaPrivate::ExtraData::ExtraData(const
      QQuickTextAreaPrivate::ExtraData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextareaprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QQuickTextAreaPrivate.ExtraData
        Passed on as a value: Qt reads the C++
        QQuickTextAreaPrivate::ExtraData, which stays Python's own.
      """
      #  QQuickTextAreaPrivate::ExtraData::ExtraData(const
      #      QQuickTextAreaPrivate::ExtraData &other)
      self._noteCreation(
          QQuickTextAreaPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuickTemplates2',
              'ritual_ZN21QQuickTextAreaPrivate9ExtraDataC1ERKS0_',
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
  @overload(QQuickTextArea)
  @overload(NoneType)
  def get(item: Optional[QQuickTextArea]) -> Optional[QQuickTextAreaPrivate]:
    """
    Calls Qt's 'QQuickTextAreaPrivate
    *QQuickTextAreaPrivate::get(QQuickTextArea *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextareaprivate.html#get

    Parameters
    ----------

    item : Optional[QQuickTextArea]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickTextAreaPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextAreaPrivate *QQuickTextAreaPrivate::get(QQuickTextArea
    #      *item)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickTextAreaPrivate3getEP14QQuickTextArea',
        CuteMixin._addressOf(item),
    )
    return QQuickTextAreaPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextAreaPrivate'

  #  A C++ QQuickTextAreaPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTextAreaPrivate'

  #  The functions Qt calls itself that QQuickTextAreaPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN21QQuickTextAreaPrivate19itemGeometryChangedEP10QQuickItem20'
           'QQuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'itemImplicitWidthChanged': (
          ('_ZN21QQuickTextAreaPrivate24itemImplicitWidthChangedEP10QQuickI'
           'tem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemImplicitHeightChanged': (
          ('_ZN21QQuickTextAreaPrivate25itemImplicitHeightChangedEP10QQuick'
           'Item',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemDestroyed': (
          ('_ZN21QQuickTextAreaPrivate13itemDestroyedEP10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'defaultPalette': (
          ('_ZNK21QQuickTextAreaPrivate14defaultPaletteEv',
           ('address', 'value', 'QtGui:QPalette'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextAreaPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  hovered = Field()
  explicitHoverEnabled = Field()
  initialized = Field()
  resizingBackground = Field()
  placeholder = Field()
  placeholderColor = Field()
  flickable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hovered.GET
  def _getHovered(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextAreaPrivate::hovered'.
    """
    #  reads the data member bool QQuickTextAreaPrivate::hovered
    return self.uglySide.call('ritual_get_21QQuickTextAreaPrivate7hovered')

  @explicitHoverEnabled.GET
  def _getExplicitHoverEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextAreaPrivate::explicitHoverEnabled'.
    """
    #  reads the data member bool QQuickTextAreaPrivate::explicitHoverEnabled
    return self.uglySide.call(
        'ritual_get_21QQuickTextAreaPrivate20explicitHoverEnabled',
    )

  @initialized.GET
  def _getInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextAreaPrivate::initialized'.
    """
    #  reads the data member bool QQuickTextAreaPrivate::initialized
    return self.uglySide.call(
        'ritual_get_21QQuickTextAreaPrivate11initialized',
    )

  @resizingBackground.GET
  def _getResizingBackground(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextAreaPrivate::resizingBackground'.
    """
    #  reads the data member bool QQuickTextAreaPrivate::resizingBackground
    return self.uglySide.call(
        'ritual_get_21QQuickTextAreaPrivate18resizingBackground',
    )

  @placeholder.GET
  def _getPlaceholder(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextAreaPrivate::placeholder'.
    """
    #  reads the data member QString QQuickTextAreaPrivate::placeholder
    return self.uglySide.call(
        'ritual_get_21QQuickTextAreaPrivate11placeholder',
    )

  @placeholderColor.GET
  def _getPlaceholderColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextAreaPrivate::placeholderColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextAreaPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextAreaPrivate::placeholderColor
    address = self.uglySide.call(
        'ritual_get_21QQuickTextAreaPrivate16placeholderColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @flickable.GET
  def _getFlickable(self) -> Optional[QQuickFlickable]:
    """
    Reads Qt's data member 'QQuickFlickable *
    QQuickTextAreaPrivate::flickable'.
    """
    #  reads the data member QQuickFlickable *
    #      QQuickTextAreaPrivate::flickable
    address = self.uglySide.call(
        'ritual_get_21QQuickTextAreaPrivate9flickable',
    )
    from ..QtQuick import QQuickFlickable
    return QQuickFlickable._cuteAt(address)

  def getInset(self) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF QQuickTextAreaPrivate::getInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#getInset

    Returns
    -------

    QMarginsF
      A new cute QMarginsF around the copy Qt gave back. Python owns it.
    """
    #  QMarginsF QQuickTextAreaPrivate::getInset() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickTextAreaPrivate8getInsetEv',
    )
    from ..QtCore import QMarginsF
    return QMarginsF._cuteOwning(address)

  def getTopInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextAreaPrivate::getTopInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#getTopInset
    """
    #  qreal QQuickTextAreaPrivate::getTopInset() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickTextAreaPrivate11getTopInsetEv',
    )

  def getLeftInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextAreaPrivate::getLeftInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#getLeftInset
    """
    #  qreal QQuickTextAreaPrivate::getLeftInset() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickTextAreaPrivate12getLeftInsetEv',
    )

  def getRightInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextAreaPrivate::getRightInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#getRightInset
    """
    #  qreal QQuickTextAreaPrivate::getRightInset() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickTextAreaPrivate13getRightInsetEv',
    )

  def getBottomInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextAreaPrivate::getBottomInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#getBottomInset
    """
    #  qreal QQuickTextAreaPrivate::getBottomInset() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickTextAreaPrivate14getBottomInsetEv',
    )

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextAreaPrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#getImplicitWidth
    """
    #  qreal QQuickTextAreaPrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK21QQuickTextAreaPrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QQuickTextAreaPrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  def getImplicitHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextAreaPrivate::getImplicitHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#getImplicitHeight
    """
    #  qreal QQuickTextAreaPrivate::getImplicitHeight() const
    ritual = 'ritual_ZNK21QQuickTextAreaPrivate17getImplicitHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QQuickTextAreaPrivate17getImplicitHeightEv'
    return self.uglySide.call(ritual)

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickTextAreaPrivate::defaultPalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickTextAreaPrivate::defaultPalette() const
    ritual = 'ritual_ZNK21QQuickTextAreaPrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QQuickTextAreaPrivate14defaultPaletteEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hovered.SET
  def _setHovered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextAreaPrivate::hovered'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hovered', value, bool)
    #  writes the data member bool QQuickTextAreaPrivate::hovered
    self.uglySide.call('ritual_set_21QQuickTextAreaPrivate7hovered', value)

  @explicitHoverEnabled.SET
  def _setExplicitHoverEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextAreaPrivate::explicitHoverEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitHoverEnabled', value, bool)
    #  writes the data member bool
    #      QQuickTextAreaPrivate::explicitHoverEnabled
    self.uglySide.call(
        'ritual_set_21QQuickTextAreaPrivate20explicitHoverEnabled', value,
    )

  @initialized.SET
  def _setInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextAreaPrivate::initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initialized', value, bool)
    #  writes the data member bool QQuickTextAreaPrivate::initialized
    self.uglySide.call(
        'ritual_set_21QQuickTextAreaPrivate11initialized', value,
    )

  @resizingBackground.SET
  def _setResizingBackground(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextAreaPrivate::resizingBackground'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resizingBackground', value, bool)
    #  writes the data member bool QQuickTextAreaPrivate::resizingBackground
    self.uglySide.call(
        'ritual_set_21QQuickTextAreaPrivate18resizingBackground', value,
    )

  @placeholder.SET
  def _setPlaceholder(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextAreaPrivate::placeholder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('placeholder', value, str)
    #  writes the data member QString QQuickTextAreaPrivate::placeholder
    self.uglySide.call(
        'ritual_set_21QQuickTextAreaPrivate11placeholder', value,
    )

  @placeholderColor.SET
  def _setPlaceholderColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextAreaPrivate::placeholderColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('placeholderColor', value, QColor)
    #  writes the data member QColor QQuickTextAreaPrivate::placeholderColor
    self.uglySide.call(
        'ritual_set_21QQuickTextAreaPrivate16placeholderColor',
        self._valueOf(value),
    )

  @flickable.SET
  def _setFlickable(self, value: QQuickFlickable) -> None:
    """
    Writes Qt's data member 'QQuickFlickable *
    QQuickTextAreaPrivate::flickable'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickFlickable
    if not isinstance(value, (QQuickFlickable, NoneType)):
      raise TypeException('flickable', value, QQuickFlickable, NoneType)
    #  writes the data member QQuickFlickable *
    #      QQuickTextAreaPrivate::flickable
    self.uglySide.call(
        'ritual_set_21QQuickTextAreaPrivate9flickable',
        self._addressOf(value),
    )

  @overload(float)
  @overload(float, bool)
  def setTopInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::setTopInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#setTopInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextAreaPrivate::setTopInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate11setTopInsetEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setLeftInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::setLeftInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#setLeftInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextAreaPrivate::setLeftInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate12setLeftInsetEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setRightInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::setRightInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#setRightInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextAreaPrivate::setRightInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate13setRightInsetEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setBottomInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::setBottomInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#setBottomInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextAreaPrivate::setBottomInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate14setBottomInsetEdb', value, reset,
    )

  @overload(QFont)
  def setFont_helper(self, font: QFont) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::setFont_helper(const QFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#setFont_helper

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickTextAreaPrivate::setFont_helper(const QFont &font)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate14setFont_helperERK5QFont',
        self._valueOf(font),
    )

  @overload(Qt.FocusReason)
  def setLastFocusChangeReason(self, reason: Qt.FocusReason) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextAreaPrivate::setLastFocusChangeReason(Qt::FocusReason reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html

    Parameters
    ----------

    reason : Qt.FocusReason
      Passed on as its number.
    """
    #  bool QQuickTextAreaPrivate::setLastFocusChangeReason(Qt::FocusReason
    #      reason)
    ritual = (
        'ritual_ZN21QQuickTextAreaPrivate24setLastFocusChangeReasonEN2Qt11F'
        'ocusReasonE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextAreaPrivate24setLastFocusChangeReasonEN'
          '2Qt11FocusReasonE')
    return self.uglySide.call(ritual, reason.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickTextAreaPrivate::QQuickTextAreaPrivate()': leans on
    'non-virtual thunk to QQuickTextAreaPrivate::defaultPalette() const',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextAreaPrivate.__init__' has no cute function yet. Qt's "
        "'QQuickTextAreaPrivate::QQuickTextAreaPrivate()': leans on "
        "'non-virtual thunk to QQuickTextAreaPrivate::defaultPalette() "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QQuickTextArea]:
    """
    Calls Qt's 'QQuickTextArea *QQuickTextAreaPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextareaprivate.html#q_func

    Returns
    -------

    Optional[QQuickTextArea]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextArea *QQuickTextAreaPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQuickTextAreaPrivate6q_funcEv')
    from . import QQuickTextArea
    return QQuickTextArea._cuteAt(address)

  def resizeBackground(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::resizeBackground()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#resizeBackground
    """
    #  void QQuickTextAreaPrivate::resizeBackground()
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate16resizeBackgroundEv',
    )

  def resolveFont(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::resolveFont()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#resolveFont
    """
    #  void QQuickTextAreaPrivate::resolveFont()
    self.uglySide.call('ritual_ZN21QQuickTextAreaPrivate11resolveFontEv')

  @overload(QFont)
  def inheritFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::inheritFont(const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#inheritFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickTextAreaPrivate::inheritFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate11inheritFontERK5QFont',
        self._valueOf(font),
    )

  @overload(QFont)
  def updateFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::updateFont(const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#updateFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickTextAreaPrivate::updateFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate10updateFontERK5QFont',
        self._valueOf(font),
    )

  @overload(bool, bool)
  def updateHoverEnabled(self, h: bool, e: bool) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::updateHoverEnabled(bool h, bool
    e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#updateHoverEnabled

    Parameters
    ----------

    h : bool
      Passed on as it is.

    e : bool
      Passed on as it is.
    """
    #  void QQuickTextAreaPrivate::updateHoverEnabled(bool h, bool e)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate18updateHoverEnabledEbb', h, e,
    )

  @overload(QQuickFlickable)
  @overload(NoneType)
  def attachFlickable(self, flickable: Optional[QQuickFlickable]) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::attachFlickable(QQuickFlickable
    *flickable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#attachFlickable

    Parameters
    ----------

    flickable : Optional[QQuickFlickable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextAreaPrivate::attachFlickable(QQuickFlickable
    #      *flickable)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate15attachFlickableEP15QQuickFlickab'
        'le',
        self._addressOf(flickable),
    )

  def detachFlickable(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::detachFlickable()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#detachFlickable
    """
    #  void QQuickTextAreaPrivate::detachFlickable()
    self.uglySide.call('ritual_ZN21QQuickTextAreaPrivate15detachFlickableEv')

  def ensureCursorVisible(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::ensureCursorVisible()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#ensureCursorVisible
    """
    #  void QQuickTextAreaPrivate::ensureCursorVisible()
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate19ensureCursorVisibleEv',
    )

  def resizeFlickableControl(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::resizeFlickableControl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#resizeFlickableControl
    """
    #  void QQuickTextAreaPrivate::resizeFlickableControl()
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate22resizeFlickableControlEv',
    )

  def resizeFlickableContent(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::resizeFlickableContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#resizeFlickableContent
    """
    #  void QQuickTextAreaPrivate::resizeFlickableContent()
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate22resizeFlickableContentEv',
    )

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      diff: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &diff)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    diff : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickTextAreaPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &diff)
    ritual = (
        'ritual_ZN21QQuickTextAreaPrivate19itemGeometryChangedEP10QQuickIte'
        'm20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextAreaPrivate19itemGeometryChangedEP10QQu'
          'ickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change), self._valueOf(diff),
    )

  def implicitWidthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::implicitWidthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#implicitWidthChanged
    """
    #  void QQuickTextAreaPrivate::implicitWidthChanged()
    ritual = 'ritual_ZN21QQuickTextAreaPrivate20implicitWidthChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickTextAreaPrivate20implicitWidthChangedEv'
    self.uglySide.call(ritual)

  def implicitHeightChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::implicitHeightChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#implicitHeightChanged
    """
    #  void QQuickTextAreaPrivate::implicitHeightChanged()
    ritual = 'ritual_ZN21QQuickTextAreaPrivate21implicitHeightChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextAreaPrivate21implicitHeightChangedEv')
    self.uglySide.call(ritual)

  @overload(bool)
  def accessibilityActiveChanged(self, active: bool) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::accessibilityActiveChanged(bool
    active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QQuickTextAreaPrivate::accessibilityActiveChanged(bool active)
    ritual = 'ritual_ZN21QQuickTextAreaPrivate26accessibilityActiveChangedEb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextAreaPrivate26accessibilityActiveChanged'
          'Eb')
    self.uglySide.call(ritual, active)

  def cancelBackground(self) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::cancelBackground()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#cancelBackground
    """
    #  void QQuickTextAreaPrivate::cancelBackground()
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate16cancelBackgroundEv',
    )

  @overload()
  @overload(bool)
  def executeBackground(self, complete: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::executeBackground(bool
    complete)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#executeBackground

    Parameters
    ----------

    complete : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextAreaPrivate::executeBackground(bool complete)
    self.uglySide.call(
        'ritual_ZN21QQuickTextAreaPrivate17executeBackgroundEb', complete,
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickTextAreaPrivate::itemImplicitWidthChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextAreaPrivate::itemImplicitWidthChanged(QQuickItem *item)
    ritual = (
        'ritual_ZN21QQuickTextAreaPrivate24itemImplicitWidthChangedEP10QQui'
        'ckItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextAreaPrivate24itemImplicitWidthChangedEP'
          '10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickTextAreaPrivate::itemImplicitHeightChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextAreaPrivate::itemImplicitHeightChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN21QQuickTextAreaPrivate25itemImplicitHeightChangedEP10QQu'
        'ickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextAreaPrivate25itemImplicitHeightChangedE'
          'P10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickTextAreaPrivate::itemDestroyed(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextareaprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextAreaPrivate::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN21QQuickTextAreaPrivate13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextAreaPrivate13itemDestroyedEP10QQuickIte'
          'm')
    self.uglySide.call(ritual, self._addressOf(item))

  @staticmethod
  def readOnlyChanged(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextAreaPrivate::readOnlyChanged(bool isReadOnly)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QQuickTextAreaPrivate.readOnlyChanged' has no cute function yet. "
        "Qt's 'void QQuickTextAreaPrivate::readOnlyChanged(bool "
        "isReadOnly)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
