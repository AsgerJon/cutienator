"""
QQuickBasePositionerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpositioners_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickBasePositionerPrivate to be private: it declares the class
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
from ..QtCore import Qt
from . import QQuickBasePositioner, QQuickImplicitSizeItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from . import QQuickGeometryChange, QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickBasePositionerPrivate(QQuickImplicitSizeItemPrivate):
  """
  The cute side of Qt's QQuickBasePositionerPrivate: a plain Python object
  standing in front of one C++ QQuickBasePositionerPrivate.

  It is built on the cute 'QQuickImplicitSizeItemPrivate', as Qt's
  QQuickBasePositionerPrivate is built on Qt's QQuickImplicitSizeItemPrivate,
  and has everything that class has. Qt's QQuickBasePositionerPrivate is
  built on Qt's QSafeQuickItemChangeListener<QQuickBasePositionerPrivate> as
  well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QQuickBasePositionerPrivate that has a ritual and
  that Python can call so far, 18 names in all: 'q_func', 'init',
  'watchChanges', 'setPositioningDirty', 'mirrorChange', 'isLeftToRight',
  'itemSiblingOrderChanged', 'itemGeometryChanged', 'itemVisibilityChanged',
  'itemDestroyed', 'getLayoutDirection', 'getEffectiveLayoutDirection',
  'effectiveLayoutDirectionChange', 'padding', 'setTopPadding',
  'setLeftPadding', 'setRightPadding', 'setBottomPadding'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickBasePositionerPrivate that Python can read are attributes, 7 in all:
  'spacing', 'type', 'transitioner', 'positioningDirty', 'doingPositioning',
  'anchorConflict', 'layoutDirection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickBasePositioner *QQuickBasePositionerPrivate::q_func()
    const': takes in Python what 'QQuickBasePositioner
    *QQuickBasePositionerPrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 21 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickBasePositionerPrivate is created at the first use, not by
    'QQuickBasePositionerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickBasePositionerPrivate.
  - Each name of Qt's QQuickBasePositionerPrivate that has no cute function
    yet, 'unwatchChanges', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQuickBasePositionerPrivate, each a class
  #  in here as in C++.

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickBasePositionerPrivate::ExtraData: a plain
    Python object standing in front of one C++
    QQuickBasePositionerPrivate::ExtraData.

    C++ hands a QQuickBasePositionerPrivate::ExtraData around as a copy, so
    every C++ QQuickBasePositionerPrivate::ExtraData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickBasePositionerPrivate::ExtraData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickBasePositionerPrivate::ExtraData that Python can read are
    attributes, 9 in all: 'padding', 'topPadding', 'leftPadding',
    'rightPadding', 'bottomPadding', 'explicitTopPadding',
    'explicitLeftPadding', 'explicitRightPadding', 'explicitBottomPadding';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickBasePositionerPrivate::ExtraData::~ExtraData()': the
      destructor: Python removes its C++
      QQuickBasePositionerPrivate::ExtraData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuickBasePositionerPrivate::ExtraData is created at the first
      use, not by 'QQuickBasePositionerPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickBasePositionerPrivate::ExtraData back gives a
      copy the ritual made for Python, in a new cute
      QQuickBasePositionerPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickBasePositionerPrivate::ExtraData'

    #  Qt's '~QQuickBasePositionerPrivate::ExtraData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQuickBasePositionerPrivate::ExtraData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QQuickBasePositionerPrivate9ExtraDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickBasePositionerPrivate::ExtraData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    padding = Field()
    topPadding = Field()
    leftPadding = Field()
    rightPadding = Field()
    bottomPadding = Field()
    explicitTopPadding = Field()
    explicitLeftPadding = Field()
    explicitRightPadding = Field()
    explicitBottomPadding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @padding.GET
    def _getPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::padding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::padding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData7padding',
      )

    @topPadding.GET
    def _getTopPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::topPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::topPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData10topPadding',
      )

    @leftPadding.GET
    def _getLeftPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::leftPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::leftPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData11leftPadding',
      )

    @rightPadding.GET
    def _getRightPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::rightPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::rightPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData12rightPadding',
      )

    @bottomPadding.GET
    def _getBottomPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::bottomPadding'.
      """
      #  reads the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::bottomPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData13bottomPaddin'
          'g',
      )

    @explicitTopPadding.GET
    def _getExplicitTopPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitTopPadding'.
      """
      #  reads the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitTopPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData18explicitTopP'
          'adding',
      )

    @explicitLeftPadding.GET
    def _getExplicitLeftPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitLeftPadding'.
      """
      #  reads the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitLeftPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData19explicitLeft'
          'Padding',
      )

    @explicitRightPadding.GET
    def _getExplicitRightPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitRightPadding'.
      """
      #  reads the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitRightPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData20explicitRigh'
          'tPadding',
      )

    @explicitBottomPadding.GET
    def _getExplicitBottomPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitBottomPadding'.
      """
      #  reads the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitBottomPadding
      return self.uglySide.call(
          'ritual_get_27QQuickBasePositionerPrivate9ExtraData21explicitBott'
          'omPadding',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @padding.SET
    def _setPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::padding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('padding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::padding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData7padding',
          value,
      )

    @topPadding.SET
    def _setTopPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::topPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::topPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData10topPadding',
          value,
      )

    @leftPadding.SET
    def _setLeftPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::leftPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('leftPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::leftPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData11leftPadding',
          value,
      )

    @rightPadding.SET
    def _setRightPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::rightPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rightPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::rightPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData12rightPadding',
          value,
      )

    @bottomPadding.SET
    def _setBottomPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickBasePositionerPrivate::ExtraData::bottomPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickBasePositionerPrivate::ExtraData::bottomPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData13bottomPaddin'
          'g',
          value,
      )

    @explicitTopPadding.SET
    def _setExplicitTopPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitTopPadding'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitTopPadding', value, bool)
      #  writes the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitTopPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData18explicitTopP'
          'adding',
          value,
      )

    @explicitLeftPadding.SET
    def _setExplicitLeftPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitLeftPadding'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitLeftPadding', value, bool)
      #  writes the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitLeftPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData19explicitLeft'
          'Padding',
          value,
      )

    @explicitRightPadding.SET
    def _setExplicitRightPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitRightPadding'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitRightPadding', value, bool)
      #  writes the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitRightPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData20explicitRigh'
          'tPadding',
          value,
      )

    @explicitBottomPadding.SET
    def _setExplicitBottomPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickBasePositionerPrivate::ExtraData::explicitBottomPadding'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitBottomPadding', value, bool)
      #  writes the data member bool
      #      QQuickBasePositionerPrivate::ExtraData::explicitBottomPadding
      self.uglySide.call(
          'ritual_set_27QQuickBasePositionerPrivate9ExtraData21explicitBott'
          'omPadding',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraData:
      """
      Gives a new QQuickBasePositionerPrivate::ExtraData made by Qt's copy
      constructor: a C++ QQuickBasePositionerPrivate::ExtraData of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickBasePositionerPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickBasePositionerPrivate::ExtraData whole."""
      return QQuickBasePositionerPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickBasePositionerPrivate::ExtraData::ExtraData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositionerprivate-extradata.html
      """
      #  QQuickBasePositionerPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickBasePositionerPrivate.ExtraData, lambda: Rituals.call(
              'ritual_ZN27QQuickBasePositionerPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickBasePositionerPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickBasePositionerPrivate::ExtraData::ExtraData(const
      QQuickBasePositionerPrivate::ExtraData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickbasepositionerprivate-extradata.html

      Parameters
      ----------

      other : QQuickBasePositionerPrivate.ExtraData
        Passed on as a value: Qt reads the C++
        QQuickBasePositionerPrivate::ExtraData, which stays Python's own.
      """
      #  QQuickBasePositionerPrivate::ExtraData::ExtraData(const
      #      QQuickBasePositionerPrivate::ExtraData &other)
      self._noteCreation(
          QQuickBasePositionerPrivate.ExtraData, lambda: Rituals.call(
              'ritual_ZN27QQuickBasePositionerPrivate9ExtraDataC1ERKS0_',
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
  @overload(QQuickBasePositioner)
  @overload(NoneType)
  def getLayoutDirection(
      positioner: Optional[QQuickBasePositioner],
  ) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection
    QQuickBasePositionerPrivate::getLayoutDirection(const
    QQuickBasePositioner *positioner)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html

    Parameters
    ----------

    positioner : Optional[QQuickBasePositioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection
    #      QQuickBasePositionerPrivate::getLayoutDirection(const
    #      QQuickBasePositioner *positioner)
    return Qt.LayoutDirection(Rituals.call(
        'ritual_ZN27QQuickBasePositionerPrivate18getLayoutDirectionEPK20QQu'
        'ickBasePositioner',
        CuteMixin._addressOf(positioner),
    ))

  @staticmethod
  @overload(QQuickBasePositioner)
  @overload(NoneType)
  def getEffectiveLayoutDirection(
      positioner: Optional[QQuickBasePositioner],
  ) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection
    QQuickBasePositionerPrivate::getEffectiveLayoutDirection(const
    QQuickBasePositioner *positioner)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html

    Parameters
    ----------

    positioner : Optional[QQuickBasePositioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection
    #      QQuickBasePositionerPrivate::getEffectiveLayoutDirection(const
    #      QQuickBasePositioner *positioner)
    return Qt.LayoutDirection(Rituals.call(
        'ritual_ZN27QQuickBasePositionerPrivate27getEffectiveLayoutDirectio'
        'nEPK20QQuickBasePositioner',
        CuteMixin._addressOf(positioner),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickBasePositionerPrivate'

  #  A C++ QQuickBasePositionerPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickBasePositionerPrivate'

  #  The functions Qt calls itself that QQuickBasePositionerPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'itemSiblingOrderChanged': (
          ('_ZN27QQuickBasePositionerPrivate23itemSiblingOrderChangedEP10QQ'
           'uickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemGeometryChanged': (
          ('_ZN27QQuickBasePositionerPrivate19itemGeometryChangedEP10QQuick'
           'Item20QQuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'itemVisibilityChanged': (
          ('_ZN27QQuickBasePositionerPrivate21itemVisibilityChangedEP10QQui'
           'ckItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemDestroyed': (
          ('_ZN27QQuickBasePositionerPrivate13itemDestroyedEP10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'effectiveLayoutDirectionChange': (
          ('_ZN27QQuickBasePositionerPrivate30effectiveLayoutDirectionChang'
           'eEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickBasePositionerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  spacing = Field()
  type = Field()
  transitioner = Field()
  positioningDirty = Field()
  doingPositioning = Field()
  anchorConflict = Field()
  layoutDirection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spacing.GET
  def _getSpacing(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickBasePositionerPrivate::spacing'.
    """
    #  reads the data member qreal QQuickBasePositionerPrivate::spacing
    return self.uglySide.call(
        'ritual_get_27QQuickBasePositionerPrivate7spacing',
    )

  @type.GET
  def _getType(self) -> QQuickBasePositioner.PositionerType:
    """
    Reads Qt's data member 'QQuickBasePositioner::PositionerType
    QQuickBasePositionerPrivate::type'.
    """
    #  reads the data member QQuickBasePositioner::PositionerType
    #      QQuickBasePositionerPrivate::type
    return QQuickBasePositioner.PositionerType(self.uglySide.call(
        'ritual_get_27QQuickBasePositionerPrivate4type',
    ))

  @transitioner.GET
  def _getTransitioner(self) -> Optional[QQuickItemViewTransitioner]:
    """
    Reads Qt's data member 'QQuickItemViewTransitioner *
    QQuickBasePositionerPrivate::transitioner'.
    """
    #  reads the data member QQuickItemViewTransitioner *
    #      QQuickBasePositionerPrivate::transitioner
    address = self.uglySide.call(
        'ritual_get_27QQuickBasePositionerPrivate12transitioner',
    )
    from . import QQuickItemViewTransitioner
    return QQuickItemViewTransitioner._cuteAt(address)

  @positioningDirty.GET
  def _getPositioningDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickBasePositionerPrivate::positioningDirty'.
    """
    #  reads the data member bool
    #      QQuickBasePositionerPrivate::positioningDirty
    return self.uglySide.call(
        'ritual_get_27QQuickBasePositionerPrivate16positioningDirty',
    )

  @doingPositioning.GET
  def _getDoingPositioning(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickBasePositionerPrivate::doingPositioning'.
    """
    #  reads the data member bool
    #      QQuickBasePositionerPrivate::doingPositioning
    return self.uglySide.call(
        'ritual_get_27QQuickBasePositionerPrivate16doingPositioning',
    )

  @anchorConflict.GET
  def _getAnchorConflict(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickBasePositionerPrivate::anchorConflict'.
    """
    #  reads the data member bool QQuickBasePositionerPrivate::anchorConflict
    return self.uglySide.call(
        'ritual_get_27QQuickBasePositionerPrivate14anchorConflict',
    )

  @layoutDirection.GET
  def _getLayoutDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QQuickBasePositionerPrivate::layoutDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QQuickBasePositionerPrivate::layoutDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_27QQuickBasePositionerPrivate15layoutDirection',
    ))

  def isLeftToRight(self) -> bool:
    """
    Calls Qt's 'bool QQuickBasePositionerPrivate::isLeftToRight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#isLeftToRight
    """
    #  bool QQuickBasePositionerPrivate::isLeftToRight() const
    return self.uglySide.call(
        'ritual_ZNK27QQuickBasePositionerPrivate13isLeftToRightEv',
    )

  def padding(self) -> float:
    """
    Calls Qt's 'qreal QQuickBasePositionerPrivate::padding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#padding
    """
    #  qreal QQuickBasePositionerPrivate::padding() const
    return self.uglySide.call(
        'ritual_ZNK27QQuickBasePositionerPrivate7paddingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spacing.SET
  def _setSpacing(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickBasePositionerPrivate::spacing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('spacing', value, int, float)
    #  writes the data member qreal QQuickBasePositionerPrivate::spacing
    self.uglySide.call(
        'ritual_set_27QQuickBasePositionerPrivate7spacing', value,
    )

  @type.SET
  def _setType(self, value: QQuickBasePositioner.PositionerType) -> None:
    """
    Writes Qt's data member 'QQuickBasePositioner::PositionerType
    QQuickBasePositionerPrivate::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickBasePositioner.PositionerType):
      raise TypeException('type', value, QQuickBasePositioner.PositionerType)
    #  writes the data member QQuickBasePositioner::PositionerType
    #      QQuickBasePositionerPrivate::type
    self.uglySide.call(
        'ritual_set_27QQuickBasePositionerPrivate4type', value.value,
    )

  @transitioner.SET
  def _setTransitioner(self, value: QQuickItemViewTransitioner) -> None:
    """
    Writes Qt's data member 'QQuickItemViewTransitioner *
    QQuickBasePositionerPrivate::transitioner'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItemViewTransitioner
    if not isinstance(value, (QQuickItemViewTransitioner, NoneType)):
      raise TypeException(
          'transitioner', value, QQuickItemViewTransitioner, NoneType)
    #  writes the data member QQuickItemViewTransitioner *
    #      QQuickBasePositionerPrivate::transitioner
    self.uglySide.call(
        'ritual_set_27QQuickBasePositionerPrivate12transitioner',
        self._addressOf(value),
    )

  @positioningDirty.SET
  def _setPositioningDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickBasePositionerPrivate::positioningDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('positioningDirty', value, bool)
    #  writes the data member bool
    #      QQuickBasePositionerPrivate::positioningDirty
    self.uglySide.call(
        'ritual_set_27QQuickBasePositionerPrivate16positioningDirty', value,
    )

  @doingPositioning.SET
  def _setDoingPositioning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickBasePositionerPrivate::doingPositioning'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('doingPositioning', value, bool)
    #  writes the data member bool
    #      QQuickBasePositionerPrivate::doingPositioning
    self.uglySide.call(
        'ritual_set_27QQuickBasePositionerPrivate16doingPositioning', value,
    )

  @anchorConflict.SET
  def _setAnchorConflict(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickBasePositionerPrivate::anchorConflict'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('anchorConflict', value, bool)
    #  writes the data member bool
    #      QQuickBasePositionerPrivate::anchorConflict
    self.uglySide.call(
        'ritual_set_27QQuickBasePositionerPrivate14anchorConflict', value,
    )

  @layoutDirection.SET
  def _setLayoutDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QQuickBasePositionerPrivate::layoutDirection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('layoutDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QQuickBasePositionerPrivate::layoutDirection
    self.uglySide.call(
        'ritual_set_27QQuickBasePositionerPrivate15layoutDirection',
        value.value,
    )

  def setPositioningDirty(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::setPositioningDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html
    """
    #  void QQuickBasePositionerPrivate::setPositioningDirty()
    self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate19setPositioningDirtyEv',
    )

  @overload(float)
  @overload(float, bool)
  def setTopPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::setTopPadding(qreal value,
    bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#setTopPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickBasePositionerPrivate::setTopPadding(qreal value, bool
    #      reset)
    self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate13setTopPaddingEdb',
        value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setLeftPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::setLeftPadding(qreal value,
    bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#setLeftPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickBasePositionerPrivate::setLeftPadding(qreal value, bool
    #      reset)
    self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate14setLeftPaddingEdb',
        value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setRightPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::setRightPadding(qreal
    value, bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#setRightPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickBasePositionerPrivate::setRightPadding(qreal value, bool
    #      reset)
    self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate15setRightPaddingEdb',
        value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setBottomPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::setBottomPadding(qreal
    value, bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#setBottomPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickBasePositionerPrivate::setBottomPadding(qreal value, bool
    #      reset)
    self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate16setBottomPaddingEdb',
        value, reset,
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
    'QQuickBasePositionerPrivate::QQuickBasePositionerPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html
    """
    #  QQuickBasePositionerPrivate::QQuickBasePositionerPrivate()
    self._noteCreation(QQuickBasePositionerPrivate, lambda: Rituals.call(
        'ritual_ZN27QQuickBasePositionerPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickBasePositioner]:
    """
    Calls Qt's 'QQuickBasePositioner *QQuickBasePositionerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#q_func

    Returns
    -------

    Optional[QQuickBasePositioner]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickBasePositioner *QQuickBasePositionerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate6q_funcEv',
    )
    return QQuickBasePositioner._cuteAt(address)

  @overload(QQuickBasePositioner.PositionerType)
  def init(self, at: QQuickBasePositioner.PositionerType) -> None:
    """
    Calls Qt's 'void
    QQuickBasePositionerPrivate::init(QQuickBasePositioner::PositionerType
    at)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#init

    Parameters
    ----------

    at : QQuickBasePositioner.PositionerType
      Passed on as its number.
    """
    #  void QQuickBasePositionerPrivate::init(QQuickBasePositioner::
    #      PositionerType at)
    self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate4initEN20QQuickBasePositione'
        'r14PositionerTypeE',
        at.value,
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def watchChanges(self, other: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::watchChanges(QQuickItem
    *other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#watchChanges

    Parameters
    ----------

    other : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositionerPrivate::watchChanges(QQuickItem *other)
    self.uglySide.call(
        'ritual_ZN27QQuickBasePositionerPrivate12watchChangesEP10QQuickItem',
        self._addressOf(other),
    )

  def mirrorChange(self) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::mirrorChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#mirrorChange
    """
    #  void QQuickBasePositionerPrivate::mirrorChange()
    ritual = 'ritual_ZN27QQuickBasePositionerPrivate12mirrorChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QQuickBasePositionerPrivate12mirrorChangeEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem)
  @overload(NoneType)
  def itemSiblingOrderChanged(self, other: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickBasePositionerPrivate::itemSiblingOrderChanged(QQuickItem *other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html

    Parameters
    ----------

    other : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositionerPrivate::itemSiblingOrderChanged(QQuickItem
    #      *other)
    ritual = (
        'ritual_ZN27QQuickBasePositionerPrivate23itemSiblingOrderChangedEP1'
        '0QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickBasePositionerPrivate23itemSiblingOrderChan'
          'gedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(other))

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      a0: Optional[QQuickItem],
      change: QQuickGeometryChange,
      a2: QRectF,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickBasePositionerPrivate::itemGeometryChanged(QQuickItem *a0,
    QQuickGeometryChange change, const QRectF &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    a2 : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickBasePositionerPrivate::itemGeometryChanged(QQuickItem *a0,
    #      QQuickGeometryChange change, const QRectF &a2)
    ritual = (
        'ritual_ZN27QQuickBasePositionerPrivate19itemGeometryChangedEP10QQu'
        'ickItem20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickBasePositionerPrivate19itemGeometryChangedE'
          'P10QQuickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(a0), self._valueOf(change), self._valueOf(a2),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemVisibilityChanged(self, a0: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickBasePositionerPrivate::itemVisibilityChanged(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositionerPrivate::itemVisibilityChanged(QQuickItem
    #      *a0)
    ritual = (
        'ritual_ZN27QQuickBasePositionerPrivate21itemVisibilityChangedEP10Q'
        'QuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickBasePositionerPrivate21itemVisibilityChange'
          'dEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickBasePositionerPrivate::itemDestroyed(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickBasePositionerPrivate::itemDestroyed(QQuickItem *item)
    ritual = (
        'ritual_ZN27QQuickBasePositionerPrivate13itemDestroyedEP10QQuickIte'
        'm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickBasePositionerPrivate13itemDestroyedEP10QQu'
          'ickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  def effectiveLayoutDirectionChange(self) -> None:
    """
    Calls Qt's 'void
    QQuickBasePositionerPrivate::effectiveLayoutDirectionChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickbasepositionerprivate.html
    """
    #  void QQuickBasePositionerPrivate::effectiveLayoutDirectionChange()
    ritual = (
        'ritual_ZN27QQuickBasePositionerPrivate30effectiveLayoutDirectionCh'
        'angeEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickBasePositionerPrivate30effectiveLayoutDirec'
          'tionChangeEv')
    self.uglySide.call(ritual)

  @staticmethod
  def unwatchChanges(*__, **_) -> Never:
    """
    Qt's 'void QQuickBasePositionerPrivate::unwatchChanges(QQuickItem
    *other)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'positionerWatchedChanges'.
    """
    raise NotImplementedError(
        "'QQuickBasePositionerPrivate.unwatchChanges' has no cute function "
        "yet. Qt's 'void "
        "QQuickBasePositionerPrivate::unwatchChanges(QQuickItem *other)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'positionerWatchedChanges'.")
