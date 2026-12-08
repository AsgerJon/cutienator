"""
QQuickTextFieldPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicktextfield_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickTextFieldPrivate to be private: it declares the class in a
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
from ..QtQuick import QQuickItemChangeListener, QQuickTextInputPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMarginsF, QRectF
  from ..QtGui import QFont, QPalette
  from ..QtQuick import QQuickGeometryChange, QQuickItem
  from . import QQuickTextField
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QQuickTextField = WAIT['QQuickTextField']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextFieldPrivate(QQuickTextInputPrivate, QQuickItemChangeListener):
  """
  The cute side of Qt's QQuickTextFieldPrivate: a plain Python object
  standing in front of one C++ QQuickTextFieldPrivate.

  It is built on the cute 'QQuickTextInputPrivate', as Qt's
  QQuickTextFieldPrivate is built on Qt's QQuickTextInputPrivate, and has
  everything that class has. It is built on the cute
  'QQuickItemChangeListener' as well, as Qt's QQuickTextFieldPrivate is built
  on Qt's QQuickItemChangeListener too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTextFieldPrivate that has a ritual and that
  Python can call so far, 31 names in all: 'q_func', 'get', 'getInset',
  'getTopInset', 'getLeftInset', 'getRightInset', 'getBottomInset',
  'setTopInset', 'setLeftInset', 'setRightInset', 'setBottomInset',
  'resizeBackground', 'resolveFont', 'inheritFont', 'updateFont',
  'setFont_helper', 'updateHoverEnabled', 'getImplicitWidth',
  'getImplicitHeight', 'implicitWidthChanged', 'implicitHeightChanged',
  'readOnlyChanged', 'accessibilityActiveChanged', 'cancelBackground',
  'executeBackground', 'itemGeometryChanged', 'itemImplicitWidthChanged',
  'itemImplicitHeightChanged', 'itemDestroyed', 'defaultPalette',
  'setLastFocusChangeReason'. None can be made from Python: one comes out of
  a function of another class that gives one back. The data members of Qt's
  QQuickTextFieldPrivate that Python can read are attributes, 5 in all:
  'hovered', 'explicitHoverEnabled', 'resizingBackground', 'placeholder',
  'placeholderColor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickTextField *QQuickTextFieldPrivate::q_func() const':
    takes in Python what 'QQuickTextField *QQuickTextFieldPrivate::q_func()'
    takes.
  - Qt's 'QQuickTextFieldPrivate::~QQuickTextFieldPrivate()': the destructor:
    Python never removes a C++ QQuickTextFieldPrivate.

  What has no ritual
  ------------------

  1 of the 34 functions Qt declares: 1 leans on 'non-virtual thunk to
  QQuickTextFieldPrivate.

  What to expect
  --------------

  - The C++ QQuickTextFieldPrivate is created at the first use, not by
    'QQuickTextFieldPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTextFieldPrivate.
  - Each name of Qt's QQuickTextFieldPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QQuickTextFieldPrivate, each a class in
  #  here as in C++.

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextFieldPrivate::ExtraData: a plain Python
    object standing in front of one C++ QQuickTextFieldPrivate::ExtraData.

    C++ hands a QQuickTextFieldPrivate::ExtraData around as a copy, so every
    C++ QQuickTextFieldPrivate::ExtraData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickTextFieldPrivate::ExtraData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextFieldPrivate::ExtraData that Python can read are attributes, 11
    in all: 'hasTopInset', 'hasLeftInset', 'hasRightInset', 'hasBottomInset',
    'hasBackgroundWidth', 'hasBackgroundHeight', 'topInset', 'leftInset',
    'rightInset', 'bottomInset', 'requestedFont'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextFieldPrivate::ExtraData::~ExtraData()': the destructor:
      Python removes its C++ QQuickTextFieldPrivate::ExtraData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickTextFieldPrivate::ExtraData is created at the first use,
      not by 'QQuickTextFieldPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextFieldPrivate::ExtraData back gives a copy
      the ritual made for Python, in a new cute
      QQuickTextFieldPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextFieldPrivate::ExtraData'

    #  Qt's '~QQuickTextFieldPrivate::ExtraData()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickTextFieldPrivate::ExtraData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QQuickTextFieldPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextFieldPrivate::ExtraData, each read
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
      QQuickTextFieldPrivate::ExtraData::hasTopInset'.
      """
      #  reads the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasTopInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData11hasTopInset',
      )

    @hasLeftInset.GET
    def _getHasLeftInset(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasLeftInset'.
      """
      #  reads the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasLeftInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData12hasLeftInset',
      )

    @hasRightInset.GET
    def _getHasRightInset(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasRightInset'.
      """
      #  reads the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasRightInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData13hasRightInset',
      )

    @hasBottomInset.GET
    def _getHasBottomInset(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasBottomInset'.
      """
      #  reads the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasBottomInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData14hasBottomInset',
      )

    @hasBackgroundWidth.GET
    def _getHasBackgroundWidth(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasBackgroundWidth'.
      """
      #  reads the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasBackgroundWidth
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData18hasBackgroundWidt'
          'h',
      )

    @hasBackgroundHeight.GET
    def _getHasBackgroundHeight(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasBackgroundHeight'.
      """
      #  reads the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasBackgroundHeight
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData19hasBackgroundHeig'
          'ht',
      )

    @topInset.GET
    def _getTopInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::topInset'.
      """
      #  reads the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::topInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData8topInset',
      )

    @leftInset.GET
    def _getLeftInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::leftInset'.
      """
      #  reads the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::leftInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData9leftInset',
      )

    @rightInset.GET
    def _getRightInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::rightInset'.
      """
      #  reads the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::rightInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData10rightInset',
      )

    @bottomInset.GET
    def _getBottomInset(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::bottomInset'.
      """
      #  reads the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::bottomInset
      return self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData11bottomInset',
      )

    @requestedFont.GET
    def _getRequestedFont(self) -> QFont:
      """
      Reads Qt's data member 'QFont
      QQuickTextFieldPrivate::ExtraData::requestedFont' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickTextFieldPrivate::ExtraData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFont
      #      QQuickTextFieldPrivate::ExtraData::requestedFont
      address = self.uglySide.call(
          'ritual_get_22QQuickTextFieldPrivate9ExtraData13requestedFont',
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
      QQuickTextFieldPrivate::ExtraData::hasTopInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasTopInset', value, bool)
      #  writes the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasTopInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData11hasTopInset',
          value,
      )

    @hasLeftInset.SET
    def _setHasLeftInset(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasLeftInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasLeftInset', value, bool)
      #  writes the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasLeftInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData12hasLeftInset',
          value,
      )

    @hasRightInset.SET
    def _setHasRightInset(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasRightInset'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasRightInset', value, bool)
      #  writes the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasRightInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData13hasRightInset',
          value,
      )

    @hasBottomInset.SET
    def _setHasBottomInset(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasBottomInset'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasBottomInset', value, bool)
      #  writes the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasBottomInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData14hasBottomInset',
          value,
      )

    @hasBackgroundWidth.SET
    def _setHasBackgroundWidth(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasBackgroundWidth'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasBackgroundWidth', value, bool)
      #  writes the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasBackgroundWidth
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData18hasBackgroundWidt'
          'h',
          value,
      )

    @hasBackgroundHeight.SET
    def _setHasBackgroundHeight(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextFieldPrivate::ExtraData::hasBackgroundHeight'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasBackgroundHeight', value, bool)
      #  writes the data member bool
      #      QQuickTextFieldPrivate::ExtraData::hasBackgroundHeight
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData19hasBackgroundHeig'
          'ht',
          value,
      )

    @topInset.SET
    def _setTopInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::topInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::topInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData8topInset', value,
      )

    @leftInset.SET
    def _setLeftInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::leftInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('leftInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::leftInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData9leftInset', value,
      )

    @rightInset.SET
    def _setRightInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::rightInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rightInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::rightInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData10rightInset', value,
      )

    @bottomInset.SET
    def _setBottomInset(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextFieldPrivate::ExtraData::bottomInset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomInset', value, int, float)
      #  writes the data member qreal
      #      QQuickTextFieldPrivate::ExtraData::bottomInset
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData11bottomInset',
          value,
      )

    @requestedFont.SET
    def _setRequestedFont(self, value: QFont) -> None:
      """
      Writes Qt's data member 'QFont
      QQuickTextFieldPrivate::ExtraData::requestedFont'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QFont
      if not isinstance(value, QFont):
        raise TypeException('requestedFont', value, QFont)
      #  writes the data member QFont
      #      QQuickTextFieldPrivate::ExtraData::requestedFont
      self.uglySide.call(
          'ritual_set_22QQuickTextFieldPrivate9ExtraData13requestedFont',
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
      Gives a new QQuickTextFieldPrivate::ExtraData made by Qt's copy
      constructor: a C++ QQuickTextFieldPrivate::ExtraData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickTextFieldPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickTextFieldPrivate::ExtraData whole."""
      return QQuickTextFieldPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextFieldPrivate::ExtraData::ExtraData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextfieldprivate-extradata.html#ExtraData
      """
      #  QQuickTextFieldPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickTextFieldPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuickTemplates2',
              'ritual_ZN22QQuickTextFieldPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextFieldPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextFieldPrivate::ExtraData::ExtraData(const
      QQuickTextFieldPrivate::ExtraData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextfieldprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QQuickTextFieldPrivate.ExtraData
        Passed on as a value: Qt reads the C++
        QQuickTextFieldPrivate::ExtraData, which stays Python's own.
      """
      #  QQuickTextFieldPrivate::ExtraData::ExtraData(const
      #      QQuickTextFieldPrivate::ExtraData &other)
      self._noteCreation(
          QQuickTextFieldPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuickTemplates2',
              'ritual_ZN22QQuickTextFieldPrivate9ExtraDataC1ERKS0_',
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
  @overload(QQuickTextField)
  @overload(NoneType)
  def get(
      item: Optional[QQuickTextField],
  ) -> Optional[QQuickTextFieldPrivate]:
    """
    Calls Qt's 'QQuickTextFieldPrivate
    *QQuickTextFieldPrivate::get(QQuickTextField *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextfieldprivate.html#get

    Parameters
    ----------

    item : Optional[QQuickTextField]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickTextFieldPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextFieldPrivate *QQuickTextFieldPrivate::get(QQuickTextField
    #      *item)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickTextFieldPrivate3getEP15QQuickTextField',
        CuteMixin._addressOf(item),
    )
    return QQuickTextFieldPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextFieldPrivate'

  #  Qt's QQuickTextFieldPrivate is built on more than one class. The part of
  #  a C++ QQuickTextFieldPrivate that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQuickItemChangeListener':
          'ritual_cast_QQuickTextFieldPrivate_QQuickItemChangeListener',
  }

  #  A C++ QQuickTextFieldPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTextFieldPrivate'

  #  The functions Qt calls itself that QQuickTextFieldPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'defaultPalette': (
          ('_ZNK22QQuickTextFieldPrivate14defaultPaletteEv',
           ('address', 'value', 'QtGui:QPalette'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextFieldPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  hovered = Field()
  explicitHoverEnabled = Field()
  resizingBackground = Field()
  placeholder = Field()
  placeholderColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hovered.GET
  def _getHovered(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextFieldPrivate::hovered'.
    """
    #  reads the data member bool QQuickTextFieldPrivate::hovered
    return self.uglySide.call('ritual_get_22QQuickTextFieldPrivate7hovered')

  @explicitHoverEnabled.GET
  def _getExplicitHoverEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextFieldPrivate::explicitHoverEnabled'.
    """
    #  reads the data member bool
    #      QQuickTextFieldPrivate::explicitHoverEnabled
    return self.uglySide.call(
        'ritual_get_22QQuickTextFieldPrivate20explicitHoverEnabled',
    )

  @resizingBackground.GET
  def _getResizingBackground(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextFieldPrivate::resizingBackground'.
    """
    #  reads the data member bool QQuickTextFieldPrivate::resizingBackground
    return self.uglySide.call(
        'ritual_get_22QQuickTextFieldPrivate18resizingBackground',
    )

  @placeholder.GET
  def _getPlaceholder(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextFieldPrivate::placeholder'.
    """
    #  reads the data member QString QQuickTextFieldPrivate::placeholder
    return self.uglySide.call(
        'ritual_get_22QQuickTextFieldPrivate11placeholder',
    )

  @placeholderColor.GET
  def _getPlaceholderColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextFieldPrivate::placeholderColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextFieldPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickTextFieldPrivate::placeholderColor
    address = self.uglySide.call(
        'ritual_get_22QQuickTextFieldPrivate16placeholderColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  def getInset(self) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF QQuickTextFieldPrivate::getInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#getInset

    Returns
    -------

    QMarginsF
      A new cute QMarginsF around the copy Qt gave back. Python owns it.
    """
    #  QMarginsF QQuickTextFieldPrivate::getInset() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickTextFieldPrivate8getInsetEv',
    )
    from ..QtCore import QMarginsF
    return QMarginsF._cuteOwning(address)

  def getTopInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextFieldPrivate::getTopInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#getTopInset
    """
    #  qreal QQuickTextFieldPrivate::getTopInset() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextFieldPrivate11getTopInsetEv',
    )

  def getLeftInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextFieldPrivate::getLeftInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#getLeftInset
    """
    #  qreal QQuickTextFieldPrivate::getLeftInset() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextFieldPrivate12getLeftInsetEv',
    )

  def getRightInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextFieldPrivate::getRightInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#getRightInset
    """
    #  qreal QQuickTextFieldPrivate::getRightInset() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextFieldPrivate13getRightInsetEv',
    )

  def getBottomInset(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextFieldPrivate::getBottomInset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#getBottomInset
    """
    #  qreal QQuickTextFieldPrivate::getBottomInset() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextFieldPrivate14getBottomInsetEv',
    )

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextFieldPrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#getImplicitWidth
    """
    #  qreal QQuickTextFieldPrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK22QQuickTextFieldPrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickTextFieldPrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  def getImplicitHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextFieldPrivate::getImplicitHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#getImplicitHeight
    """
    #  qreal QQuickTextFieldPrivate::getImplicitHeight() const
    ritual = 'ritual_ZNK22QQuickTextFieldPrivate17getImplicitHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickTextFieldPrivate17getImplicitHeightEv'
    return self.uglySide.call(ritual)

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickTextFieldPrivate::defaultPalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickTextFieldPrivate::defaultPalette() const
    ritual = 'ritual_ZNK22QQuickTextFieldPrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickTextFieldPrivate14defaultPaletteEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hovered.SET
  def _setHovered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextFieldPrivate::hovered'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hovered', value, bool)
    #  writes the data member bool QQuickTextFieldPrivate::hovered
    self.uglySide.call('ritual_set_22QQuickTextFieldPrivate7hovered', value)

  @explicitHoverEnabled.SET
  def _setExplicitHoverEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextFieldPrivate::explicitHoverEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitHoverEnabled', value, bool)
    #  writes the data member bool
    #      QQuickTextFieldPrivate::explicitHoverEnabled
    self.uglySide.call(
        'ritual_set_22QQuickTextFieldPrivate20explicitHoverEnabled', value,
    )

  @resizingBackground.SET
  def _setResizingBackground(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextFieldPrivate::resizingBackground'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resizingBackground', value, bool)
    #  writes the data member bool QQuickTextFieldPrivate::resizingBackground
    self.uglySide.call(
        'ritual_set_22QQuickTextFieldPrivate18resizingBackground', value,
    )

  @placeholder.SET
  def _setPlaceholder(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextFieldPrivate::placeholder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('placeholder', value, str)
    #  writes the data member QString QQuickTextFieldPrivate::placeholder
    self.uglySide.call(
        'ritual_set_22QQuickTextFieldPrivate11placeholder', value,
    )

  @placeholderColor.SET
  def _setPlaceholderColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickTextFieldPrivate::placeholderColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('placeholderColor', value, QColor)
    #  writes the data member QColor QQuickTextFieldPrivate::placeholderColor
    self.uglySide.call(
        'ritual_set_22QQuickTextFieldPrivate16placeholderColor',
        self._valueOf(value),
    )

  @overload(float)
  @overload(float, bool)
  def setTopInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::setTopInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#setTopInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextFieldPrivate::setTopInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate11setTopInsetEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setLeftInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::setLeftInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#setLeftInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextFieldPrivate::setLeftInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate12setLeftInsetEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setRightInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::setRightInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#setRightInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextFieldPrivate::setRightInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate13setRightInsetEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setBottomInset(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::setBottomInset(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#setBottomInset

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextFieldPrivate::setBottomInset(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate14setBottomInsetEdb', value, reset,
    )

  @overload(QFont)
  def setFont_helper(self, font: QFont) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::setFont_helper(const QFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#setFont_helper

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickTextFieldPrivate::setFont_helper(const QFont &font)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate14setFont_helperERK5QFont',
        self._valueOf(font),
    )

  @overload(Qt.FocusReason)
  def setLastFocusChangeReason(self, reason: Qt.FocusReason) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextFieldPrivate::setLastFocusChangeReason(Qt::FocusReason
    reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html

    Parameters
    ----------

    reason : Qt.FocusReason
      Passed on as its number.
    """
    #  bool QQuickTextFieldPrivate::setLastFocusChangeReason(Qt::FocusReason
    #      reason)
    ritual = (
        'ritual_ZN22QQuickTextFieldPrivate24setLastFocusChangeReasonEN2Qt11'
        'FocusReasonE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate24setLastFocusChangeReasonE'
          'N2Qt11FocusReasonE')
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
    Qt's 'QQuickTextFieldPrivate::QQuickTextFieldPrivate()': leans on
    'non-virtual thunk to QQuickTextFieldPrivate::defaultPalette() const',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextFieldPrivate.__init__' has no cute function yet. Qt's "
        "'QQuickTextFieldPrivate::QQuickTextFieldPrivate()': leans on "
        "'non-virtual thunk to QQuickTextFieldPrivate::defaultPalette() "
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

  def q_func(self) -> Optional[QQuickTextField]:
    """
    Calls Qt's 'QQuickTextField *QQuickTextFieldPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextfieldprivate.html#q_func

    Returns
    -------

    Optional[QQuickTextField]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextField *QQuickTextFieldPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate6q_funcEv',
    )
    from . import QQuickTextField
    return QQuickTextField._cuteAt(address)

  def resizeBackground(self) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::resizeBackground()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#resizeBackground
    """
    #  void QQuickTextFieldPrivate::resizeBackground()
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate16resizeBackgroundEv',
    )

  def resolveFont(self) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::resolveFont()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#resolveFont
    """
    #  void QQuickTextFieldPrivate::resolveFont()
    self.uglySide.call('ritual_ZN22QQuickTextFieldPrivate11resolveFontEv')

  @overload(QFont)
  def inheritFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::inheritFont(const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#inheritFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickTextFieldPrivate::inheritFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate11inheritFontERK5QFont',
        self._valueOf(font),
    )

  @overload(QFont)
  def updateFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::updateFont(const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#updateFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickTextFieldPrivate::updateFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate10updateFontERK5QFont',
        self._valueOf(font),
    )

  @overload(bool, bool)
  def updateHoverEnabled(self, h: bool, e: bool) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::updateHoverEnabled(bool h, bool
    e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#updateHoverEnabled

    Parameters
    ----------

    h : bool
      Passed on as it is.

    e : bool
      Passed on as it is.
    """
    #  void QQuickTextFieldPrivate::updateHoverEnabled(bool h, bool e)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate18updateHoverEnabledEbb', h, e,
    )

  def implicitWidthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::implicitWidthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#implicitWidthChanged
    """
    #  void QQuickTextFieldPrivate::implicitWidthChanged()
    ritual = 'ritual_ZN22QQuickTextFieldPrivate20implicitWidthChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate20implicitWidthChangedEv')
    self.uglySide.call(ritual)

  def implicitHeightChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::implicitHeightChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#implicitHeightChanged
    """
    #  void QQuickTextFieldPrivate::implicitHeightChanged()
    ritual = 'ritual_ZN22QQuickTextFieldPrivate21implicitHeightChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate21implicitHeightChangedEv')
    self.uglySide.call(ritual)

  @overload(bool)
  def readOnlyChanged(self, isReadOnly: bool) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::readOnlyChanged(bool
    isReadOnly)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#readOnlyChanged

    Parameters
    ----------

    isReadOnly : bool
      Passed on as it is.
    """
    #  void QQuickTextFieldPrivate::readOnlyChanged(bool isReadOnly)
    ritual = 'ritual_ZN22QQuickTextFieldPrivate15readOnlyChangedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickTextFieldPrivate15readOnlyChangedEb'
    self.uglySide.call(ritual, isReadOnly)

  @overload(bool)
  def accessibilityActiveChanged(self, active: bool) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::accessibilityActiveChanged(bool
    active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QQuickTextFieldPrivate::accessibilityActiveChanged(bool active)
    ritual = (
        'ritual_ZN22QQuickTextFieldPrivate26accessibilityActiveChangedEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate26accessibilityActiveChange'
          'dEb')
    self.uglySide.call(ritual, active)

  def cancelBackground(self) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::cancelBackground()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#cancelBackground
    """
    #  void QQuickTextFieldPrivate::cancelBackground()
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate16cancelBackgroundEv',
    )

  @overload()
  @overload(bool)
  def executeBackground(self, complete: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::executeBackground(bool
    complete)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#executeBackground

    Parameters
    ----------

    complete : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextFieldPrivate::executeBackground(bool complete)
    self.uglySide.call(
        'ritual_ZN22QQuickTextFieldPrivate17executeBackgroundEb', complete,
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
    Calls Qt's 'void QQuickTextFieldPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &diff)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#itemGeometryChanged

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
    #  void QQuickTextFieldPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &diff)
    ritual = (
        'ritual_ZN22QQuickTextFieldPrivate19itemGeometryChangedEP10QQuickIt'
        'em20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate19itemGeometryChangedEP10QQ'
          'uickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change), self._valueOf(diff),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickTextFieldPrivate::itemImplicitWidthChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextFieldPrivate::itemImplicitWidthChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN22QQuickTextFieldPrivate24itemImplicitWidthChangedEP10QQu'
        'ickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate24itemImplicitWidthChangedE'
          'P10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickTextFieldPrivate::itemImplicitHeightChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextFieldPrivate::itemImplicitHeightChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN22QQuickTextFieldPrivate25itemImplicitHeightChangedEP10QQ'
        'uickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate25itemImplicitHeightChanged'
          'EP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickTextFieldPrivate::itemDestroyed(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextfieldprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextFieldPrivate::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN22QQuickTextFieldPrivate13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextFieldPrivate13itemDestroyedEP10QQuickIt'
          'em')
    self.uglySide.call(ritual, self._addressOf(item))
