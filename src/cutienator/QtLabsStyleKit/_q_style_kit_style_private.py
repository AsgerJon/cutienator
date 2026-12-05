"""
QStyleKitStylePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qstylekitstyle_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QStyleKitStylePrivate to be private: it declares the class in a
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
from ..QtWidgets import QCommonStylePrivate, QStyle
from . import QQSK, QQStyleKitReader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMargins, QObject, QRect, QRectF, QSize
  from ..QtGui import QFont, QPainter, QPalette
  from ..QtWidgets import QStyleOption, QWidget
  from . import QQStyleKitDelegateProperties, QQStyleKitHandleProperties
  from . import QQStyleKitImageProperties, QQStyleKitIndicatorWithSubTypes
  from . import QQStyleKitStyle, QQStyleKitTextProperties, QStyleKitStyle
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QMargins = WAIT['QMargins']
  QObject = WAIT['QObject']
  QPainter = WAIT['QPainter']
  QPalette = WAIT['QPalette']
  QQStyleKitDelegateProperties = WAIT['QQStyleKitDelegateProperties']
  QQStyleKitImageProperties = WAIT['QQStyleKitImageProperties']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']
  QStyleOption = WAIT['QStyleOption']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStyleKitStylePrivate(QCommonStylePrivate):
  """
  The cute side of Qt's QStyleKitStylePrivate: a plain Python object standing
  in front of one C++ QStyleKitStylePrivate.

  It is built on the cute 'QCommonStylePrivate', as Qt's
  QStyleKitStylePrivate is built on Qt's QCommonStylePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QStyleKitStylePrivate that has a ritual and that
  Python can call so far, 19 names in all: 'q_func', 'effectiveStyle',
  'unsetStyleFont', 'setStyleFont', 'unsetStylePalette', 'setStylePalette',
  'cleanupWidgetReader', 'onWidgetDestroyed', 'ensureSharedReader',
  'ensureSubElementReader', 'subElementKeyForOption', 'cleanupSubElements',
  'clearAllSubElements', 'resolvedStateFor', 'clearMetricsCache',
  'drawStyledItemRect', 'drawStyledItemContents', 'drawStyledItemImage',
  'getAlignedRectInContainer'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QStyleKitStylePrivate that Python can
  read are attributes, 6 in all: 'qmlEngine', 'style', 'defaultStyle',
  'sharedReader', 'subElementReader', 'stylePath'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QStyleKitStyle *QStyleKitStylePrivate::q_func() const': takes
    in Python what 'QStyleKitStyle *QStyleKitStylePrivate::q_func()' takes.
  - Qt's 'reads the data member QHash<SubElementKey, QQStyleKitReader *>
    QStyleKitStylePrivate::subElementAnimationReaders': a map of
    'QHash<QStyleKitStylePrivate::SubElementKey, QQStyleKitReader *>', whose
    class has no rituals of that map, so its cute class makes no kind of map
    of it.

  What has no ritual
  ------------------

  14 of the 35 functions Qt declares: 5 leans on
  'QQStyleKitDelegateProperties* QQStyleKitPropertyGroup; 4 Qt's library has
  no name for it, and its code in Qt's source does not compile apart from its
  file; 3 leans on 'QStyleKitStylePrivate; 1 leans on
  'QQStyleKitIndicatorProperties; 1 leans on 'QQStyleKitDebug.

  What to expect
  --------------

  - The C++ QStyleKitStylePrivate is created at the first use, not by
    'QStyleKitStylePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStyleKitStylePrivate.
  - Each name of Qt's QStyleKitStylePrivate that has no cute function yet,
    'drawControlIndicator', 'drawControlText', 'ensureDefaultStyle',
    'loadStyle', 'metricsFor', 'metricsForReader', 'readerForWidget',
    'refreshStyleFont', 'refreshStylePalette', 'resolve', 'resolveLayout',
    'resolveSubElement', 'startSubElementTransition', 'updateStyle', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QStyleKitStylePrivate, each a class in here
  #  as in C++.

  class ControlMetrics(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStyleKitStylePrivate::ControlMetrics: a plain
    Python object standing in front of one C++
    QStyleKitStylePrivate::ControlMetrics.

    C++ hands a QStyleKitStylePrivate::ControlMetrics around as a copy, so
    every C++ QStyleKitStylePrivate::ControlMetrics behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QStyleKitStylePrivate::ControlMetrics yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QStyleKitStylePrivate::ControlMetrics that Python can read are
    attributes, 11 in all: 'textPadding', 'padding', 'margins',
    'bgImplicitSize', 'indicatorImplicitSize', 'indicatorMargins',
    'foregroundImplicitSize', 'foregroundMargins', 'handleImplicitSize',
    'handleMargins', 'spacing'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStyleKitStylePrivate::ControlMetrics::~ControlMetrics()': the
      destructor: Python removes its C++
      QStyleKitStylePrivate::ControlMetrics by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QStyleKitStylePrivate::ControlMetrics is created at the first
      use, not by 'QStyleKitStylePrivate::ControlMetrics(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStyleKitStylePrivate::ControlMetrics back gives a
      copy the ritual made for Python, in a new cute
      QStyleKitStylePrivate::ControlMetrics.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStyleKitStylePrivate::ControlMetrics'

    #  Qt's '~QStyleKitStylePrivate::ControlMetrics()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QStyleKitStylePrivate::ControlMetrics behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QStyleKitStylePrivate14ControlMetricsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStyleKitStylePrivate::ControlMetrics, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    textPadding = Field()
    padding = Field()
    margins = Field()
    bgImplicitSize = Field()
    indicatorImplicitSize = Field()
    indicatorMargins = Field()
    foregroundImplicitSize = Field()
    foregroundMargins = Field()
    handleImplicitSize = Field()
    handleMargins = Field()
    spacing = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @textPadding.GET
    def _getTextPadding(self) -> QMargins:
      """
      Reads Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::textPadding' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QStyleKitStylePrivate::ControlMetrics. It keeps this
      object alive while it is held.
      """
      #  reads the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::textPadding
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics11textPadding',
      )
      from ..QtCore import QMargins
      return QMargins._cuteInside(address, self)

    @padding.GET
    def _getPadding(self) -> QMargins:
      """
      Reads Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::padding' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QStyleKitStylePrivate::ControlMetrics. It keeps this object alive while
      it is held.
      """
      #  reads the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::padding
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics7padding',
      )
      from ..QtCore import QMargins
      return QMargins._cuteInside(address, self)

    @margins.GET
    def _getMargins(self) -> QMargins:
      """
      Reads Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::margins' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QStyleKitStylePrivate::ControlMetrics. It keeps this object alive while
      it is held.
      """
      #  reads the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::margins
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics7margins',
      )
      from ..QtCore import QMargins
      return QMargins._cuteInside(address, self)

    @bgImplicitSize.GET
    def _getBgImplicitSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::bgImplicitSize' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QStyleKitStylePrivate::ControlMetrics. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::bgImplicitSize
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics14bgImplicitSi'
          'ze',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @indicatorImplicitSize.GET
    def _getIndicatorImplicitSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::indicatorImplicitSize' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QStyleKitStylePrivate::ControlMetrics. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::indicatorImplicitSize
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics21indicatorImp'
          'licitSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @indicatorMargins.GET
    def _getIndicatorMargins(self) -> QMargins:
      """
      Reads Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::indicatorMargins' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QStyleKitStylePrivate::ControlMetrics. It keeps this
      object alive while it is held.
      """
      #  reads the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::indicatorMargins
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics16indicatorMar'
          'gins',
      )
      from ..QtCore import QMargins
      return QMargins._cuteInside(address, self)

    @foregroundImplicitSize.GET
    def _getForegroundImplicitSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::foregroundImplicitSize' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QStyleKitStylePrivate::ControlMetrics. It keeps
      this object alive while it is held.
      """
      #  reads the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::foregroundImplicitSize
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics22foregroundIm'
          'plicitSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @foregroundMargins.GET
    def _getForegroundMargins(self) -> QMargins:
      """
      Reads Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::foregroundMargins' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QStyleKitStylePrivate::ControlMetrics. It keeps this
      object alive while it is held.
      """
      #  reads the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::foregroundMargins
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics17foregroundMa'
          'rgins',
      )
      from ..QtCore import QMargins
      return QMargins._cuteInside(address, self)

    @handleImplicitSize.GET
    def _getHandleImplicitSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::handleImplicitSize' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QStyleKitStylePrivate::ControlMetrics. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::handleImplicitSize
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics18handleImplic'
          'itSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @handleMargins.GET
    def _getHandleMargins(self) -> QMargins:
      """
      Reads Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::handleMargins' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QStyleKitStylePrivate::ControlMetrics. It keeps this
      object alive while it is held.
      """
      #  reads the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::handleMargins
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics13handleMargin'
          's',
      )
      from ..QtCore import QMargins
      return QMargins._cuteInside(address, self)

    @spacing.GET
    def _getSpacing(self) -> int:
      """
      Reads Qt's data member 'int
      QStyleKitStylePrivate::ControlMetrics::spacing'.
      """
      #  reads the data member int
      #      QStyleKitStylePrivate::ControlMetrics::spacing
      return self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate14ControlMetrics7spacing',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @textPadding.SET
    def _setTextPadding(self, value: QMargins) -> None:
      """
      Writes Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::textPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMargins
      if not isinstance(value, QMargins):
        raise TypeException('textPadding', value, QMargins)
      #  writes the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::textPadding
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics11textPadding',
          self._valueOf(value, 'QMargins'),
      )

    @padding.SET
    def _setPadding(self, value: QMargins) -> None:
      """
      Writes Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::padding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMargins
      if not isinstance(value, QMargins):
        raise TypeException('padding', value, QMargins)
      #  writes the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::padding
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics7padding',
          self._valueOf(value, 'QMargins'),
      )

    @margins.SET
    def _setMargins(self, value: QMargins) -> None:
      """
      Writes Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::margins'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMargins
      if not isinstance(value, QMargins):
        raise TypeException('margins', value, QMargins)
      #  writes the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::margins
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics7margins',
          self._valueOf(value, 'QMargins'),
      )

    @bgImplicitSize.SET
    def _setBgImplicitSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::bgImplicitSize'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('bgImplicitSize', value, QSize)
      #  writes the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::bgImplicitSize
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics14bgImplicitSi'
          'ze',
          self._valueOf(value),
      )

    @indicatorImplicitSize.SET
    def _setIndicatorImplicitSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::indicatorImplicitSize'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('indicatorImplicitSize', value, QSize)
      #  writes the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::indicatorImplicitSize
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics21indicatorImp'
          'licitSize',
          self._valueOf(value),
      )

    @indicatorMargins.SET
    def _setIndicatorMargins(self, value: QMargins) -> None:
      """
      Writes Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::indicatorMargins'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMargins
      if not isinstance(value, QMargins):
        raise TypeException('indicatorMargins', value, QMargins)
      #  writes the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::indicatorMargins
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics16indicatorMar'
          'gins',
          self._valueOf(value, 'QMargins'),
      )

    @foregroundImplicitSize.SET
    def _setForegroundImplicitSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::foregroundImplicitSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('foregroundImplicitSize', value, QSize)
      #  writes the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::foregroundImplicitSize
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics22foregroundIm'
          'plicitSize',
          self._valueOf(value),
      )

    @foregroundMargins.SET
    def _setForegroundMargins(self, value: QMargins) -> None:
      """
      Writes Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::foregroundMargins'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMargins
      if not isinstance(value, QMargins):
        raise TypeException('foregroundMargins', value, QMargins)
      #  writes the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::foregroundMargins
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics17foregroundMa'
          'rgins',
          self._valueOf(value, 'QMargins'),
      )

    @handleImplicitSize.SET
    def _setHandleImplicitSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QStyleKitStylePrivate::ControlMetrics::handleImplicitSize'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('handleImplicitSize', value, QSize)
      #  writes the data member QSize
      #      QStyleKitStylePrivate::ControlMetrics::handleImplicitSize
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics18handleImplic'
          'itSize',
          self._valueOf(value),
      )

    @handleMargins.SET
    def _setHandleMargins(self, value: QMargins) -> None:
      """
      Writes Qt's data member 'QMargins
      QStyleKitStylePrivate::ControlMetrics::handleMargins'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMargins
      if not isinstance(value, QMargins):
        raise TypeException('handleMargins', value, QMargins)
      #  writes the data member QMargins
      #      QStyleKitStylePrivate::ControlMetrics::handleMargins
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics13handleMargin'
          's',
          self._valueOf(value, 'QMargins'),
      )

    @spacing.SET
    def _setSpacing(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QStyleKitStylePrivate::ControlMetrics::spacing'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('spacing', value, int)
      #  writes the data member int
      #      QStyleKitStylePrivate::ControlMetrics::spacing
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate14ControlMetrics7spacing',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ControlMetrics:
      """
      Gives a new QStyleKitStylePrivate::ControlMetrics made by Qt's copy
      constructor: a C++ QStyleKitStylePrivate::ControlMetrics of its own,
      which Python owns, holding what this one holds.
      """
      return QStyleKitStylePrivate.ControlMetrics(self)

    def __deepcopy__(self, memo: dict) -> ControlMetrics:
      """As '__copy__': C++ copies a QStyleKitStylePrivate::ControlMetrics whole."""
      return QStyleKitStylePrivate.ControlMetrics(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::ControlMetrics::ControlMetrics()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-controlmetrics.html
      """
      #  QStyleKitStylePrivate::ControlMetrics::ControlMetrics()
      self._noteCreation(
          QStyleKitStylePrivate.ControlMetrics, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate14ControlMetricsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QStyleKitStylePrivate.ControlMetrics) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::ControlMetrics::ControlMetrics(const
      QStyleKitStylePrivate::ControlMetrics &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-controlmetrics.html

      Parameters
      ----------

      other : QStyleKitStylePrivate.ControlMetrics
        Passed on as a value: Qt reads the C++
        QStyleKitStylePrivate::ControlMetrics, which stays Python's own.
      """
      #  QStyleKitStylePrivate::ControlMetrics::ControlMetrics(const
      #      QStyleKitStylePrivate::ControlMetrics &other)
      self._noteCreation(
          QStyleKitStylePrivate.ControlMetrics, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate14ControlMetricsC1ERKS0_',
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

  class MetricsCacheKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStyleKitStylePrivate::MetricsCacheKey: a plain
    Python object standing in front of one C++
    QStyleKitStylePrivate::MetricsCacheKey.

    C++ hands a QStyleKitStylePrivate::MetricsCacheKey around as a copy, so
    every C++ QStyleKitStylePrivate::MetricsCacheKey behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QStyleKitStylePrivate::MetricsCacheKey that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QStyleKitStylePrivate::MetricsCacheKey that Python can read are
    attributes, 2 in all: 'type', 'state'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStyleKitStylePrivate::MetricsCacheKey::~MetricsCacheKey()': the
      destructor: Python removes its C++
      QStyleKitStylePrivate::MetricsCacheKey by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QStyleKitStylePrivate::MetricsCacheKey is created at the first
      use, not by 'QStyleKitStylePrivate::MetricsCacheKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStyleKitStylePrivate::MetricsCacheKey back gives a
      copy the ritual made for Python, in a new cute
      QStyleKitStylePrivate::MetricsCacheKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStyleKitStylePrivate::MetricsCacheKey'

    #  Qt's '~QStyleKitStylePrivate::MetricsCacheKey()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QStyleKitStylePrivate::MetricsCacheKey behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QStyleKitStylePrivate15MetricsCacheKeyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStyleKitStylePrivate::MetricsCacheKey, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    type = Field()
    state = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> QQStyleKitReader.ControlType:
      """
      Reads Qt's data member 'QQStyleKitReader::ControlType
      QStyleKitStylePrivate::MetricsCacheKey::type'.
      """
      #  reads the data member QQStyleKitReader::ControlType
      #      QStyleKitStylePrivate::MetricsCacheKey::type
      return QQStyleKitReader.ControlType(self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate15MetricsCacheKey4type',
      ))

    @state.GET
    def _getState(self) -> QQSK.State:
      """
      Reads Qt's data member 'QQSK::State
      QStyleKitStylePrivate::MetricsCacheKey::state'.
      """
      #  reads the data member QQSK::State
      #      QStyleKitStylePrivate::MetricsCacheKey::state
      return QQSK.State(self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate15MetricsCacheKey5state',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: QQStyleKitReader.ControlType) -> None:
      """
      Writes Qt's data member 'QQStyleKitReader::ControlType
      QStyleKitStylePrivate::MetricsCacheKey::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQStyleKitReader.ControlType):
        raise TypeException('type', value, QQStyleKitReader.ControlType)
      #  writes the data member QQStyleKitReader::ControlType
      #      QStyleKitStylePrivate::MetricsCacheKey::type
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate15MetricsCacheKey4type',
          value.value,
      )

    @state.SET
    def _setState(self, value: QQSK.State) -> None:
      """
      Writes Qt's data member 'QQSK::State
      QStyleKitStylePrivate::MetricsCacheKey::state'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQSK.State):
        raise TypeException('state', value, QQSK.State)
      #  writes the data member QQSK::State
      #      QStyleKitStylePrivate::MetricsCacheKey::state
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate15MetricsCacheKey5state',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MetricsCacheKey:
      """
      Gives a new QStyleKitStylePrivate::MetricsCacheKey made by Qt's copy
      constructor: a C++ QStyleKitStylePrivate::MetricsCacheKey of its own,
      which Python owns, holding what this one holds.
      """
      return QStyleKitStylePrivate.MetricsCacheKey(self)

    def __deepcopy__(self, memo: dict) -> MetricsCacheKey:
      """As '__copy__': C++ copies a QStyleKitStylePrivate::MetricsCacheKey whole."""
      return QStyleKitStylePrivate.MetricsCacheKey(self)

    @overload(THIS)
    def __eq__(self, rhs: QStyleKitStylePrivate.MetricsCacheKey) -> bool:
      """
      Calls Qt's 'bool operator==(MetricsCacheKey lhs, MetricsCacheKey rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-metricscachekey.html

      Parameters
      ----------

      rhs : QStyleKitStylePrivate.MetricsCacheKey
        Passed on as a value: Qt reads the C++
        QStyleKitStylePrivate::MetricsCacheKey, which stays Python's own.
      """
      #  bool operator==(MetricsCacheKey lhs, MetricsCacheKey rhs)
      return Rituals.callFrom(
          'QtLabsStyleKit',
          'ritual_ZeqN21QStyleKitStylePrivate15MetricsCacheKeyES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::MetricsCacheKey::MetricsCacheKey()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-metricscachekey.html
      """
      #  QStyleKitStylePrivate::MetricsCacheKey::MetricsCacheKey()
      self._noteCreation(
          QStyleKitStylePrivate.MetricsCacheKey, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate15MetricsCacheKeyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QStyleKitStylePrivate.MetricsCacheKey) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::MetricsCacheKey::MetricsCacheKey(const
      QStyleKitStylePrivate::MetricsCacheKey &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-metricscachekey.html

      Parameters
      ----------

      other : QStyleKitStylePrivate.MetricsCacheKey
        Passed on as a value: Qt reads the C++
        QStyleKitStylePrivate::MetricsCacheKey, which stays Python's own.
      """
      #  QStyleKitStylePrivate::MetricsCacheKey::MetricsCacheKey(const
      #      QStyleKitStylePrivate::MetricsCacheKey &other)
      self._noteCreation(
          QStyleKitStylePrivate.MetricsCacheKey, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate15MetricsCacheKeyC1ERKS0_',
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

  class QQStyleKitLayoutResolved(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStyleKitStylePrivate::QQStyleKitLayoutResolved: a
    plain Python object standing in front of one C++
    QStyleKitStylePrivate::QQStyleKitLayoutResolved.

    C++ hands a QStyleKitStylePrivate::QQStyleKitLayoutResolved around as a
    copy, so every C++ QStyleKitStylePrivate::QQStyleKitLayoutResolved behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QStyleKitStylePrivate::QQStyleKitLayoutResolved
    that has a ritual and that Python can call so far, 6 names in all:
    'isValid', 'text', 'background', 'handle', 'indicator', 'font'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QStyleKitStylePrivate::QQStyleKitLayoutResolved that Python can read are
    attributes, 2 in all: 'staticProps', 'staticFont'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStyleKitStylePrivate::QQStyleKitLayoutResolved::
      ~QQStyleKitLayoutResolved()': the destructor: Python removes its C++
      QStyleKitStylePrivate::QQStyleKitLayoutResolved by it, and has no other
      use for it.
    - Qt's 'reads the data member const ControlMetrics *
      QStyleKitStylePrivate::QQStyleKitLayoutResolved::metrics': gives
      'QStyleKitStylePrivate::ControlMetrics', which stands beside this class
      inside 'QStyleKitStylePrivate' and cannot be named from here.

    What to expect
    --------------

    - The C++ QStyleKitStylePrivate::QQStyleKitLayoutResolved is created at
      the first use, not by
      'QStyleKitStylePrivate::QQStyleKitLayoutResolved(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStyleKitStylePrivate::QQStyleKitLayoutResolved
      back gives a copy the ritual made for Python, in a new cute
      QStyleKitStylePrivate::QQStyleKitLayoutResolved.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStyleKitStylePrivate::QQStyleKitLayoutResolved'

    #  Qt's '~QStyleKitStylePrivate::QQStyleKitLayoutResolved()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QStyleKitStylePrivate::QQStyleKitLayoutResolved behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QStyleKitStylePrivate24QQStyleKitLayoutResolvedD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QStyleKitStylePrivate::QQStyleKitLayoutResolved, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    staticProps = Field()
    staticFont = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticProps.GET
    def _getStaticProps(self) -> Optional[QQStyleKitControlProperties]:
      """
      Reads Qt's data member 'const QQStyleKitControlProperties *
      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticProps'.
      """
      #  reads the data member const QQStyleKitControlProperties *
      #      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticProps
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate24QQStyleKitLayoutResolved11st'
          'aticProps',
      )
      from . import QQStyleKitControlProperties
      return QQStyleKitControlProperties._cuteAt(address)

    @staticFont.GET
    def _getStaticFont(self) -> QFont:
      """
      Reads Qt's data member 'QFont
      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticFont' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QStyleKitStylePrivate::QQStyleKitLayoutResolved. It
      keeps this object alive while it is held.
      """
      #  reads the data member QFont
      #      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticFont
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate24QQStyleKitLayoutResolved10st'
          'aticFont',
      )
      from ..QtGui import QFont
      return QFont._cuteInside(address, self)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool
      QStyleKitStylePrivate::QQStyleKitLayoutResolved::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html
      """
      #  bool QStyleKitStylePrivate::QQStyleKitLayoutResolved::isValid()
      #      const
      return self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved7isVa'
          'lidEv',
      )

    def text(self) -> Optional[QQStyleKitTextProperties]:
      """
      Calls Qt's 'const QQStyleKitTextProperties
      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::text() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html

      Returns
      -------

      Optional[QQStyleKitTextProperties]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitTextProperties
      #      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::text() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved4text'
          'Ev',
      )
      from . import QQStyleKitTextProperties
      return QQStyleKitTextProperties._cuteAt(address)

    def background(self) -> Optional[QQStyleKitDelegateProperties]:
      """
      Calls Qt's 'const QQStyleKitDelegateProperties
      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::background() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html

      Returns
      -------

      Optional[QQStyleKitDelegateProperties]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitDelegateProperties
      #      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::background()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved10bac'
          'kgroundEv',
      )
      from . import QQStyleKitDelegateProperties
      return QQStyleKitDelegateProperties._cuteAt(address)

    def handle(self) -> Optional[QQStyleKitHandleProperties]:
      """
      Calls Qt's 'const QQStyleKitHandleProperties
      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::handle() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html

      Returns
      -------

      Optional[QQStyleKitHandleProperties]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitHandleProperties
      #      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::handle() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved6hand'
          'leEv',
      )
      from . import QQStyleKitHandleProperties
      return QQStyleKitHandleProperties._cuteAt(address)

    def indicator(self) -> Optional[QQStyleKitIndicatorWithSubTypes]:
      """
      Calls Qt's 'const QQStyleKitIndicatorWithSubTypes
      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::indicator() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html

      Returns
      -------

      Optional[QQStyleKitIndicatorWithSubTypes]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitIndicatorWithSubTypes
      #      *QStyleKitStylePrivate::QQStyleKitLayoutResolved::indicator()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved9indi'
          'catorEv',
      )
      from . import QQStyleKitIndicatorWithSubTypes
      return QQStyleKitIndicatorWithSubTypes._cuteAt(address)

    def font(self) -> QFont:
      """
      Calls Qt's 'QFont
      QStyleKitStylePrivate::QQStyleKitLayoutResolved::font() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html

      Returns
      -------

      QFont
        A new cute QFont around the copy Qt gave back. Python owns it.
      """
      #  QFont QStyleKitStylePrivate::QQStyleKitLayoutResolved::font() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate24QQStyleKitLayoutResolved4font'
          'Ev',
      )
      from ..QtGui import QFont
      return QFont._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticProps.SET
    def _setStaticProps(self, value: QQStyleKitControlProperties) -> None:
      """
      Writes Qt's data member 'const QQStyleKitControlProperties *
      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticProps'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QQStyleKitControlProperties
      if not isinstance(value, (QQStyleKitControlProperties, NoneType)):
        raise TypeException(
            'staticProps', value, QQStyleKitControlProperties, NoneType)
      #  writes the data member const QQStyleKitControlProperties *
      #      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticProps
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate24QQStyleKitLayoutResolved11st'
          'aticProps',
          self._addressOf(value),
      )

    @staticFont.SET
    def _setStaticFont(self, value: QFont) -> None:
      """
      Writes Qt's data member 'QFont
      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticFont'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QFont
      if not isinstance(value, QFont):
        raise TypeException('staticFont', value, QFont)
      #  writes the data member QFont
      #      QStyleKitStylePrivate::QQStyleKitLayoutResolved::staticFont
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate24QQStyleKitLayoutResolved10st'
          'aticFont',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QQStyleKitLayoutResolved:
      """
      Gives a new QStyleKitStylePrivate::QQStyleKitLayoutResolved made by
      Qt's copy constructor: a C++
      QStyleKitStylePrivate::QQStyleKitLayoutResolved of its own, which
      Python owns, holding what this one holds.
      """
      return QStyleKitStylePrivate.QQStyleKitLayoutResolved(self)

    def __deepcopy__(self, memo: dict) -> QQStyleKitLayoutResolved:
      """As '__copy__': C++ copies a QStyleKitStylePrivate::QQStyleKitLayoutResolved whole."""
      return QStyleKitStylePrivate.QQStyleKitLayoutResolved(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::QQStyleKitLayoutResolved::
      QQStyleKitLayoutResolved()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html
      """
      #  QStyleKitStylePrivate::QQStyleKitLayoutResolved::
      #      QQStyleKitLayoutResolved()
      self._noteCreation(
          QStyleKitStylePrivate.QQStyleKitLayoutResolved,
          lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate24QQStyleKitLayoutResolvedC1'
              'Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QStyleKitStylePrivate.QQStyleKitLayoutResolved,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::QQStyleKitLayoutResolved::
      QQStyleKitLayoutResolved(const
      QStyleKitStylePrivate::QQStyleKitLayoutResolved &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitlayoutresolved.html

      Parameters
      ----------

      other : QStyleKitStylePrivate.QQStyleKitLayoutResolved
        Passed on as a value: Qt reads the C++
        QStyleKitStylePrivate::QQStyleKitLayoutResolved, which stays Python's
        own.
      """
      #  QStyleKitStylePrivate::QQStyleKitLayoutResolved::
      #      QQStyleKitLayoutResolved(const
      #      QStyleKitStylePrivate::QQStyleKitLayoutResolved &other)
      self._noteCreation(
          QStyleKitStylePrivate.QQStyleKitLayoutResolved,
          lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate24QQStyleKitLayoutResolvedC1'
              'ERKS0_',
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

  class QQStyleKitResolved(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStyleKitStylePrivate::QQStyleKitResolved: a plain
    Python object standing in front of one C++
    QStyleKitStylePrivate::QQStyleKitResolved.

    C++ hands a QStyleKitStylePrivate::QQStyleKitResolved around as a copy,
    so every C++ QStyleKitStylePrivate::QQStyleKitResolved behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QStyleKitStylePrivate::QQStyleKitResolved that has
    a ritual and that Python can call so far, 6 names in all: 'isValid',
    'text', 'background', 'handle', 'indicator', 'font'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QStyleKitStylePrivate::QQStyleKitResolved that Python can read are
    attributes, 2 in all: 'reader', 'widget'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QStyleKitStylePrivate::QQStyleKitResolved::~QQStyleKitResolved()': the
      destructor: Python removes its C++
      QStyleKitStylePrivate::QQStyleKitResolved by it, and has no other use
      for it.
    - Qt's 'reads the data member const ControlMetrics *
      QStyleKitStylePrivate::QQStyleKitResolved::metrics': gives
      'QStyleKitStylePrivate::ControlMetrics', which stands beside this class
      inside 'QStyleKitStylePrivate' and cannot be named from here.

    What to expect
    --------------

    - The C++ QStyleKitStylePrivate::QQStyleKitResolved is created at the
      first use, not by 'QStyleKitStylePrivate::QQStyleKitResolved(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStyleKitStylePrivate::QQStyleKitResolved back
      gives a copy the ritual made for Python, in a new cute
      QStyleKitStylePrivate::QQStyleKitResolved.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStyleKitStylePrivate::QQStyleKitResolved'

    #  Qt's '~QStyleKitStylePrivate::QQStyleKitResolved()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QStyleKitStylePrivate::QQStyleKitResolved behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QStyleKitStylePrivate18QQStyleKitResolvedD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStyleKitStylePrivate::QQStyleKitResolved,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    reader = Field()
    widget = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @reader.GET
    def _getReader(self) -> Optional[QQStyleKitReader]:
      """
      Reads Qt's data member 'const QQStyleKitReader *
      QStyleKitStylePrivate::QQStyleKitResolved::reader'.
      """
      #  reads the data member const QQStyleKitReader *
      #      QStyleKitStylePrivate::QQStyleKitResolved::reader
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate18QQStyleKitResolved6reader',
      )
      from . import QQStyleKitReader
      return QQStyleKitReader._cuteAt(address)

    @widget.GET
    def _getWidget(self) -> Optional[QWidget]:
      """
      Reads Qt's data member 'const QWidget *
      QStyleKitStylePrivate::QQStyleKitResolved::widget'.
      """
      #  reads the data member const QWidget *
      #      QStyleKitStylePrivate::QQStyleKitResolved::widget
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate18QQStyleKitResolved6widget',
      )
      from ..QtWidgets import QWidget
      return QWidget._cuteAt(address)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QStyleKitStylePrivate::QQStyleKitResolved::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html
      """
      #  bool QStyleKitStylePrivate::QQStyleKitResolved::isValid() const
      return self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved7isValidEv',
      )

    def text(self) -> Optional[QQStyleKitTextProperties]:
      """
      Calls Qt's 'const QQStyleKitTextProperties
      *QStyleKitStylePrivate::QQStyleKitResolved::text() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html

      Returns
      -------

      Optional[QQStyleKitTextProperties]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitTextProperties
      #      *QStyleKitStylePrivate::QQStyleKitResolved::text() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved4textEv',
      )
      from . import QQStyleKitTextProperties
      return QQStyleKitTextProperties._cuteAt(address)

    def background(self) -> Optional[QQStyleKitDelegateProperties]:
      """
      Calls Qt's 'const QQStyleKitDelegateProperties
      *QStyleKitStylePrivate::QQStyleKitResolved::background() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html

      Returns
      -------

      Optional[QQStyleKitDelegateProperties]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitDelegateProperties
      #      *QStyleKitStylePrivate::QQStyleKitResolved::background() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved10backgroun'
          'dEv',
      )
      from . import QQStyleKitDelegateProperties
      return QQStyleKitDelegateProperties._cuteAt(address)

    def handle(self) -> Optional[QQStyleKitHandleProperties]:
      """
      Calls Qt's 'const QQStyleKitHandleProperties
      *QStyleKitStylePrivate::QQStyleKitResolved::handle() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html

      Returns
      -------

      Optional[QQStyleKitHandleProperties]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitHandleProperties
      #      *QStyleKitStylePrivate::QQStyleKitResolved::handle() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved6handleEv',
      )
      from . import QQStyleKitHandleProperties
      return QQStyleKitHandleProperties._cuteAt(address)

    def indicator(self) -> Optional[QQStyleKitIndicatorWithSubTypes]:
      """
      Calls Qt's 'const QQStyleKitIndicatorWithSubTypes
      *QStyleKitStylePrivate::QQStyleKitResolved::indicator() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html

      Returns
      -------

      Optional[QQStyleKitIndicatorWithSubTypes]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQStyleKitIndicatorWithSubTypes
      #      *QStyleKitStylePrivate::QQStyleKitResolved::indicator() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved9indicatorE'
          'v',
      )
      from . import QQStyleKitIndicatorWithSubTypes
      return QQStyleKitIndicatorWithSubTypes._cuteAt(address)

    def font(self) -> QFont:
      """
      Calls Qt's 'QFont QStyleKitStylePrivate::QQStyleKitResolved::font()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html

      Returns
      -------

      QFont
        A new cute QFont around the copy Qt gave back. Python owns it.
      """
      #  QFont QStyleKitStylePrivate::QQStyleKitResolved::font() const
      address = self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate18QQStyleKitResolved4fontEv',
      )
      from ..QtGui import QFont
      return QFont._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @reader.SET
    def _setReader(self, value: QQStyleKitReader) -> None:
      """
      Writes Qt's data member 'const QQStyleKitReader *
      QStyleKitStylePrivate::QQStyleKitResolved::reader'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQStyleKitReader
      if not isinstance(value, (QQStyleKitReader, NoneType)):
        raise TypeException('reader', value, QQStyleKitReader, NoneType)
      #  writes the data member const QQStyleKitReader *
      #      QStyleKitStylePrivate::QQStyleKitResolved::reader
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate18QQStyleKitResolved6reader',
          self._addressOf(value),
      )

    @widget.SET
    def _setWidget(self, value: QWidget) -> None:
      """
      Writes Qt's data member 'const QWidget *
      QStyleKitStylePrivate::QQStyleKitResolved::widget'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtWidgets import QWidget
      if not isinstance(value, (QWidget, NoneType)):
        raise TypeException('widget', value, QWidget, NoneType)
      #  writes the data member const QWidget *
      #      QStyleKitStylePrivate::QQStyleKitResolved::widget
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate18QQStyleKitResolved6widget',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QQStyleKitResolved:
      """
      Gives a new QStyleKitStylePrivate::QQStyleKitResolved made by Qt's copy
      constructor: a C++ QStyleKitStylePrivate::QQStyleKitResolved of its
      own, which Python owns, holding what this one holds.
      """
      return QStyleKitStylePrivate.QQStyleKitResolved(self)

    def __deepcopy__(self, memo: dict) -> QQStyleKitResolved:
      """As '__copy__': C++ copies a QStyleKitStylePrivate::QQStyleKitResolved whole."""
      return QStyleKitStylePrivate.QQStyleKitResolved(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::QQStyleKitResolved::QQStyleKitResolved()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html
      """
      #  QStyleKitStylePrivate::QQStyleKitResolved::QQStyleKitResolved()
      self._noteCreation(
          QStyleKitStylePrivate.QQStyleKitResolved, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate18QQStyleKitResolvedC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QStyleKitStylePrivate.QQStyleKitResolved,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::QQStyleKitResolved::QQStyleKitResolved(const
      QStyleKitStylePrivate::QQStyleKitResolved &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-qqstylekitresolved.html

      Parameters
      ----------

      other : QStyleKitStylePrivate.QQStyleKitResolved
        Passed on as a value: Qt reads the C++
        QStyleKitStylePrivate::QQStyleKitResolved, which stays Python's own.
      """
      #  QStyleKitStylePrivate::QQStyleKitResolved::QQStyleKitResolved(const
      #      QStyleKitStylePrivate::QQStyleKitResolved &other)
      self._noteCreation(
          QStyleKitStylePrivate.QQStyleKitResolved, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate18QQStyleKitResolvedC1ERKS0_',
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

  class SubElementKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStyleKitStylePrivate::SubElementKey: a plain
    Python object standing in front of one C++
    QStyleKitStylePrivate::SubElementKey.

    C++ hands a QStyleKitStylePrivate::SubElementKey around as a copy, so
    every C++ QStyleKitStylePrivate::SubElementKey behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QStyleKitStylePrivate::SubElementKey that has a
    ritual and that Python can call so far, 2 names in all: 'isValid',
    '__eq__'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QStyleKitStylePrivate::SubElementKey that Python can read
    are attributes, 1 in all: 'widget'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStyleKitStylePrivate::SubElementKey::~SubElementKey()': the
      destructor: Python removes its C++ QStyleKitStylePrivate::SubElementKey
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QStyleKitStylePrivate::SubElementKey is created at the first
      use, not by 'QStyleKitStylePrivate::SubElementKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStyleKitStylePrivate::SubElementKey back gives a
      copy the ritual made for Python, in a new cute
      QStyleKitStylePrivate::SubElementKey.
    """

    #  The classes Qt writes inside QStyleKitStylePrivate::SubElementKey,
    #  each a class in here as in C++.

    class Action(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QStyleKitStylePrivate::SubElementKey::Action: a
      plain Python object standing in front of one C++
      QStyleKitStylePrivate::SubElementKey::Action.

      C++ hands a QStyleKitStylePrivate::SubElementKey::Action around as a
      copy, so every C++ QStyleKitStylePrivate::SubElementKey::Action behind
      a cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QStyleKitStylePrivate::SubElementKey::Action
      that has a ritual and that Python can call so far, 1 name in all:
      '__eq__'. It can be made from Python, in 2 ways; see '__init__'. The
      data members of Qt's QStyleKitStylePrivate::SubElementKey::Action that
      Python can read are attributes, 1 in all: 'action'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QStyleKitStylePrivate::SubElementKey::Action::~Action()': the
        destructor: Python removes its C++
        QStyleKitStylePrivate::SubElementKey::Action by it, and has no other
        use for it.

      What to expect
      --------------

      - The C++ QStyleKitStylePrivate::SubElementKey::Action is created at
        the first use, not by
        'QStyleKitStylePrivate::SubElementKey::Action(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QStyleKitStylePrivate::SubElementKey::Action back
        gives a copy the ritual made for Python, in a new cute
        QStyleKitStylePrivate::SubElementKey::Action.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QStyleKitStylePrivate::SubElementKey::Action'

      #  Qt's '~QStyleKitStylePrivate::SubElementKey::Action()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QStyleKitStylePrivate::SubElementKey::Action behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN21QStyleKitStylePrivate13SubElementKey6ActionD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QStyleKitStylePrivate::SubElementKey::Action, each read and written
      #  by rituals of its own. A member that is a value of a class is read
      #  in place: what reading it gives stands for the member itself, so a
      #  change made through it changes this object, as in C++. One that
      #  cannot be changed has no function writing it, and writing it is
      #  refused.
      action = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @action.GET
      def _getAction(self) -> Optional[QAction]:
        """
        Reads Qt's data member 'const QAction *
        QStyleKitStylePrivate::SubElementKey::Action::action'.
        """
        #  reads the data member const QAction *
        #      QStyleKitStylePrivate::SubElementKey::Action::action
        address = self.uglySide.call(
            'ritual_get_21QStyleKitStylePrivate13SubElementKey6Action6actio'
            'n',
        )
        from ..QtGui import QAction
        return QAction._cuteAt(address)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @action.SET
      def _setAction(self, value: QAction) -> None:
        """
        Writes Qt's data member 'const QAction *
        QStyleKitStylePrivate::SubElementKey::Action::action'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        from ..QtGui import QAction
        if not isinstance(value, (QAction, NoneType)):
          raise TypeException('action', value, QAction, NoneType)
        #  writes the data member const QAction *
        #      QStyleKitStylePrivate::SubElementKey::Action::action
        self.uglySide.call(
            'ritual_set_21QStyleKitStylePrivate13SubElementKey6Action6actio'
            'n',
            self._addressOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Action:
        """
        Gives a new QStyleKitStylePrivate::SubElementKey::Action made by Qt's
        copy constructor: a C++ QStyleKitStylePrivate::SubElementKey::Action
        of its own, which Python owns, holding what this one holds.
        """
        return QStyleKitStylePrivate.SubElementKey.Action(self)

      def __deepcopy__(self, memo: dict) -> Action:
        """As '__copy__': C++ copies a QStyleKitStylePrivate::SubElementKey::Action whole."""
        return QStyleKitStylePrivate.SubElementKey.Action(self)

      @overload(THIS)
      def __eq__(
          self,
          r: QStyleKitStylePrivate.SubElementKey.Action,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(const Action &l, const Action &r)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-action.html

        Parameters
        ----------

        r : QStyleKitStylePrivate.SubElementKey.Action
          Passed on as a value: Qt reads the C++
          QStyleKitStylePrivate::SubElementKey::Action, which stays Python's
          own.
        """
        #  bool operator==(const Action &l, const Action &r)
        return Rituals.callFrom(
            'QtLabsStyleKit',
            'ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKey6ActionES3_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(r),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QStyleKitStylePrivate::SubElementKey::Action::Action()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-action.html
        """
        #  QStyleKitStylePrivate::SubElementKey::Action::Action()
        self._noteCreation(
            QStyleKitStylePrivate.SubElementKey.Action,
            lambda: Rituals.callFrom(
                'QtLabsStyleKit',
                'ritual_ZN21QStyleKitStylePrivate13SubElementKey6ActionC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QStyleKitStylePrivate.SubElementKey.Action,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QStyleKitStylePrivate::SubElementKey::Action::Action(const
        QStyleKitStylePrivate::SubElementKey::Action &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-action.html

        Parameters
        ----------

        other : QStyleKitStylePrivate.SubElementKey.Action
          Passed on as a value: Qt reads the C++
          QStyleKitStylePrivate::SubElementKey::Action, which stays Python's
          own.
        """
        #  QStyleKitStylePrivate::SubElementKey::Action::Action(const
        #      QStyleKitStylePrivate::SubElementKey::Action &other)
        self._noteCreation(
            QStyleKitStylePrivate.SubElementKey.Action,
            lambda: Rituals.callFrom(
                'QtLabsStyleKit',
                'ritual_ZN21QStyleKitStylePrivate13SubElementKey6ActionC1ER'
                'KS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class ItemViewCell(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QStyleKitStylePrivate::SubElementKey::ItemViewCell: a plain Python
      object standing in front of one C++
      QStyleKitStylePrivate::SubElementKey::ItemViewCell.

      C++ hands a QStyleKitStylePrivate::SubElementKey::ItemViewCell around
      as a copy, so every C++
      QStyleKitStylePrivate::SubElementKey::ItemViewCell behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's
      QStyleKitStylePrivate::SubElementKey::ItemViewCell that has a ritual
      and that Python can call so far, 1 name in all: '__eq__'. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QStyleKitStylePrivate::SubElementKey::ItemViewCell that Python can read
      are attributes, 4 in all: 'model', 'internalId', 'row', 'column'; see
      the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QStyleKitStylePrivate::SubElementKey::ItemViewCell::~ItemViewCell(
        )': the destructor: Python removes its C++
        QStyleKitStylePrivate::SubElementKey::ItemViewCell by it, and has no
        other use for it.
      - Qt's 'writes the data member const void *
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::model': a data
        member of a type Python has no way to hand over yet.

      What to expect
      --------------

      - The C++ QStyleKitStylePrivate::SubElementKey::ItemViewCell is created
        at the first use, not by
        'QStyleKitStylePrivate::SubElementKey::ItemViewCell(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QStyleKitStylePrivate::SubElementKey::ItemViewCell back gives a copy
        the ritual made for Python, in a new cute
        QStyleKitStylePrivate::SubElementKey::ItemViewCell.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QStyleKitStylePrivate::SubElementKey::ItemViewCell'

      #  Qt's '~QStyleKitStylePrivate::SubElementKey::ItemViewCell()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QStyleKitStylePrivate::SubElementKey::ItemViewCell behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN21QStyleKitStylePrivate13SubElementKey12ItemViewCellD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QStyleKitStylePrivate::SubElementKey::ItemViewCell, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      model = Field()
      internalId = Field()
      row = Field()
      column = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @model.GET
      def _getModel(self) -> Optional[int]:
        """
        Reads Qt's data member 'const void *
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::model'.
        """
        #  reads the data member const void *
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell::model
        return self.uglySide.call(
            'ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCel'
            'l5model',
        )

      @internalId.GET
      def _getInternalId(self) -> int:
        """
        Reads Qt's data member 'quintptr
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::internalId'.
        """
        #  reads the data member quintptr
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell::internalId
        return self.uglySide.call(
            'ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCel'
            'l10internalId',
        )

      @row.GET
      def _getRow(self) -> int:
        """
        Reads Qt's data member 'int
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::row'.
        """
        #  reads the data member int
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell::row
        return self.uglySide.call(
            'ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCel'
            'l3row',
        )

      @column.GET
      def _getColumn(self) -> int:
        """
        Reads Qt's data member 'int
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::column'.
        """
        #  reads the data member int
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell::column
        return self.uglySide.call(
            'ritual_get_21QStyleKitStylePrivate13SubElementKey12ItemViewCel'
            'l6column',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @internalId.SET
      def _setInternalId(self, value: int) -> None:
        """
        Writes Qt's data member 'quintptr
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::internalId'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('internalId', value, int)
        #  writes the data member quintptr
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell::internalId
        self.uglySide.call(
            'ritual_set_21QStyleKitStylePrivate13SubElementKey12ItemViewCel'
            'l10internalId',
            value,
        )

      @row.SET
      def _setRow(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::row'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('row', value, int)
        #  writes the data member int
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell::row
        self.uglySide.call(
            'ritual_set_21QStyleKitStylePrivate13SubElementKey12ItemViewCel'
            'l3row',
            value,
        )

      @column.SET
      def _setColumn(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QStyleKitStylePrivate::SubElementKey::ItemViewCell::column'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('column', value, int)
        #  writes the data member int
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell::column
        self.uglySide.call(
            'ritual_set_21QStyleKitStylePrivate13SubElementKey12ItemViewCel'
            'l6column',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> ItemViewCell:
        """
        Gives a new QStyleKitStylePrivate::SubElementKey::ItemViewCell made
        by Qt's copy constructor: a C++
        QStyleKitStylePrivate::SubElementKey::ItemViewCell of its own, which
        Python owns, holding what this one holds.
        """
        return QStyleKitStylePrivate.SubElementKey.ItemViewCell(self)

      def __deepcopy__(self, memo: dict) -> ItemViewCell:
        """As '__copy__': C++ copies a QStyleKitStylePrivate::SubElementKey::ItemViewCell whole."""
        return QStyleKitStylePrivate.SubElementKey.ItemViewCell(self)

      @overload(THIS)
      def __eq__(
          self,
          r: QStyleKitStylePrivate.SubElementKey.ItemViewCell,
      ) -> bool:
        """
        Calls Qt's 'bool operator==(const ItemViewCell &l, const ItemViewCell
        &r)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-itemviewcell.html

        Parameters
        ----------

        r : QStyleKitStylePrivate.SubElementKey.ItemViewCell
          Passed on as a value: Qt reads the C++
          QStyleKitStylePrivate::SubElementKey::ItemViewCell, which stays
          Python's own.
        """
        #  bool operator==(const ItemViewCell &l, const ItemViewCell &r)
        return Rituals.callFrom(
            'QtLabsStyleKit',
            'ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKey12ItemViewC'
            'ellES3_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(r),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QStyleKitStylePrivate::SubElementKey::ItemViewCell::ItemViewCell()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-itemviewcell.html
        """
        #  QStyleKitStylePrivate::SubElementKey::ItemViewCell::ItemViewCell()
        self._noteCreation(
            QStyleKitStylePrivate.SubElementKey.ItemViewCell,
            lambda: Rituals.callFrom(
                'QtLabsStyleKit',
                'ritual_ZN21QStyleKitStylePrivate13SubElementKey12ItemViewC'
                'ellC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QStyleKitStylePrivate.SubElementKey.ItemViewCell,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QStyleKitStylePrivate::SubElementKey::ItemViewCell::ItemViewCell(
        const QStyleKitStylePrivate::SubElementKey::ItemViewCell &other)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-itemviewcell.html

        Parameters
        ----------

        other : QStyleKitStylePrivate.SubElementKey.ItemViewCell
          Passed on as a value: Qt reads the C++
          QStyleKitStylePrivate::SubElementKey::ItemViewCell, which stays
          Python's own.
        """
        #  QStyleKitStylePrivate::SubElementKey::ItemViewCell::
        #      ItemViewCell(const
        #      QStyleKitStylePrivate::SubElementKey::ItemViewCell &other)
        self._noteCreation(
            QStyleKitStylePrivate.SubElementKey.ItemViewCell,
            lambda: Rituals.callFrom(
                'QtLabsStyleKit',
                'ritual_ZN21QStyleKitStylePrivate13SubElementKey12ItemViewC'
                'ellC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Tab(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QStyleKitStylePrivate::SubElementKey::Tab: a
      plain Python object standing in front of one C++
      QStyleKitStylePrivate::SubElementKey::Tab.

      C++ hands a QStyleKitStylePrivate::SubElementKey::Tab around as a copy,
      so every C++ QStyleKitStylePrivate::SubElementKey::Tab behind a cute
      one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QStyleKitStylePrivate::SubElementKey::Tab that
      has a ritual and that Python can call so far, 1 name in all: '__eq__'.
      It can be made from Python, in 2 ways; see '__init__'. The data members
      of Qt's QStyleKitStylePrivate::SubElementKey::Tab that Python can read
      are attributes, 1 in all: 'index'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QStyleKitStylePrivate::SubElementKey::Tab::~Tab()': the
        destructor: Python removes its C++
        QStyleKitStylePrivate::SubElementKey::Tab by it, and has no other use
        for it.

      What to expect
      --------------

      - The C++ QStyleKitStylePrivate::SubElementKey::Tab is created at the
        first use, not by 'QStyleKitStylePrivate::SubElementKey::Tab(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QStyleKitStylePrivate::SubElementKey::Tab back
        gives a copy the ritual made for Python, in a new cute
        QStyleKitStylePrivate::SubElementKey::Tab.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QStyleKitStylePrivate::SubElementKey::Tab'

      #  Qt's '~QStyleKitStylePrivate::SubElementKey::Tab()'. Naming it makes
      #  this a value class: Python owns every C++
      #  QStyleKitStylePrivate::SubElementKey::Tab behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN21QStyleKitStylePrivate13SubElementKey3TabD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QStyleKitStylePrivate::SubElementKey::Tab,
      #  each read and written by rituals of its own. A member that is a
      #  value of a class is read in place: what reading it gives stands for
      #  the member itself, so a change made through it changes this object,
      #  as in C++. One that cannot be changed has no function writing it,
      #  and writing it is refused.
      index = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @index.GET
      def _getIndex(self) -> int:
        """
        Reads Qt's data member 'int
        QStyleKitStylePrivate::SubElementKey::Tab::index'.
        """
        #  reads the data member int
        #      QStyleKitStylePrivate::SubElementKey::Tab::index
        return self.uglySide.call(
            'ritual_get_21QStyleKitStylePrivate13SubElementKey3Tab5index',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @index.SET
      def _setIndex(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QStyleKitStylePrivate::SubElementKey::Tab::index'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('index', value, int)
        #  writes the data member int
        #      QStyleKitStylePrivate::SubElementKey::Tab::index
        self.uglySide.call(
            'ritual_set_21QStyleKitStylePrivate13SubElementKey3Tab5index',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Tab:
        """
        Gives a new QStyleKitStylePrivate::SubElementKey::Tab made by Qt's
        copy constructor: a C++ QStyleKitStylePrivate::SubElementKey::Tab of
        its own, which Python owns, holding what this one holds.
        """
        return QStyleKitStylePrivate.SubElementKey.Tab(self)

      def __deepcopy__(self, memo: dict) -> Tab:
        """As '__copy__': C++ copies a QStyleKitStylePrivate::SubElementKey::Tab whole."""
        return QStyleKitStylePrivate.SubElementKey.Tab(self)

      @overload(THIS)
      def __eq__(self, r: QStyleKitStylePrivate.SubElementKey.Tab) -> bool:
        """
        Calls Qt's 'bool operator==(const Tab &l, const Tab &r)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-tab.html

        Parameters
        ----------

        r : QStyleKitStylePrivate.SubElementKey.Tab
          Passed on as a value: Qt reads the C++
          QStyleKitStylePrivate::SubElementKey::Tab, which stays Python's
          own.
        """
        #  bool operator==(const Tab &l, const Tab &r)
        return Rituals.callFrom(
            'QtLabsStyleKit',
            'ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKey3TabES3_',
            CuteMixin._valueOf(self), CuteMixin._valueOf(r),
        )

      @overload.fallback
      def __eq__(self, *args: object) -> object:
        """
        Tells Python that no function of this name takes what it was
        handed, with Python's own word for it. Python then asks the
        other side of the operator.
        """
        return NotImplemented

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QStyleKitStylePrivate::SubElementKey::Tab::Tab()', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-tab.html
        """
        #  QStyleKitStylePrivate::SubElementKey::Tab::Tab()
        self._noteCreation(
            QStyleKitStylePrivate.SubElementKey.Tab,
            lambda: Rituals.callFrom(
                'QtLabsStyleKit',
                'ritual_ZN21QStyleKitStylePrivate13SubElementKey3TabC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QStyleKitStylePrivate.SubElementKey.Tab,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QStyleKitStylePrivate::SubElementKey::Tab::Tab(const
        QStyleKitStylePrivate::SubElementKey::Tab &other)', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey-tab.html

        Parameters
        ----------

        other : QStyleKitStylePrivate.SubElementKey.Tab
          Passed on as a value: Qt reads the C++
          QStyleKitStylePrivate::SubElementKey::Tab, which stays Python's
          own.
        """
        #  QStyleKitStylePrivate::SubElementKey::Tab::Tab(const
        #      QStyleKitStylePrivate::SubElementKey::Tab &other)
        self._noteCreation(
            QStyleKitStylePrivate.SubElementKey.Tab,
            lambda: Rituals.callFrom(
                'QtLabsStyleKit',
                'ritual_ZN21QStyleKitStylePrivate13SubElementKey3TabC1ERKS1'
                '_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStyleKitStylePrivate::SubElementKey'

    #  Qt's '~QStyleKitStylePrivate::SubElementKey()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QStyleKitStylePrivate::SubElementKey behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN21QStyleKitStylePrivate13SubElementKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStyleKitStylePrivate::SubElementKey, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    widget = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @widget.GET
    def _getWidget(self) -> Optional[QWidget]:
      """
      Reads Qt's data member 'const QWidget *
      QStyleKitStylePrivate::SubElementKey::widget'.
      """
      #  reads the data member const QWidget *
      #      QStyleKitStylePrivate::SubElementKey::widget
      address = self.uglySide.call(
          'ritual_get_21QStyleKitStylePrivate13SubElementKey6widget',
      )
      from ..QtWidgets import QWidget
      return QWidget._cuteAt(address)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QStyleKitStylePrivate::SubElementKey::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey.html#isValid
      """
      #  bool QStyleKitStylePrivate::SubElementKey::isValid() const
      return self.uglySide.call(
          'ritual_ZNK21QStyleKitStylePrivate13SubElementKey7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @widget.SET
    def _setWidget(self, value: QWidget) -> None:
      """
      Writes Qt's data member 'const QWidget *
      QStyleKitStylePrivate::SubElementKey::widget'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtWidgets import QWidget
      if not isinstance(value, (QWidget, NoneType)):
        raise TypeException('widget', value, QWidget, NoneType)
      #  writes the data member const QWidget *
      #      QStyleKitStylePrivate::SubElementKey::widget
      self.uglySide.call(
          'ritual_set_21QStyleKitStylePrivate13SubElementKey6widget',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SubElementKey:
      """
      Gives a new QStyleKitStylePrivate::SubElementKey made by Qt's copy
      constructor: a C++ QStyleKitStylePrivate::SubElementKey of its own,
      which Python owns, holding what this one holds.
      """
      return QStyleKitStylePrivate.SubElementKey(self)

    def __deepcopy__(self, memo: dict) -> SubElementKey:
      """As '__copy__': C++ copies a QStyleKitStylePrivate::SubElementKey whole."""
      return QStyleKitStylePrivate.SubElementKey(self)

    @overload(THIS)
    def __eq__(self, r: QStyleKitStylePrivate.SubElementKey) -> bool:
      """
      Calls Qt's 'bool operator==(const SubElementKey &l, const SubElementKey
      &r)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey.html

      Parameters
      ----------

      r : QStyleKitStylePrivate.SubElementKey
        Passed on as a value: Qt reads the C++
        QStyleKitStylePrivate::SubElementKey, which stays Python's own.
      """
      #  bool operator==(const SubElementKey &l, const SubElementKey &r)
      return Rituals.callFrom(
          'QtLabsStyleKit',
          'ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKeyES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(r),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::SubElementKey::SubElementKey()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey.html
      """
      #  QStyleKitStylePrivate::SubElementKey::SubElementKey()
      self._noteCreation(
          QStyleKitStylePrivate.SubElementKey, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate13SubElementKeyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QStyleKitStylePrivate.SubElementKey) -> None:
      """
      Notes what was given, for Qt's
      'QStyleKitStylePrivate::SubElementKey::SubElementKey(const
      QStyleKitStylePrivate::SubElementKey &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstylekitstyleprivate-subelementkey.html

      Parameters
      ----------

      other : QStyleKitStylePrivate.SubElementKey
        Passed on as a value: Qt reads the C++
        QStyleKitStylePrivate::SubElementKey, which stays Python's own.
      """
      #  QStyleKitStylePrivate::SubElementKey::SubElementKey(const
      #      QStyleKitStylePrivate::SubElementKey &other)
      self._noteCreation(
          QStyleKitStylePrivate.SubElementKey, lambda: Rituals.callFrom(
              'QtLabsStyleKit',
              'ritual_ZN21QStyleKitStylePrivate13SubElementKeyC1ERKS0_',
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
  @overload(QStyleOption, QWidget)
  @overload(QStyleOption, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def subElementKeyForOption(
      opt: Optional[QStyleOption],
      widget: Optional[QWidget],
  ) -> SubElementKey:
    """
    Calls Qt's 'SubElementKey
    QStyleKitStylePrivate::subElementKeyForOption(const QStyleOption *opt,
    const QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#subElementKeyForOption

    Parameters
    ----------

    opt : Optional[QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    SubElementKey
      A new cute QStyleKitStylePrivate::SubElementKey around the copy Qt gave
      back. Python owns it.
    """
    #  SubElementKey QStyleKitStylePrivate::subElementKeyForOption(const
    #      QStyleOption *opt, const QWidget *widget)
    address = Rituals.callFrom(
        'QtLabsStyleKit',
        'ritual_ZN21QStyleKitStylePrivate22subElementKeyForOptionEPK12QStyl'
        'eOptionPK7QWidget',
        CuteMixin._addressOf(opt), CuteMixin._addressOf(widget),
    )
    return QStyleKitStylePrivate.SubElementKey._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleKitStylePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleKitStylePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  qmlEngine = Field()
  style = Field()
  defaultStyle = Field()
  sharedReader = Field()
  subElementReader = Field()
  stylePath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlEngine.GET
  def _getQmlEngine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QQmlEngine * QStyleKitStylePrivate::qmlEngine'.
    """
    #  reads the data member QQmlEngine * QStyleKitStylePrivate::qmlEngine
    address = self.uglySide.call(
        'ritual_get_21QStyleKitStylePrivate9qmlEngine',
    )
    from ..QtQml import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @style.GET
  def _getStyle(self) -> Optional[QQStyleKitStyle]:
    """
    Reads Qt's data member 'QQStyleKitStyle * QStyleKitStylePrivate::style'.
    """
    #  reads the data member QQStyleKitStyle * QStyleKitStylePrivate::style
    address = self.uglySide.call('ritual_get_21QStyleKitStylePrivate5style')
    from . import QQStyleKitStyle
    return QQStyleKitStyle._cuteAt(address)

  @defaultStyle.GET
  def _getDefaultStyle(self) -> Optional[QQStyleKitStyle]:
    """
    Reads Qt's data member 'QQStyleKitStyle *
    QStyleKitStylePrivate::defaultStyle'.
    """
    #  reads the data member QQStyleKitStyle *
    #      QStyleKitStylePrivate::defaultStyle
    address = self.uglySide.call(
        'ritual_get_21QStyleKitStylePrivate12defaultStyle',
    )
    from . import QQStyleKitStyle
    return QQStyleKitStyle._cuteAt(address)

  @sharedReader.GET
  def _getSharedReader(self) -> Optional[QQStyleKitReader]:
    """
    Reads Qt's data member 'QQStyleKitReader *
    QStyleKitStylePrivate::sharedReader'.
    """
    #  reads the data member QQStyleKitReader *
    #      QStyleKitStylePrivate::sharedReader
    address = self.uglySide.call(
        'ritual_get_21QStyleKitStylePrivate12sharedReader',
    )
    return QQStyleKitReader._cuteAt(address)

  @subElementReader.GET
  def _getSubElementReader(self) -> Optional[QQStyleKitReader]:
    """
    Reads Qt's data member 'QQStyleKitReader *
    QStyleKitStylePrivate::subElementReader'.
    """
    #  reads the data member QQStyleKitReader *
    #      QStyleKitStylePrivate::subElementReader
    address = self.uglySide.call(
        'ritual_get_21QStyleKitStylePrivate16subElementReader',
    )
    return QQStyleKitReader._cuteAt(address)

  @stylePath.GET
  def _getStylePath(self) -> str:
    """
    Reads Qt's data member 'QString QStyleKitStylePrivate::stylePath'.
    """
    #  reads the data member QString QStyleKitStylePrivate::stylePath
    return self.uglySide.call('ritual_get_21QStyleKitStylePrivate9stylePath')

  def effectiveStyle(self) -> Optional[QQStyleKitStyle]:
    """
    Calls Qt's 'QQStyleKitStyle *QStyleKitStylePrivate::effectiveStyle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#effectiveStyle

    Returns
    -------

    Optional[QQStyleKitStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQStyleKitStyle *QStyleKitStylePrivate::effectiveStyle() const
    address = self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate14effectiveStyleEv',
    )
    from . import QQStyleKitStyle
    return QQStyleKitStyle._cuteAt(address)

  def ensureSharedReader(self) -> Optional[QQStyleKitReader]:
    """
    Calls Qt's 'QQStyleKitReader *QStyleKitStylePrivate::ensureSharedReader()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#ensureSharedReader

    Returns
    -------

    Optional[QQStyleKitReader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQStyleKitReader *QStyleKitStylePrivate::ensureSharedReader() const
    address = self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate18ensureSharedReaderEv',
    )
    return QQStyleKitReader._cuteAt(address)

  def ensureSubElementReader(self) -> Optional[QQStyleKitReader]:
    """
    Calls Qt's 'QQStyleKitReader
    *QStyleKitStylePrivate::ensureSubElementReader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#ensureSubElementReader

    Returns
    -------

    Optional[QQStyleKitReader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQStyleKitReader *QStyleKitStylePrivate::ensureSubElementReader()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate22ensureSubElementReaderEv',
    )
    return QQStyleKitReader._cuteAt(address)

  @overload(QQStyleKitReader.ControlType, QStyle.State)
  @overload(QQStyleKitReader.ControlType, QStyle.State, QWidget)
  @overload(QQStyleKitReader.ControlType, QStyle.State, NoneType)
  def resolvedStateFor(
      self,
      type: QQStyleKitReader.ControlType,
      state: QStyle.State,
      widget: Optional[QWidget] = None,
  ) -> QQSK.State:
    """
    Calls Qt's 'QQSK::State
    QStyleKitStylePrivate::resolvedStateFor(QQStyleKitReader::ControlType
    type, QStyle::State state, const QWidget *widget) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#resolvedStateFor

    Parameters
    ----------

    type : QQStyleKitReader.ControlType
      Passed on as its number.

    state : QStyle.State
      Passed on as its number.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QQSK.State
      The value standing for the combination Qt gave back.
    """
    #  QQSK::State QStyleKitStylePrivate::resolvedStateFor(QQStyleKitReader::
    #      ControlType type, QStyle::State state, const QWidget *widget)
    #      const
    return QQSK.State(self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate16resolvedStateForEN16QQStyleKitR'
        'eader11ControlTypeE6QFlagsIN6QStyle9StateFlagEEPK7QWidget',
        type.value, state.value, self._addressOf(widget),
    ))

  @overload(QRect, QSize, int, QMargins, QMargins)
  def getAlignedRectInContainer(
      self,
      container: QRect,
      indicatorSize: QSize,
      alignment: int,
      padding: QMargins,
      indicatorMargins: QMargins,
  ) -> QRect:
    """
    Calls Qt's 'QRect QStyleKitStylePrivate::getAlignedRectInContainer(const
    QRect &container, const QSize &indicatorSize, uint alignment, const
    QMargins &padding, const QMargins &indicatorMargins) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html

    Parameters
    ----------

    container : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    indicatorSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    alignment : int
      Passed on as it is.

    padding : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.

    indicatorMargins : QMargins
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QStyleKitStylePrivate::getAlignedRectInContainer(const QRect
    #      &container, const QSize &indicatorSize, uint alignment, const
    #      QMargins &padding, const QMargins &indicatorMargins) const
    address = self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate25getAlignedRectInContainerERK5QR'
        'ectRK5QSizejRK8QMarginsS8_',
        self._valueOf(container), self._valueOf(indicatorSize), alignment,
        self._valueOf(padding, 'QMargins'), self._valueOf(indicatorMargins,
        'QMargins'),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlEngine.SET
  def _setQmlEngine(self, value: QQmlEngine) -> None:
    """
    Writes Qt's data member 'QQmlEngine * QStyleKitStylePrivate::qmlEngine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlEngine
    if not isinstance(value, (QQmlEngine, NoneType)):
      raise TypeException('qmlEngine', value, QQmlEngine, NoneType)
    #  writes the data member QQmlEngine * QStyleKitStylePrivate::qmlEngine
    self.uglySide.call(
        'ritual_set_21QStyleKitStylePrivate9qmlEngine',
        self._addressOf(value),
    )

  @style.SET
  def _setStyle(self, value: QQStyleKitStyle) -> None:
    """
    Writes Qt's data member 'QQStyleKitStyle * QStyleKitStylePrivate::style'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQStyleKitStyle
    if not isinstance(value, (QQStyleKitStyle, NoneType)):
      raise TypeException('style', value, QQStyleKitStyle, NoneType)
    #  writes the data member QQStyleKitStyle * QStyleKitStylePrivate::style
    self.uglySide.call(
        'ritual_set_21QStyleKitStylePrivate5style', self._addressOf(value),
    )

  @defaultStyle.SET
  def _setDefaultStyle(self, value: QQStyleKitStyle) -> None:
    """
    Writes Qt's data member 'QQStyleKitStyle *
    QStyleKitStylePrivate::defaultStyle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQStyleKitStyle
    if not isinstance(value, (QQStyleKitStyle, NoneType)):
      raise TypeException('defaultStyle', value, QQStyleKitStyle, NoneType)
    #  writes the data member QQStyleKitStyle *
    #      QStyleKitStylePrivate::defaultStyle
    self.uglySide.call(
        'ritual_set_21QStyleKitStylePrivate12defaultStyle',
        self._addressOf(value),
    )

  @sharedReader.SET
  def _setSharedReader(self, value: QQStyleKitReader) -> None:
    """
    Writes Qt's data member 'QQStyleKitReader *
    QStyleKitStylePrivate::sharedReader'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQStyleKitReader, NoneType)):
      raise TypeException('sharedReader', value, QQStyleKitReader, NoneType)
    #  writes the data member QQStyleKitReader *
    #      QStyleKitStylePrivate::sharedReader
    self.uglySide.call(
        'ritual_set_21QStyleKitStylePrivate12sharedReader',
        self._addressOf(value),
    )

  @subElementReader.SET
  def _setSubElementReader(self, value: QQStyleKitReader) -> None:
    """
    Writes Qt's data member 'QQStyleKitReader *
    QStyleKitStylePrivate::subElementReader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQStyleKitReader, NoneType)):
      raise TypeException(
          'subElementReader', value, QQStyleKitReader, NoneType)
    #  writes the data member QQStyleKitReader *
    #      QStyleKitStylePrivate::subElementReader
    self.uglySide.call(
        'ritual_set_21QStyleKitStylePrivate16subElementReader',
        self._addressOf(value),
    )

  @stylePath.SET
  def _setStylePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleKitStylePrivate::stylePath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('stylePath', value, str)
    #  writes the data member QString QStyleKitStylePrivate::stylePath
    self.uglySide.call('ritual_set_21QStyleKitStylePrivate9stylePath', value)

  @overload(QWidget, QFont)
  @overload(NoneType, QFont)
  def setStyleFont(
      self,
      widget: Optional[QWidget],
      styleFont: QFont,
  ) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::setStyleFont(QWidget *widget,
    const QFont &styleFont)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#setStyleFont

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    styleFont : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QStyleKitStylePrivate::setStyleFont(QWidget *widget, const QFont
    #      &styleFont)
    self.uglySide.call(
        'ritual_ZN21QStyleKitStylePrivate12setStyleFontEP7QWidgetRK5QFont',
        self._addressOf(widget), self._valueOf(styleFont),
    )

  @overload(QWidget, QPalette)
  @overload(NoneType, QPalette)
  def setStylePalette(
      self,
      widget: Optional[QWidget],
      stylePalette: QPalette,
  ) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::setStylePalette(QWidget *widget,
    const QPalette &stylePalette) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#setStylePalette

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stylePalette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QStyleKitStylePrivate::setStylePalette(QWidget *widget, const
    #      QPalette &stylePalette) const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate15setStylePaletteEP7QWidgetRK8QPa'
        'lette',
        self._addressOf(widget), self._valueOf(stylePalette),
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
    'QStyleKitStylePrivate::QStyleKitStylePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#QStyleKitStylePrivate
    """
    #  QStyleKitStylePrivate::QStyleKitStylePrivate()
    self._noteCreation(QStyleKitStylePrivate, lambda: Rituals.callFrom(
        'QtLabsStyleKit', 'ritual_ZN21QStyleKitStylePrivateC1Ev',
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

  def q_func(self) -> Optional[QStyleKitStyle]:
    """
    Calls Qt's 'QStyleKitStyle *QStyleKitStylePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qstylekitstyleprivate.html#q_func

    Returns
    -------

    Optional[QStyleKitStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyleKitStyle *QStyleKitStylePrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QStyleKitStylePrivate6q_funcEv')
    from . import QStyleKitStyle
    return QStyleKitStyle._cuteAt(address)

  @overload(QWidget)
  @overload(NoneType)
  def unsetStyleFont(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::unsetStyleFont(QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#unsetStyleFont

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::unsetStyleFont(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN21QStyleKitStylePrivate14unsetStyleFontEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def unsetStylePalette(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::unsetStylePalette(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#unsetStylePalette

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::unsetStylePalette(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN21QStyleKitStylePrivate17unsetStylePaletteEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QWidget)
  @overload(NoneType)
  def cleanupWidgetReader(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::cleanupWidgetReader(const QWidget
    *widget) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#cleanupWidgetReader

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::cleanupWidgetReader(const QWidget *widget)
    #      const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate19cleanupWidgetReaderEPK7QWidget',
        self._addressOf(widget),
    )

  @overload(QObject)
  @overload(NoneType)
  def onWidgetDestroyed(self, w: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::onWidgetDestroyed(QObject *w)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#onWidgetDestroyed

    Parameters
    ----------

    w : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::onWidgetDestroyed(QObject *w) const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate17onWidgetDestroyedEP7QObject',
        self._addressOf(w, 'QObject'),
    )

  @overload(QWidget)
  @overload(NoneType)
  def cleanupSubElements(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::cleanupSubElements(const QWidget
    *widget) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#cleanupSubElements

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::cleanupSubElements(const QWidget *widget)
    #      const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate18cleanupSubElementsEPK7QWidget',
        self._addressOf(widget),
    )

  def clearAllSubElements(self) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::clearAllSubElements() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#clearAllSubElements
    """
    #  void QStyleKitStylePrivate::clearAllSubElements() const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate19clearAllSubElementsEv',
    )

  def clearMetricsCache(self) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::clearMetricsCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#clearMetricsCache
    """
    #  void QStyleKitStylePrivate::clearMetricsCache()
    self.uglySide.call(
        'ritual_ZN21QStyleKitStylePrivate17clearMetricsCacheEv',
    )

  @overload(QQStyleKitDelegateProperties, QRectF, QPainter)
  @overload(QQStyleKitDelegateProperties, QRectF, NoneType)
  @overload(NoneType, QRectF, QPainter)
  @overload(NoneType, QRectF, NoneType)
  def drawStyledItemRect(
      self,
      props: Optional[QQStyleKitDelegateProperties],
      rect: QRectF,
      p: Optional[QPainter],
  ) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::drawStyledItemRect(const
    QQStyleKitDelegateProperties *a0, const QRectF &rect, QPainter *p)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#drawStyledItemRect

    Parameters
    ----------

    props : Optional[QQStyleKitDelegateProperties]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::drawStyledItemRect(const
    #      QQStyleKitDelegateProperties *a0, const QRectF &rect, QPainter *p)
    #      const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate18drawStyledItemRectEPK28QQStyleK'
        'itDelegatePropertiesRK6QRectFP8QPainter',
        self._addressOf(props), self._valueOf(rect), self._addressOf(p),
    )

  @overload(QQStyleKitDelegateProperties, QRectF, QPainter)
  @overload(QQStyleKitDelegateProperties, QRectF, NoneType)
  @overload(NoneType, QRectF, QPainter)
  @overload(NoneType, QRectF, NoneType)
  def drawStyledItemContents(
      self,
      props: Optional[QQStyleKitDelegateProperties],
      rect: QRectF,
      p: Optional[QPainter],
  ) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::drawStyledItemContents(const
    QQStyleKitDelegateProperties *a0, const QRectF &rect, QPainter *p)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#drawStyledItemContents

    Parameters
    ----------

    props : Optional[QQStyleKitDelegateProperties]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::drawStyledItemContents(const
    #      QQStyleKitDelegateProperties *a0, const QRectF &rect, QPainter *p)
    #      const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate22drawStyledItemContentsEPK28QQSt'
        'yleKitDelegatePropertiesRK6QRectFP8QPainter',
        self._addressOf(props), self._valueOf(rect), self._addressOf(p),
    )

  @overload(QQStyleKitImageProperties, QRectF, float, QPainter)
  @overload(QQStyleKitImageProperties, QRectF, float, NoneType)
  @overload(NoneType, QRectF, float, QPainter)
  @overload(NoneType, QRectF, float, NoneType)
  def drawStyledItemImage(
      self,
      image: Optional[QQStyleKitImageProperties],
      rect: QRectF,
      opacity: float,
      p: Optional[QPainter],
  ) -> None:
    """
    Calls Qt's 'void QStyleKitStylePrivate::drawStyledItemImage(const
    QQStyleKitImageProperties *image, const QRectF &rect, qreal opacity,
    QPainter *p) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylekitstyleprivate.html#drawStyledItemImage

    Parameters
    ----------

    image : Optional[QQStyleKitImageProperties]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    opacity : float
      Passed on as it is.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleKitStylePrivate::drawStyledItemImage(const
    #      QQStyleKitImageProperties *image, const QRectF &rect, qreal
    #      opacity, QPainter *p) const
    self.uglySide.call(
        'ritual_ZNK21QStyleKitStylePrivate19drawStyledItemImageEPK25QQStyle'
        'KitImagePropertiesRK6QRectFdP8QPainter',
        self._addressOf(image), self._valueOf(rect), opacity,
        self._addressOf(p),
    )

  @staticmethod
  def drawControlIndicator(*__, **_) -> Never:
    """
    Qt's 'void QStyleKitStylePrivate::drawControlIndicator(const
    QQStyleKitDelegateProperties *indicator, const QRectF &rect, QPainter *p)
    const': leans on 'QQStyleKitIndicatorProperties::staticMetaObject', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.drawControlIndicator' has no cute function "
        "yet. Qt's 'void QStyleKitStylePrivate::drawControlIndicator(const "
        "QQStyleKitDelegateProperties *indicator, const QRectF &rect, "
        "QPainter *p) const': leans on "
        "'QQStyleKitIndicatorProperties::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def drawControlText(*__, **_) -> Never:
    """
    Qt's 'void QStyleKitStylePrivate::drawControlText(const
    QQStyleKitTextProperties *textProps, const QFont &font, const QRect
    &rect, const QString &text, uint textFlags, QPainter *p, Qt::Alignment
    defaultAlignment) const': leans on 'QQStyleKitDebug::groupBeingRead',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.drawControlText' has no cute function yet. "
        "Qt's 'void QStyleKitStylePrivate::drawControlText(const "
        "QQStyleKitTextProperties *textProps, const QFont &font, const "
        "QRect &rect, const QString &text, uint textFlags, QPainter *p, "
        "Qt::Alignment defaultAlignment) const': leans on "
        "'QQStyleKitDebug::groupBeingRead', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def ensureDefaultStyle(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitStyle *QStyleKitStylePrivate::ensureDefaultStyle()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'lcStyleKit'; did you mean
    'QQStyleKit'?.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.ensureDefaultStyle' has no cute function "
        "yet. Qt's 'QQStyleKitStyle "
        "*QStyleKitStylePrivate::ensureDefaultStyle()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'lcStyleKit'; did you mean "
        "'QQStyleKit'?.")

  @staticmethod
  def loadStyle(*__, **_) -> Never:
    """
    Qt's 'bool QStyleKitStylePrivate::loadStyle()': leans on
    'QStyleKitStylePrivate::refreshStyleFont(QWidget*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.loadStyle' has no cute function yet. Qt's "
        "'bool QStyleKitStylePrivate::loadStyle()': leans on "
        "'QStyleKitStylePrivate::refreshStyleFont(QWidget*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def metricsFor(*__, **_) -> Never:
    """
    Qt's 'const ControlMetrics
    &QStyleKitStylePrivate::metricsFor(QQStyleKitReader::ControlType type,
    QQSK::State state) const': leans on 'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.metricsFor' has no cute function yet. Qt's "
        "'const ControlMetrics "
        "&QStyleKitStylePrivate::metricsFor(QQStyleKitReader::ControlType "
        "type, QQSK::State state) const': leans on "
        "'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def metricsForReader(*__, **_) -> Never:
    """
    Qt's 'ControlMetrics
    QStyleKitStylePrivate::metricsForReader(QQStyleKitReader *reader) const':
    leans on 'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.metricsForReader' has no cute function yet. "
        "Qt's 'ControlMetrics "
        "QStyleKitStylePrivate::metricsForReader(QQStyleKitReader *reader) "
        "const': leans on 'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def readerForWidget(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitReader *QStyleKitStylePrivate::readerForWidget(const
    QWidget *widget) const': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'controlTypeForWidget'.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.readerForWidget' has no cute function yet. "
        "Qt's 'QQStyleKitReader "
        "*QStyleKitStylePrivate::readerForWidget(const QWidget *widget) "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'controlTypeForWidget'.")

  @staticmethod
  def refreshStyleFont(*__, **_) -> Never:
    """
    Qt's 'void QStyleKitStylePrivate::refreshStyleFont(QWidget *widget)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'controlTypeForWidget'.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.refreshStyleFont' has no cute function yet. "
        "Qt's 'void QStyleKitStylePrivate::refreshStyleFont(QWidget "
        "*widget)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'controlTypeForWidget'.")

  @staticmethod
  def refreshStylePalette(*__, **_) -> Never:
    """
    Qt's 'void QStyleKitStylePrivate::refreshStylePalette(QWidget *widget)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'controlTypeForWidget'.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.refreshStylePalette' has no cute function "
        "yet. Qt's 'void QStyleKitStylePrivate::refreshStylePalette(QWidget "
        "*widget)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'controlTypeForWidget'.")

  @staticmethod
  def resolve(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitResolved QStyleKitStylePrivate::resolve(const QWidget *w,
    QQStyleKitReader::ControlType type, QStyle::State state) const': leans on
    'QStyleKitStylePrivate::readerForWidget(QWidget const*) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.resolve' has no cute function yet. Qt's "
        "'QQStyleKitResolved QStyleKitStylePrivate::resolve(const QWidget "
        "*w, QQStyleKitReader::ControlType type, QStyle::State state) "
        "const': leans on 'QStyleKitStylePrivate::readerForWidget(QWidget "
        "const*) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def resolveLayout(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitLayoutResolved
    QStyleKitStylePrivate::resolveLayout(QQStyleKitReader::ControlType type,
    QStyle::State state) const': leans on 'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.resolveLayout' has no cute function yet. "
        "Qt's 'QQStyleKitLayoutResolved "
        "QStyleKitStylePrivate::resolveLayout(QQStyleKitReader::ControlType "
        "type, QStyle::State state) const': leans on "
        "'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def resolveSubElement(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitResolved QStyleKitStylePrivate::resolveSubElement(const
    QWidget *w, const QStyleOption *opt, QQStyleKitReader::ControlType type,
    QStyle::State state, bool track) const': leans on
    'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.resolveSubElement' has no cute function "
        "yet. Qt's 'QQStyleKitResolved "
        "QStyleKitStylePrivate::resolveSubElement(const QWidget *w, const "
        "QStyleOption *opt, QQStyleKitReader::ControlType type, "
        "QStyle::State state, bool track) const': leans on "
        "'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def startSubElementTransition(*__, **_) -> Never:
    """
    Qt's 'QQStyleKitReader
    *QStyleKitStylePrivate::startSubElementTransition(const SubElementKey
    &key, QQStyleKitReader::ControlType type, QQSK::State fromState,
    QQSK::State toState, QQuickTransition *transition) const': leans on
    'QQStyleKitDelegateProperties*
    QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperties>(
    QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.startSubElementTransition' has no cute "
        "function yet. Qt's 'QQStyleKitReader "
        "*QStyleKitStylePrivate::startSubElementTransition(const "
        "SubElementKey &key, QQStyleKitReader::ControlType type, "
        "QQSK::State fromState, QQSK::State toState, QQuickTransition "
        "*transition) const': leans on 'QQStyleKitDelegateProperties* "
        "QQStyleKitPropertyGroup::lazyCreateGroup<QQStyleKitDelegateProperti"
        "es>(QQStyleKitDelegateProperties* const&, QQSK::PropertyGroup) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def updateStyle(*__, **_) -> Never:
    """
    Qt's 'void QStyleKitStylePrivate::updateStyle()': leans on
    'QStyleKitStylePrivate::refreshStyleFont(QWidget*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QStyleKitStylePrivate.updateStyle' has no cute function yet. Qt's "
        "'void QStyleKitStylePrivate::updateStyle()': leans on "
        "'QStyleKitStylePrivate::refreshStyleFont(QWidget*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
