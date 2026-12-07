"""
QQuickTextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktext_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickTextPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QTextLayout
from . import QQuickImplicitSizeItemPrivate, QQuickText

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF, QRectF, QSizeF
  from ..QtGui import QHoverEvent, QTextLine
  from . import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHoverEvent = WAIT['QHoverEvent']
  QPointF = WAIT['QPointF']
  QQuickItem = WAIT['QQuickItem']
  QSizeF = WAIT['QSizeF']
  QTextLine = WAIT['QTextLine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextPrivate(QQuickImplicitSizeItemPrivate):
  """
  The cute side of Qt's QQuickTextPrivate: a plain Python object standing in
  front of one C++ QQuickTextPrivate.

  It is built on the cute 'QQuickImplicitSizeItemPrivate', as Qt's
  QQuickTextPrivate is built on Qt's QQuickImplicitSizeItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTextPrivate that has a ritual and that Python
  can call so far, 43 names in all: 'q_func', 'init', 'updateBaseline',
  'updateSize', 'signalSizeChange', 'updateLayout',
  'determineHorizontalAlignment', 'setHAlign', 'mirrorChange',
  'isLineLaidOutConnected', 'setLineGeometry', 'positionInlineImages',
  'lineHeightOffset', 'elidedText', 'elideFormats', 'clearFormats',
  'processHoverEvent', 'transformChanged', 'getImplicitWidth',
  'getImplicitHeight', 'availableWidth', 'availableHeight', 'padding',
  'setTopPadding', 'setLeftPadding', 'setRightPadding', 'setBottomPadding',
  'ensureDoc', 'updateDocumentText', 'setupTextLayout',
  'setupCustomLineGeometry', 'isLinkActivatedConnected',
  'isLinkHoveredConnected', 'getLinks', 'anchorAt', 'lineHeight',
  'maximumLineCount', 'renderTypeQuality', 'lineHeightMode', 'fontSizeMode',
  'minimumPixelSize', 'minimumPointSize', 'get'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQuickTextPrivate that
  Python can read are attributes, 42 in all: 'layedOutTextRect', 'advance',
  'text', 'font', 'sourceFont', 'fontInfo', 'lineWidth', 'color',
  'linkColor', 'styleColor', 'lineCount', 'multilengthEos', 'elideMode',
  'hAlign', 'vAlign', 'format', 'wrapMode', 'style', 'renderType',
  'updateType', 'assignedFont', 'maximumLineCountValid',
  'updateOnComponentComplete', 'richText', 'styledText', 'markdownText',
  'widthExceeded', 'heightExceeded', 'internalWidthUpdate',
  'requireImplicitSize', 'implicitWidthValid', 'implicitHeightValid',
  'truncated', 'hAlignImplicit', 'rightToLeftText', 'layoutTextElided',
  'textHasChanged', 'needToUpdateLayout', 'formatModifiesFontSize',
  'polishSize', 'updateSizeRecursionGuard', 'containsUnscalableGlyphs'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickText *QQuickTextPrivate::q_func() const': takes in
    Python what 'QQuickText *QQuickTextPrivate::q_func()' takes.
  - Qt's 'QQuickTextPrivate::~QQuickTextPrivate()': the destructor: Python
    never removes a C++ QQuickTextPrivate.

  What has no ritual
  ------------------

  1 of the 48 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickTextPrivate is created at the first use, not by
    'QQuickTextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTextPrivate.
  - Each name of Qt's QQuickTextPrivate that has no cute function yet,
    'links', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's QQuickTextPrivate has static functions beside functions of the
    object at 'anchorAt'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QQuickTextPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class UpdateType(CuteNum):
    """
    The enum 'QQuickTextPrivate::UpdateType' of Qt, with the 3 names Qt gives
    in it.
    """

    UpdateNone = Kee[int](0)
    UpdatePreprocess = Kee[int](1)
    UpdatePaintNode = Kee[int](2)

  #  The classes Qt writes inside QQuickTextPrivate, each a class in here as
  #  in C++.

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextPrivate::ExtraData: a plain Python object
    standing in front of one C++ QQuickTextPrivate::ExtraData.

    C++ hands a QQuickTextPrivate::ExtraData around as a copy, so every C++
    QQuickTextPrivate::ExtraData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickTextPrivate::ExtraData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextPrivate::ExtraData that Python can read are attributes, 25 in
    all: 'padding', 'topPadding', 'leftPadding', 'rightPadding',
    'bottomPadding', 'explicitTopPadding', 'explicitLeftPadding',
    'explicitRightPadding', 'explicitBottomPadding', 'lineHeight', 'doc',
    'imageHandler', 'activeLink', 'hoveredLink', 'minimumPixelSize',
    'minimumPointSize', 'maximumLineCount', 'renderTypeQuality',
    'lineHeightValid', 'lineHeightMode', 'fontSizeMode', 'imgTags',
    'visibleImgTags', 'pixmapsInProgress', 'baseUrl'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextPrivate::ExtraData::~ExtraData()': the destructor:
      Python removes its C++ QQuickTextPrivate::ExtraData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQuickTextPrivate::ExtraData is created at the first use, not
      by 'QQuickTextPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextPrivate::ExtraData back gives a copy the
      ritual made for Python, in a new cute QQuickTextPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextPrivate::ExtraData'

    #  Qt's '~QQuickTextPrivate::ExtraData()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickTextPrivate::ExtraData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQuickTextPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextPrivate::ExtraData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    padding = Field()
    topPadding = Field()
    leftPadding = Field()
    rightPadding = Field()
    bottomPadding = Field()
    explicitTopPadding = Field()
    explicitLeftPadding = Field()
    explicitRightPadding = Field()
    explicitBottomPadding = Field()
    lineHeight = Field()
    doc = Field()
    imageHandler = Field()
    activeLink = Field()
    hoveredLink = Field()
    minimumPixelSize = Field()
    minimumPointSize = Field()
    maximumLineCount = Field()
    renderTypeQuality = Field()
    lineHeightValid = Field()
    lineHeightMode = Field()
    fontSizeMode = Field()
    imgTags = Field()
    visibleImgTags = Field()
    pixmapsInProgress = Field()
    baseUrl = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @padding.GET
    def _getPadding(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickTextPrivate::ExtraData::padding'.
      """
      #  reads the data member qreal QQuickTextPrivate::ExtraData::padding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData7padding',
      )

    @topPadding.GET
    def _getTopPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::topPadding'.
      """
      #  reads the data member qreal QQuickTextPrivate::ExtraData::topPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData10topPadding',
      )

    @leftPadding.GET
    def _getLeftPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::leftPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextPrivate::ExtraData::leftPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData11leftPadding',
      )

    @rightPadding.GET
    def _getRightPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::rightPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextPrivate::ExtraData::rightPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData12rightPadding',
      )

    @bottomPadding.GET
    def _getBottomPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::bottomPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextPrivate::ExtraData::bottomPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData13bottomPadding',
      )

    @explicitTopPadding.GET
    def _getExplicitTopPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitTopPadding'.
      """
      #  reads the data member bool
      #      QQuickTextPrivate::ExtraData::explicitTopPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData18explicitTopPadding',
      )

    @explicitLeftPadding.GET
    def _getExplicitLeftPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitLeftPadding'.
      """
      #  reads the data member bool
      #      QQuickTextPrivate::ExtraData::explicitLeftPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData19explicitLeftPadding',
      )

    @explicitRightPadding.GET
    def _getExplicitRightPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitRightPadding'.
      """
      #  reads the data member bool
      #      QQuickTextPrivate::ExtraData::explicitRightPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData20explicitRightPadding',
      )

    @explicitBottomPadding.GET
    def _getExplicitBottomPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitBottomPadding'.
      """
      #  reads the data member bool
      #      QQuickTextPrivate::ExtraData::explicitBottomPadding
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData21explicitBottomPadding',
      )

    @lineHeight.GET
    def _getLineHeight(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::lineHeight'.
      """
      #  reads the data member qreal QQuickTextPrivate::ExtraData::lineHeight
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData10lineHeight',
      )

    @doc.GET
    def _getDoc(self) -> Optional[QTextDocument]:
      """
      Reads Qt's data member 'QTextDocument *
      QQuickTextPrivate::ExtraData::doc'.
      """
      #  reads the data member QTextDocument *
      #      QQuickTextPrivate::ExtraData::doc
      address = self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData3doc',
      )
      from ..QtGui import QTextDocument
      return QTextDocument._cuteAt(address)

    @imageHandler.GET
    def _getImageHandler(self) -> Optional[QQuickTextImageHandler]:
      """
      Reads Qt's data member 'QQuickTextImageHandler *
      QQuickTextPrivate::ExtraData::imageHandler'.
      """
      #  reads the data member QQuickTextImageHandler *
      #      QQuickTextPrivate::ExtraData::imageHandler
      address = self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData12imageHandler',
      )
      from . import QQuickTextImageHandler
      return QQuickTextImageHandler._cuteAt(address)

    @activeLink.GET
    def _getActiveLink(self) -> str:
      """
      Reads Qt's data member 'QString
      QQuickTextPrivate::ExtraData::activeLink'.
      """
      #  reads the data member QString
      #      QQuickTextPrivate::ExtraData::activeLink
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData10activeLink',
      )

    @hoveredLink.GET
    def _getHoveredLink(self) -> str:
      """
      Reads Qt's data member 'QString
      QQuickTextPrivate::ExtraData::hoveredLink'.
      """
      #  reads the data member QString
      #      QQuickTextPrivate::ExtraData::hoveredLink
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData11hoveredLink',
      )

    @minimumPixelSize.GET
    def _getMinimumPixelSize(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickTextPrivate::ExtraData::minimumPixelSize'.
      """
      #  reads the data member int
      #      QQuickTextPrivate::ExtraData::minimumPixelSize
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData16minimumPixelSize',
      )

    @minimumPointSize.GET
    def _getMinimumPointSize(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickTextPrivate::ExtraData::minimumPointSize'.
      """
      #  reads the data member int
      #      QQuickTextPrivate::ExtraData::minimumPointSize
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData16minimumPointSize',
      )

    @maximumLineCount.GET
    def _getMaximumLineCount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickTextPrivate::ExtraData::maximumLineCount'.
      """
      #  reads the data member int
      #      QQuickTextPrivate::ExtraData::maximumLineCount
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData16maximumLineCount',
      )

    @renderTypeQuality.GET
    def _getRenderTypeQuality(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickTextPrivate::ExtraData::renderTypeQuality'.
      """
      #  reads the data member int
      #      QQuickTextPrivate::ExtraData::renderTypeQuality
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData17renderTypeQuality',
      )

    @lineHeightValid.GET
    def _getLineHeightValid(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextPrivate::ExtraData::lineHeightValid'.
      """
      #  reads the data member bool
      #      QQuickTextPrivate::ExtraData::lineHeightValid
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData15lineHeightValid',
      )

    @lineHeightMode.GET
    def _getLineHeightMode(self) -> QQuickText.LineHeightMode:
      """
      Reads Qt's data member 'QQuickText::LineHeightMode
      QQuickTextPrivate::ExtraData::lineHeightMode'.
      """
      #  reads the data member QQuickText::LineHeightMode
      #      QQuickTextPrivate::ExtraData::lineHeightMode
      return QQuickText.LineHeightMode(self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData14lineHeightMode',
      ))

    @fontSizeMode.GET
    def _getFontSizeMode(self) -> QQuickText.FontSizeMode:
      """
      Reads Qt's data member 'QQuickText::FontSizeMode
      QQuickTextPrivate::ExtraData::fontSizeMode'.
      """
      #  reads the data member QQuickText::FontSizeMode
      #      QQuickTextPrivate::ExtraData::fontSizeMode
      return QQuickText.FontSizeMode(self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData12fontSizeMode',
      ))

    @imgTags.GET
    def _getImgTags(self) -> QList[QQuickStyledTextImgTag]:
      """
      Reads Qt's data member 'QList<QQuickStyledTextImgTag *>
      QQuickTextPrivate::ExtraData::imgTags' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQuickTextPrivate::ExtraData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQuickStyledTextImgTag *>
      #      QQuickTextPrivate::ExtraData::imgTags
      address = self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData7imgTags',
      )
      from . import QQuickStyledTextImgTag
      return QList[QQuickStyledTextImgTag]._cuteInside(address, self)

    @visibleImgTags.GET
    def _getVisibleImgTags(self) -> QList[QQuickStyledTextImgTag]:
      """
      Reads Qt's data member 'QList<QQuickStyledTextImgTag *>
      QQuickTextPrivate::ExtraData::visibleImgTags' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickTextPrivate::ExtraData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQuickStyledTextImgTag *>
      #      QQuickTextPrivate::ExtraData::visibleImgTags
      address = self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData14visibleImgTags',
      )
      from . import QQuickStyledTextImgTag
      return QList[QQuickStyledTextImgTag]._cuteInside(address, self)

    @pixmapsInProgress.GET
    def _getPixmapsInProgress(self) -> QList[QQuickPixmap]:
      """
      Reads Qt's data member 'QList<QQuickPixmap *>
      QQuickTextPrivate::ExtraData::pixmapsInProgress' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickTextPrivate::ExtraData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QList<QQuickPixmap *>
      #      QQuickTextPrivate::ExtraData::pixmapsInProgress
      address = self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData17pixmapsInProgress',
      )
      from . import QQuickPixmap
      return QList[QQuickPixmap]._cuteInside(address, self)

    @baseUrl.GET
    def _getBaseUrl(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl QQuickTextPrivate::ExtraData::baseUrl' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQuickTextPrivate::ExtraData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QUrl QQuickTextPrivate::ExtraData::baseUrl
      address = self.uglySide.call(
          'ritual_get_17QQuickTextPrivate9ExtraData7baseUrl',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @padding.SET
    def _setPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QQuickTextPrivate::ExtraData::padding'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('padding', value, int, float)
      #  writes the data member qreal QQuickTextPrivate::ExtraData::padding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData7padding', value,
      )

    @topPadding.SET
    def _setTopPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::topPadding'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextPrivate::ExtraData::topPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData10topPadding', value,
      )

    @leftPadding.SET
    def _setLeftPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::leftPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('leftPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextPrivate::ExtraData::leftPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData11leftPadding', value,
      )

    @rightPadding.SET
    def _setRightPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::rightPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rightPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextPrivate::ExtraData::rightPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData12rightPadding', value,
      )

    @bottomPadding.SET
    def _setBottomPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::bottomPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextPrivate::ExtraData::bottomPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData13bottomPadding', value,
      )

    @explicitTopPadding.SET
    def _setExplicitTopPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitTopPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitTopPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextPrivate::ExtraData::explicitTopPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData18explicitTopPadding',
          value,
      )

    @explicitLeftPadding.SET
    def _setExplicitLeftPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitLeftPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitLeftPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextPrivate::ExtraData::explicitLeftPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData19explicitLeftPadding',
          value,
      )

    @explicitRightPadding.SET
    def _setExplicitRightPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitRightPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitRightPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextPrivate::ExtraData::explicitRightPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData20explicitRightPadding',
          value,
      )

    @explicitBottomPadding.SET
    def _setExplicitBottomPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextPrivate::ExtraData::explicitBottomPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitBottomPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextPrivate::ExtraData::explicitBottomPadding
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData21explicitBottomPadding',
          value,
      )

    @lineHeight.SET
    def _setLineHeight(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextPrivate::ExtraData::lineHeight'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('lineHeight', value, int, float)
      #  writes the data member qreal
      #      QQuickTextPrivate::ExtraData::lineHeight
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData10lineHeight', value,
      )

    @doc.SET
    def _setDoc(self, value: QTextDocument) -> None:
      """
      Writes Qt's data member 'QTextDocument *
      QQuickTextPrivate::ExtraData::doc'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtGui import QTextDocument
      if not isinstance(value, (QTextDocument, NoneType)):
        raise TypeException('doc', value, QTextDocument, NoneType)
      #  writes the data member QTextDocument *
      #      QQuickTextPrivate::ExtraData::doc
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData3doc',
          self._addressOf(value),
      )

    @imageHandler.SET
    def _setImageHandler(self, value: QQuickTextImageHandler) -> None:
      """
      Writes Qt's data member 'QQuickTextImageHandler *
      QQuickTextPrivate::ExtraData::imageHandler'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickTextImageHandler
      if not isinstance(value, (QQuickTextImageHandler, NoneType)):
        raise TypeException(
            'imageHandler', value, QQuickTextImageHandler, NoneType)
      #  writes the data member QQuickTextImageHandler *
      #      QQuickTextPrivate::ExtraData::imageHandler
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData12imageHandler',
          self._addressOf(value),
      )

    @activeLink.SET
    def _setActiveLink(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQuickTextPrivate::ExtraData::activeLink'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('activeLink', value, str)
      #  writes the data member QString
      #      QQuickTextPrivate::ExtraData::activeLink
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData10activeLink', value,
      )

    @hoveredLink.SET
    def _setHoveredLink(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQuickTextPrivate::ExtraData::hoveredLink'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('hoveredLink', value, str)
      #  writes the data member QString
      #      QQuickTextPrivate::ExtraData::hoveredLink
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData11hoveredLink', value,
      )

    @minimumPixelSize.SET
    def _setMinimumPixelSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextPrivate::ExtraData::minimumPixelSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('minimumPixelSize', value, int)
      #  writes the data member int
      #      QQuickTextPrivate::ExtraData::minimumPixelSize
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData16minimumPixelSize',
          value,
      )

    @minimumPointSize.SET
    def _setMinimumPointSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextPrivate::ExtraData::minimumPointSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('minimumPointSize', value, int)
      #  writes the data member int
      #      QQuickTextPrivate::ExtraData::minimumPointSize
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData16minimumPointSize',
          value,
      )

    @maximumLineCount.SET
    def _setMaximumLineCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextPrivate::ExtraData::maximumLineCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maximumLineCount', value, int)
      #  writes the data member int
      #      QQuickTextPrivate::ExtraData::maximumLineCount
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData16maximumLineCount',
          value,
      )

    @renderTypeQuality.SET
    def _setRenderTypeQuality(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextPrivate::ExtraData::renderTypeQuality'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('renderTypeQuality', value, int)
      #  writes the data member int
      #      QQuickTextPrivate::ExtraData::renderTypeQuality
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData17renderTypeQuality',
          value,
      )

    @lineHeightValid.SET
    def _setLineHeightValid(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextPrivate::ExtraData::lineHeightValid'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('lineHeightValid', value, bool)
      #  writes the data member bool
      #      QQuickTextPrivate::ExtraData::lineHeightValid
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData15lineHeightValid', value,
      )

    @lineHeightMode.SET
    def _setLineHeightMode(self, value: QQuickText.LineHeightMode) -> None:
      """
      Writes Qt's data member 'QQuickText::LineHeightMode
      QQuickTextPrivate::ExtraData::lineHeightMode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQuickText.LineHeightMode):
        raise TypeException(
            'lineHeightMode', value, QQuickText.LineHeightMode)
      #  writes the data member QQuickText::LineHeightMode
      #      QQuickTextPrivate::ExtraData::lineHeightMode
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData14lineHeightMode',
          value.value,
      )

    @fontSizeMode.SET
    def _setFontSizeMode(self, value: QQuickText.FontSizeMode) -> None:
      """
      Writes Qt's data member 'QQuickText::FontSizeMode
      QQuickTextPrivate::ExtraData::fontSizeMode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQuickText.FontSizeMode):
        raise TypeException('fontSizeMode', value, QQuickText.FontSizeMode)
      #  writes the data member QQuickText::FontSizeMode
      #      QQuickTextPrivate::ExtraData::fontSizeMode
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData12fontSizeMode',
          value.value,
      )

    @imgTags.SET
    def _setImgTags(self, value: QList[QQuickStyledTextImgTag]) -> None:
      """
      Writes Qt's data member 'QList<QQuickStyledTextImgTag *>
      QQuickTextPrivate::ExtraData::imgTags'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuickStyledTextImgTag
      if isinstance(value, (list, tuple)):
        value = QList[QQuickStyledTextImgTag](value)
      if not isinstance(value, QList[QQuickStyledTextImgTag]):
        raise TypeException('imgTags', value, QList[QQuickStyledTextImgTag])
      #  writes the data member QList<QQuickStyledTextImgTag *>
      #      QQuickTextPrivate::ExtraData::imgTags
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData7imgTags',
          self._valueOf(value),
      )

    @visibleImgTags.SET
    def _setVisibleImgTags(
        self,
        value: QList[QQuickStyledTextImgTag],
    ) -> None:
      """
      Writes Qt's data member 'QList<QQuickStyledTextImgTag *>
      QQuickTextPrivate::ExtraData::visibleImgTags'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickStyledTextImgTag
      if isinstance(value, (list, tuple)):
        value = QList[QQuickStyledTextImgTag](value)
      if not isinstance(value, QList[QQuickStyledTextImgTag]):
        raise TypeException(
            'visibleImgTags', value, QList[QQuickStyledTextImgTag])
      #  writes the data member QList<QQuickStyledTextImgTag *>
      #      QQuickTextPrivate::ExtraData::visibleImgTags
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData14visibleImgTags',
          self._valueOf(value),
      )

    @pixmapsInProgress.SET
    def _setPixmapsInProgress(self, value: QList[QQuickPixmap]) -> None:
      """
      Writes Qt's data member 'QList<QQuickPixmap *>
      QQuickTextPrivate::ExtraData::pixmapsInProgress'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickPixmap
      if isinstance(value, (list, tuple)):
        value = QList[QQuickPixmap](value)
      if not isinstance(value, QList[QQuickPixmap]):
        raise TypeException('pixmapsInProgress', value, QList[QQuickPixmap])
      #  writes the data member QList<QQuickPixmap *>
      #      QQuickTextPrivate::ExtraData::pixmapsInProgress
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData17pixmapsInProgress',
          self._valueOf(value),
      )

    @baseUrl.SET
    def _setBaseUrl(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl QQuickTextPrivate::ExtraData::baseUrl'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('baseUrl', value, QUrl)
      #  writes the data member QUrl QQuickTextPrivate::ExtraData::baseUrl
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate9ExtraData7baseUrl',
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
      Gives a new QQuickTextPrivate::ExtraData made by Qt's copy constructor:
      a C++ QQuickTextPrivate::ExtraData of its own, which Python owns,
      holding what this one holds.
      """
      return QQuickTextPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickTextPrivate::ExtraData whole."""
      return QQuickTextPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextPrivate::ExtraData::ExtraData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextprivate-extradata.html#ExtraData
      """
      #  QQuickTextPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickTextPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QQuickTextPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextPrivate::ExtraData::ExtraData(const
      QQuickTextPrivate::ExtraData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QQuickTextPrivate.ExtraData
        Passed on as a value: Qt reads the C++ QQuickTextPrivate::ExtraData,
        which stays Python's own.
      """
      #  QQuickTextPrivate::ExtraData::ExtraData(const
      #      QQuickTextPrivate::ExtraData &other)
      self._noteCreation(
          QQuickTextPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QQuickTextPrivate9ExtraDataC1ERKS0_',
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

  class LinkDesc(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextPrivate::LinkDesc: a plain Python object
    standing in front of one C++ QQuickTextPrivate::LinkDesc.

    C++ hands a QQuickTextPrivate::LinkDesc around as a copy, so every C++
    QQuickTextPrivate::LinkDesc behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickTextPrivate::LinkDesc yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextPrivate::LinkDesc that Python can read are attributes, 5 in
    all: 'm_anchor', 'm_anchorTarget', 'm_startIndex', 'm_endIndex', 'rect';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextPrivate::LinkDesc::~LinkDesc()': the destructor: Python
      removes its C++ QQuickTextPrivate::LinkDesc by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuickTextPrivate::LinkDesc is created at the first use, not by
      'QQuickTextPrivate::LinkDesc(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextPrivate::LinkDesc back gives a copy the
      ritual made for Python, in a new cute QQuickTextPrivate::LinkDesc.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextPrivate::LinkDesc'

    #  Qt's '~QQuickTextPrivate::LinkDesc()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickTextPrivate::LinkDesc behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQuickTextPrivate8LinkDescD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextPrivate::LinkDesc, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_anchor = Field()
    m_anchorTarget = Field()
    m_startIndex = Field()
    m_endIndex = Field()
    rect = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_anchor.GET
    def _getM_anchor(self) -> str:
      """
      Reads Qt's data member 'QString QQuickTextPrivate::LinkDesc::m_anchor'.
      """
      #  reads the data member QString QQuickTextPrivate::LinkDesc::m_anchor
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate8LinkDesc8m_anchor',
      )

    @m_anchorTarget.GET
    def _getM_anchorTarget(self) -> str:
      """
      Reads Qt's data member 'QString
      QQuickTextPrivate::LinkDesc::m_anchorTarget'.
      """
      #  reads the data member QString
      #      QQuickTextPrivate::LinkDesc::m_anchorTarget
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate8LinkDesc14m_anchorTarget',
      )

    @m_startIndex.GET
    def _getM_startIndex(self) -> int:
      """
      Reads Qt's data member 'int QQuickTextPrivate::LinkDesc::m_startIndex'.
      """
      #  reads the data member int QQuickTextPrivate::LinkDesc::m_startIndex
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate8LinkDesc12m_startIndex',
      )

    @m_endIndex.GET
    def _getM_endIndex(self) -> int:
      """
      Reads Qt's data member 'int QQuickTextPrivate::LinkDesc::m_endIndex'.
      """
      #  reads the data member int QQuickTextPrivate::LinkDesc::m_endIndex
      return self.uglySide.call(
          'ritual_get_17QQuickTextPrivate8LinkDesc10m_endIndex',
      )

    @rect.GET
    def _getRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect QQuickTextPrivate::LinkDesc::rect' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQuickTextPrivate::LinkDesc. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRect QQuickTextPrivate::LinkDesc::rect
      address = self.uglySide.call(
          'ritual_get_17QQuickTextPrivate8LinkDesc4rect',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_anchor.SET
    def _setM_anchor(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQuickTextPrivate::LinkDesc::m_anchor'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('m_anchor', value, str)
      #  writes the data member QString QQuickTextPrivate::LinkDesc::m_anchor
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate8LinkDesc8m_anchor', value,
      )

    @m_anchorTarget.SET
    def _setM_anchorTarget(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQuickTextPrivate::LinkDesc::m_anchorTarget'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('m_anchorTarget', value, str)
      #  writes the data member QString
      #      QQuickTextPrivate::LinkDesc::m_anchorTarget
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate8LinkDesc14m_anchorTarget', value,
      )

    @m_startIndex.SET
    def _setM_startIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextPrivate::LinkDesc::m_startIndex'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_startIndex', value, int)
      #  writes the data member int QQuickTextPrivate::LinkDesc::m_startIndex
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate8LinkDesc12m_startIndex', value,
      )

    @m_endIndex.SET
    def _setM_endIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickTextPrivate::LinkDesc::m_endIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_endIndex', value, int)
      #  writes the data member int QQuickTextPrivate::LinkDesc::m_endIndex
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate8LinkDesc10m_endIndex', value,
      )

    @rect.SET
    def _setRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect QQuickTextPrivate::LinkDesc::rect'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('rect', value, QRect)
      #  writes the data member QRect QQuickTextPrivate::LinkDesc::rect
      self.uglySide.call(
          'ritual_set_17QQuickTextPrivate8LinkDesc4rect',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LinkDesc:
      """
      Gives a new QQuickTextPrivate::LinkDesc made by Qt's copy constructor:
      a C++ QQuickTextPrivate::LinkDesc of its own, which Python owns,
      holding what this one holds.
      """
      return QQuickTextPrivate.LinkDesc(self)

    def __deepcopy__(self, memo: dict) -> LinkDesc:
      """As '__copy__': C++ copies a QQuickTextPrivate::LinkDesc whole."""
      return QQuickTextPrivate.LinkDesc(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextPrivate::LinkDesc::LinkDesc()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextprivate-linkdesc.html#LinkDesc
      """
      #  QQuickTextPrivate::LinkDesc::LinkDesc()
      self._noteCreation(
          QQuickTextPrivate.LinkDesc, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QQuickTextPrivate8LinkDescC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextPrivate.LinkDesc) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextPrivate::LinkDesc::LinkDesc(const
      QQuickTextPrivate::LinkDesc &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextprivate-linkdesc.html#LinkDesc

      Parameters
      ----------

      other : QQuickTextPrivate.LinkDesc
        Passed on as a value: Qt reads the C++ QQuickTextPrivate::LinkDesc,
        which stays Python's own.
      """
      #  QQuickTextPrivate::LinkDesc::LinkDesc(const
      #      QQuickTextPrivate::LinkDesc &other)
      self._noteCreation(
          QQuickTextPrivate.LinkDesc, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QQuickTextPrivate8LinkDescC1ERKS0_',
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

  #  Qt's 'QList<QQuickTextPrivate::LinkDesc>': the list of
  #  QQuickTextPrivate::LinkDesc, which 'QList[LinkDesc]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQuickTextPrivate::LinkDesc.
  QList.createSpecialization(
      LinkDesc, 'value',
      make='ritual_list_make_QQuickTextPrivate__LinkDesc',
      add='ritual_list_add_QQuickTextPrivate__LinkDesc',
      size='ritual_list_size_QQuickTextPrivate__LinkDesc',
      at='ritual_list_at_QQuickTextPrivate__LinkDesc',
      drop='ritual_list_drop_QQuickTextPrivate__LinkDesc',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QTextLayout, QPointF)
  @overload(NoneType, QPointF)
  def anchorAt(layout: Optional[QTextLayout], mousePos: QPointF) -> str:
    """
    Calls Qt's 'QString QQuickTextPrivate::anchorAt(const QTextLayout
    *layout, const QPointF &mousePos)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#anchorAt

    Parameters
    ----------

    layout : Optional[QTextLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mousePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextPrivate::anchorAt(const QTextLayout *layout, const
    #      QPointF &mousePos)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickTextPrivate8anchorAtEPK11QTextLayoutRK7QPointF',
        CuteMixin._addressOf(layout), CuteMixin._valueOf(mousePos,
        'QPointF'),
    )

  @overload(QPointF)
  def anchorAt(self, pos: QPointF) -> str:
    """
    Calls Qt's 'QString QQuickTextPrivate::anchorAt(const QPointF &pos)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#anchorAt

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextPrivate::anchorAt(const QPointF &pos) const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate8anchorAtERK7QPointF',
        self._valueOf(pos, 'QPointF'),
    )

  @overload(QTextLayout, QPointF)
  @overload(NoneType, QPointF)
  def anchorAt(self, *args: object, **kwargs: object) -> str:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQuickTextPrivate.anchorAt(...)',
    which calls Qt's 'static QString QQuickTextPrivate::anchorAt(const
    QTextLayout *layout, const QPointF &mousePos)'.
    """
    return QQuickTextPrivate.anchorAt(*args, **kwargs)

  @staticmethod
  @overload(QQuickText)
  @overload(NoneType)
  def get(t: Optional[QQuickText]) -> Optional[QQuickTextPrivate]:
    """
    Calls Qt's 'QQuickTextPrivate *QQuickTextPrivate::get(QQuickText *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#get

    Parameters
    ----------

    t : Optional[QQuickText]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickTextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextPrivate *QQuickTextPrivate::get(QQuickText *t)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickTextPrivate3getEP10QQuickText',
        CuteMixin._addressOf(t),
    )
    return QQuickTextPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextPrivate'

  #  A C++ QQuickTextPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTextPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  layedOutTextRect = Field()
  advance = Field()
  text = Field()
  font = Field()
  sourceFont = Field()
  fontInfo = Field()
  lineWidth = Field()
  color = Field()
  linkColor = Field()
  styleColor = Field()
  lineCount = Field()
  multilengthEos = Field()
  elideMode = Field()
  hAlign = Field()
  vAlign = Field()
  format = Field()
  wrapMode = Field()
  style = Field()
  renderType = Field()
  updateType = Field()
  assignedFont = Field()
  maximumLineCountValid = Field()
  updateOnComponentComplete = Field()
  richText = Field()
  styledText = Field()
  markdownText = Field()
  widthExceeded = Field()
  heightExceeded = Field()
  internalWidthUpdate = Field()
  requireImplicitSize = Field()
  implicitWidthValid = Field()
  implicitHeightValid = Field()
  truncated = Field()
  hAlignImplicit = Field()
  rightToLeftText = Field()
  layoutTextElided = Field()
  textHasChanged = Field()
  needToUpdateLayout = Field()
  formatModifiesFontSize = Field()
  polishSize = Field()
  updateSizeRecursionGuard = Field()
  containsUnscalableGlyphs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layedOutTextRect.GET
  def _getLayedOutTextRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QQuickTextPrivate::layedOutTextRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QQuickTextPrivate::layedOutTextRect
    address = self.uglySide.call(
        'ritual_get_17QQuickTextPrivate16layedOutTextRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @advance.GET
  def _getAdvance(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickTextPrivate::advance' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickTextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF QQuickTextPrivate::advance
    address = self.uglySide.call('ritual_get_17QQuickTextPrivate7advance')
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextPrivate::text'.
    """
    #  reads the data member QString QQuickTextPrivate::text
    return self.uglySide.call('ritual_get_17QQuickTextPrivate4text')

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickTextPrivate::font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickTextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QQuickTextPrivate::font
    address = self.uglySide.call('ritual_get_17QQuickTextPrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @sourceFont.GET
  def _getSourceFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickTextPrivate::sourceFont' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont QQuickTextPrivate::sourceFont
    address = self.uglySide.call(
        'ritual_get_17QQuickTextPrivate10sourceFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @fontInfo.GET
  def _getFontInfo(self) -> QFontInfo:
    """
    Reads Qt's data member 'QFontInfo QQuickTextPrivate::fontInfo' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFontInfo QQuickTextPrivate::fontInfo
    address = self.uglySide.call('ritual_get_17QQuickTextPrivate8fontInfo')
    from ..QtGui import QFontInfo
    return QFontInfo._cuteInside(address, self)

  @lineWidth.GET
  def _getLineWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTextPrivate::lineWidth'.
    """
    #  reads the data member qreal QQuickTextPrivate::lineWidth
    return self.uglySide.call('ritual_get_17QQuickTextPrivate9lineWidth')

  @color.GET
  def _getColor(self) -> int:
    """
    Reads Qt's data member 'QRgb QQuickTextPrivate::color'.
    """
    #  reads the data member QRgb QQuickTextPrivate::color
    return self.uglySide.call('ritual_get_17QQuickTextPrivate5color')

  @linkColor.GET
  def _getLinkColor(self) -> int:
    """
    Reads Qt's data member 'QRgb QQuickTextPrivate::linkColor'.
    """
    #  reads the data member QRgb QQuickTextPrivate::linkColor
    return self.uglySide.call('ritual_get_17QQuickTextPrivate9linkColor')

  @styleColor.GET
  def _getStyleColor(self) -> int:
    """
    Reads Qt's data member 'QRgb QQuickTextPrivate::styleColor'.
    """
    #  reads the data member QRgb QQuickTextPrivate::styleColor
    return self.uglySide.call('ritual_get_17QQuickTextPrivate10styleColor')

  @lineCount.GET
  def _getLineCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextPrivate::lineCount'.
    """
    #  reads the data member int QQuickTextPrivate::lineCount
    return self.uglySide.call('ritual_get_17QQuickTextPrivate9lineCount')

  @multilengthEos.GET
  def _getMultilengthEos(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextPrivate::multilengthEos'.
    """
    #  reads the data member int QQuickTextPrivate::multilengthEos
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate14multilengthEos',
    )

  @elideMode.GET
  def _getElideMode(self) -> QQuickText.TextElideMode:
    """
    Reads Qt's data member 'QQuickText::TextElideMode
    QQuickTextPrivate::elideMode'.
    """
    #  reads the data member QQuickText::TextElideMode
    #      QQuickTextPrivate::elideMode
    return QQuickText.TextElideMode(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate9elideMode',
    ))

  @hAlign.GET
  def _getHAlign(self) -> QQuickText.HAlignment:
    """
    Reads Qt's data member 'QQuickText::HAlignment
    QQuickTextPrivate::hAlign'.
    """
    #  reads the data member QQuickText::HAlignment QQuickTextPrivate::hAlign
    return QQuickText.HAlignment(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate6hAlign',
    ))

  @vAlign.GET
  def _getVAlign(self) -> QQuickText.VAlignment:
    """
    Reads Qt's data member 'QQuickText::VAlignment
    QQuickTextPrivate::vAlign'.
    """
    #  reads the data member QQuickText::VAlignment QQuickTextPrivate::vAlign
    return QQuickText.VAlignment(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate6vAlign',
    ))

  @format.GET
  def _getFormat(self) -> QQuickText.TextFormat:
    """
    Reads Qt's data member 'QQuickText::TextFormat
    QQuickTextPrivate::format'.
    """
    #  reads the data member QQuickText::TextFormat QQuickTextPrivate::format
    return QQuickText.TextFormat(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate6format',
    ))

  @wrapMode.GET
  def _getWrapMode(self) -> QQuickText.WrapMode:
    """
    Reads Qt's data member 'QQuickText::WrapMode
    QQuickTextPrivate::wrapMode'.
    """
    #  reads the data member QQuickText::WrapMode QQuickTextPrivate::wrapMode
    return QQuickText.WrapMode(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate8wrapMode',
    ))

  @style.GET
  def _getStyle(self) -> QQuickText.TextStyle:
    """
    Reads Qt's data member 'QQuickText::TextStyle QQuickTextPrivate::style'.
    """
    #  reads the data member QQuickText::TextStyle QQuickTextPrivate::style
    return QQuickText.TextStyle(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate5style',
    ))

  @renderType.GET
  def _getRenderType(self) -> QQuickText.RenderType:
    """
    Reads Qt's data member 'QQuickText::RenderType
    QQuickTextPrivate::renderType'.
    """
    #  reads the data member QQuickText::RenderType
    #      QQuickTextPrivate::renderType
    return QQuickText.RenderType(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate10renderType',
    ))

  @updateType.GET
  def _getUpdateType(self) -> UpdateType:
    """
    Reads Qt's data member 'QQuickTextPrivate::UpdateType
    QQuickTextPrivate::updateType'.
    """
    #  reads the data member UpdateType QQuickTextPrivate::updateType
    return QQuickTextPrivate.UpdateType(self.uglySide.call(
        'ritual_get_17QQuickTextPrivate10updateType',
    ))

  @assignedFont.GET
  def _getAssignedFont(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextPrivate::assignedFont'.
    """
    #  reads the data member QString QQuickTextPrivate::assignedFont
    return self.uglySide.call('ritual_get_17QQuickTextPrivate12assignedFont')

  @maximumLineCountValid.GET
  def _getMaximumLineCountValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::maximumLineCountValid'.
    """
    #  reads the data member bool QQuickTextPrivate::maximumLineCountValid
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate21maximumLineCountValid',
    )

  @updateOnComponentComplete.GET
  def _getUpdateOnComponentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextPrivate::updateOnComponentComplete'.
    """
    #  reads the data member bool
    #      QQuickTextPrivate::updateOnComponentComplete
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate25updateOnComponentComplete',
    )

  @richText.GET
  def _getRichText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::richText'.
    """
    #  reads the data member bool QQuickTextPrivate::richText
    return self.uglySide.call('ritual_get_17QQuickTextPrivate8richText')

  @styledText.GET
  def _getStyledText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::styledText'.
    """
    #  reads the data member bool QQuickTextPrivate::styledText
    return self.uglySide.call('ritual_get_17QQuickTextPrivate10styledText')

  @markdownText.GET
  def _getMarkdownText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::markdownText'.
    """
    #  reads the data member bool QQuickTextPrivate::markdownText
    return self.uglySide.call('ritual_get_17QQuickTextPrivate12markdownText')

  @widthExceeded.GET
  def _getWidthExceeded(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::widthExceeded'.
    """
    #  reads the data member bool QQuickTextPrivate::widthExceeded
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate13widthExceeded',
    )

  @heightExceeded.GET
  def _getHeightExceeded(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::heightExceeded'.
    """
    #  reads the data member bool QQuickTextPrivate::heightExceeded
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate14heightExceeded',
    )

  @internalWidthUpdate.GET
  def _getInternalWidthUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::internalWidthUpdate'.
    """
    #  reads the data member bool QQuickTextPrivate::internalWidthUpdate
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate19internalWidthUpdate',
    )

  @requireImplicitSize.GET
  def _getRequireImplicitSize(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::requireImplicitSize'.
    """
    #  reads the data member bool QQuickTextPrivate::requireImplicitSize
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate19requireImplicitSize',
    )

  @implicitWidthValid.GET
  def _getImplicitWidthValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::implicitWidthValid'.
    """
    #  reads the data member bool QQuickTextPrivate::implicitWidthValid
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate18implicitWidthValid',
    )

  @implicitHeightValid.GET
  def _getImplicitHeightValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::implicitHeightValid'.
    """
    #  reads the data member bool QQuickTextPrivate::implicitHeightValid
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate19implicitHeightValid',
    )

  @truncated.GET
  def _getTruncated(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::truncated'.
    """
    #  reads the data member bool QQuickTextPrivate::truncated
    return self.uglySide.call('ritual_get_17QQuickTextPrivate9truncated')

  @hAlignImplicit.GET
  def _getHAlignImplicit(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::hAlignImplicit'.
    """
    #  reads the data member bool QQuickTextPrivate::hAlignImplicit
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate14hAlignImplicit',
    )

  @rightToLeftText.GET
  def _getRightToLeftText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::rightToLeftText'.
    """
    #  reads the data member bool QQuickTextPrivate::rightToLeftText
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate15rightToLeftText',
    )

  @layoutTextElided.GET
  def _getLayoutTextElided(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::layoutTextElided'.
    """
    #  reads the data member bool QQuickTextPrivate::layoutTextElided
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate16layoutTextElided',
    )

  @textHasChanged.GET
  def _getTextHasChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::textHasChanged'.
    """
    #  reads the data member bool QQuickTextPrivate::textHasChanged
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate14textHasChanged',
    )

  @needToUpdateLayout.GET
  def _getNeedToUpdateLayout(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::needToUpdateLayout'.
    """
    #  reads the data member bool QQuickTextPrivate::needToUpdateLayout
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate18needToUpdateLayout',
    )

  @formatModifiesFontSize.GET
  def _getFormatModifiesFontSize(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::formatModifiesFontSize'.
    """
    #  reads the data member bool QQuickTextPrivate::formatModifiesFontSize
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate22formatModifiesFontSize',
    )

  @polishSize.GET
  def _getPolishSize(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextPrivate::polishSize'.
    """
    #  reads the data member bool QQuickTextPrivate::polishSize
    return self.uglySide.call('ritual_get_17QQuickTextPrivate10polishSize')

  @updateSizeRecursionGuard.GET
  def _getUpdateSizeRecursionGuard(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextPrivate::updateSizeRecursionGuard'.
    """
    #  reads the data member bool QQuickTextPrivate::updateSizeRecursionGuard
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate24updateSizeRecursionGuard',
    )

  @containsUnscalableGlyphs.GET
  def _getContainsUnscalableGlyphs(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextPrivate::containsUnscalableGlyphs'.
    """
    #  reads the data member bool QQuickTextPrivate::containsUnscalableGlyphs
    return self.uglySide.call(
        'ritual_get_17QQuickTextPrivate24containsUnscalableGlyphs',
    )

  def lineHeightOffset(self) -> int:
    """
    Calls Qt's 'int QQuickTextPrivate::lineHeightOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#lineHeightOffset
    """
    #  int QQuickTextPrivate::lineHeightOffset() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate16lineHeightOffsetEv',
    )

  @overload(float, QTextLine)
  def elidedText(self, lineWidth: float, line: QTextLine) -> str:
    """
    Calls Qt's 'QString QQuickTextPrivate::elidedText(qreal lineWidth, const
    QTextLine &line) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#elidedText

    Parameters
    ----------

    lineWidth : float
      Passed on as it is.

    line : QTextLine
      Passed on as a value: Qt reads the C++ QTextLine, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextPrivate::elidedText(qreal lineWidth, const QTextLine
    #      &line) const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate10elidedTextEdRK9QTextLine',
        lineWidth, self._valueOf(line),
    )

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextPrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#getImplicitWidth
    """
    #  qreal QQuickTextPrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK17QQuickTextPrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QQuickTextPrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  def getImplicitHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextPrivate::getImplicitHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#getImplicitHeight
    """
    #  qreal QQuickTextPrivate::getImplicitHeight() const
    ritual = 'ritual_ZNK17QQuickTextPrivate17getImplicitHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QQuickTextPrivate17getImplicitHeightEv'
    return self.uglySide.call(ritual)

  def availableWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextPrivate::availableWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#availableWidth
    """
    #  qreal QQuickTextPrivate::availableWidth() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate14availableWidthEv',
    )

  def availableHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextPrivate::availableHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#availableHeight
    """
    #  qreal QQuickTextPrivate::availableHeight() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate15availableHeightEv',
    )

  def padding(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextPrivate::padding() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#padding
    """
    #  qreal QQuickTextPrivate::padding() const
    return self.uglySide.call('ritual_ZNK17QQuickTextPrivate7paddingEv')

  def getLinks(self) -> QList[LinkDesc]:
    """
    Calls Qt's 'QList<LinkDesc> QQuickTextPrivate::getLinks() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#getLinks

    Returns
    -------

    QList[LinkDesc]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<LinkDesc> QQuickTextPrivate::getLinks() const
    address = self.uglySide.call('ritual_ZNK17QQuickTextPrivate8getLinksEv')
    return QList[QQuickTextPrivate.LinkDesc]._cuteOwning(address)

  def lineHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextPrivate::lineHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#lineHeight
    """
    #  qreal QQuickTextPrivate::lineHeight() const
    return self.uglySide.call('ritual_ZNK17QQuickTextPrivate10lineHeightEv')

  def maximumLineCount(self) -> int:
    """
    Calls Qt's 'int QQuickTextPrivate::maximumLineCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#maximumLineCount
    """
    #  int QQuickTextPrivate::maximumLineCount() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate16maximumLineCountEv',
    )

  def renderTypeQuality(self) -> int:
    """
    Calls Qt's 'int QQuickTextPrivate::renderTypeQuality() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#renderTypeQuality
    """
    #  int QQuickTextPrivate::renderTypeQuality() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate17renderTypeQualityEv',
    )

  def lineHeightMode(self) -> QQuickText.LineHeightMode:
    """
    Calls Qt's 'QQuickText::LineHeightMode
    QQuickTextPrivate::lineHeightMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#lineHeightMode

    Returns
    -------

    QQuickText.LineHeightMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickText.LineHeightMode(number)' gives.
    """
    #  QQuickText::LineHeightMode QQuickTextPrivate::lineHeightMode() const
    return QQuickText.LineHeightMode(self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate14lineHeightModeEv',
    ))

  def fontSizeMode(self) -> QQuickText.FontSizeMode:
    """
    Calls Qt's 'QQuickText::FontSizeMode QQuickTextPrivate::fontSizeMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#fontSizeMode

    Returns
    -------

    QQuickText.FontSizeMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickText.FontSizeMode(number)' gives.
    """
    #  QQuickText::FontSizeMode QQuickTextPrivate::fontSizeMode() const
    return QQuickText.FontSizeMode(self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate12fontSizeModeEv',
    ))

  def minimumPixelSize(self) -> int:
    """
    Calls Qt's 'int QQuickTextPrivate::minimumPixelSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#minimumPixelSize
    """
    #  int QQuickTextPrivate::minimumPixelSize() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate16minimumPixelSizeEv',
    )

  def minimumPointSize(self) -> int:
    """
    Calls Qt's 'int QQuickTextPrivate::minimumPointSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#minimumPointSize
    """
    #  int QQuickTextPrivate::minimumPointSize() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickTextPrivate16minimumPointSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layedOutTextRect.SET
  def _setLayedOutTextRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QQuickTextPrivate::layedOutTextRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('layedOutTextRect', value, QRectF)
    #  writes the data member QRectF QQuickTextPrivate::layedOutTextRect
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate16layedOutTextRect',
        self._valueOf(value),
    )

  @advance.SET
  def _setAdvance(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickTextPrivate::advance'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('advance', value, QSizeF)
    #  writes the data member QSizeF QQuickTextPrivate::advance
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate7advance', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextPrivate::text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQuickTextPrivate::text
    self.uglySide.call('ritual_set_17QQuickTextPrivate4text', value)

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickTextPrivate::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQuickTextPrivate::font
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate4font', self._valueOf(value),
    )

  @sourceFont.SET
  def _setSourceFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickTextPrivate::sourceFont'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('sourceFont', value, QFont)
    #  writes the data member QFont QQuickTextPrivate::sourceFont
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate10sourceFont', self._valueOf(value),
    )

  @fontInfo.SET
  def _setFontInfo(self, value: QFontInfo) -> None:
    """
    Writes Qt's data member 'QFontInfo QQuickTextPrivate::fontInfo'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFontInfo
    if not isinstance(value, QFontInfo):
      raise TypeException('fontInfo', value, QFontInfo)
    #  writes the data member QFontInfo QQuickTextPrivate::fontInfo
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate8fontInfo', self._valueOf(value),
    )

  @lineWidth.SET
  def _setLineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTextPrivate::lineWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lineWidth', value, int, float)
    #  writes the data member qreal QQuickTextPrivate::lineWidth
    self.uglySide.call('ritual_set_17QQuickTextPrivate9lineWidth', value)

  @color.SET
  def _setColor(self, value: int) -> None:
    """
    Writes Qt's data member 'QRgb QQuickTextPrivate::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('color', value, int)
    #  writes the data member QRgb QQuickTextPrivate::color
    self.uglySide.call('ritual_set_17QQuickTextPrivate5color', value)

  @linkColor.SET
  def _setLinkColor(self, value: int) -> None:
    """
    Writes Qt's data member 'QRgb QQuickTextPrivate::linkColor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('linkColor', value, int)
    #  writes the data member QRgb QQuickTextPrivate::linkColor
    self.uglySide.call('ritual_set_17QQuickTextPrivate9linkColor', value)

  @styleColor.SET
  def _setStyleColor(self, value: int) -> None:
    """
    Writes Qt's data member 'QRgb QQuickTextPrivate::styleColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('styleColor', value, int)
    #  writes the data member QRgb QQuickTextPrivate::styleColor
    self.uglySide.call('ritual_set_17QQuickTextPrivate10styleColor', value)

  @lineCount.SET
  def _setLineCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextPrivate::lineCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineCount', value, int)
    #  writes the data member int QQuickTextPrivate::lineCount
    self.uglySide.call('ritual_set_17QQuickTextPrivate9lineCount', value)

  @multilengthEos.SET
  def _setMultilengthEos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextPrivate::multilengthEos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('multilengthEos', value, int)
    #  writes the data member int QQuickTextPrivate::multilengthEos
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate14multilengthEos', value,
    )

  @elideMode.SET
  def _setElideMode(self, value: QQuickText.TextElideMode) -> None:
    """
    Writes Qt's data member 'QQuickText::TextElideMode
    QQuickTextPrivate::elideMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickText.TextElideMode):
      raise TypeException('elideMode', value, QQuickText.TextElideMode)
    #  writes the data member QQuickText::TextElideMode
    #      QQuickTextPrivate::elideMode
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate9elideMode', value.value,
    )

  @hAlign.SET
  def _setHAlign(self, value: QQuickText.HAlignment) -> None:
    """
    Writes Qt's data member 'QQuickText::HAlignment
    QQuickTextPrivate::hAlign'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQuickText.HAlignment):
      raise TypeException('hAlign', value, QQuickText.HAlignment)
    #  writes the data member QQuickText::HAlignment
    #      QQuickTextPrivate::hAlign
    self.uglySide.call('ritual_set_17QQuickTextPrivate6hAlign', value.value)

  @vAlign.SET
  def _setVAlign(self, value: QQuickText.VAlignment) -> None:
    """
    Writes Qt's data member 'QQuickText::VAlignment
    QQuickTextPrivate::vAlign'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQuickText.VAlignment):
      raise TypeException('vAlign', value, QQuickText.VAlignment)
    #  writes the data member QQuickText::VAlignment
    #      QQuickTextPrivate::vAlign
    self.uglySide.call('ritual_set_17QQuickTextPrivate6vAlign', value.value)

  @format.SET
  def _setFormat(self, value: QQuickText.TextFormat) -> None:
    """
    Writes Qt's data member 'QQuickText::TextFormat
    QQuickTextPrivate::format'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQuickText.TextFormat):
      raise TypeException('format', value, QQuickText.TextFormat)
    #  writes the data member QQuickText::TextFormat
    #      QQuickTextPrivate::format
    self.uglySide.call('ritual_set_17QQuickTextPrivate6format', value.value)

  @wrapMode.SET
  def _setWrapMode(self, value: QQuickText.WrapMode) -> None:
    """
    Writes Qt's data member 'QQuickText::WrapMode
    QQuickTextPrivate::wrapMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickText.WrapMode):
      raise TypeException('wrapMode', value, QQuickText.WrapMode)
    #  writes the data member QQuickText::WrapMode
    #      QQuickTextPrivate::wrapMode
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate8wrapMode', value.value,
    )

  @style.SET
  def _setStyle(self, value: QQuickText.TextStyle) -> None:
    """
    Writes Qt's data member 'QQuickText::TextStyle QQuickTextPrivate::style'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickText.TextStyle):
      raise TypeException('style', value, QQuickText.TextStyle)
    #  writes the data member QQuickText::TextStyle QQuickTextPrivate::style
    self.uglySide.call('ritual_set_17QQuickTextPrivate5style', value.value)

  @renderType.SET
  def _setRenderType(self, value: QQuickText.RenderType) -> None:
    """
    Writes Qt's data member 'QQuickText::RenderType
    QQuickTextPrivate::renderType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickText.RenderType):
      raise TypeException('renderType', value, QQuickText.RenderType)
    #  writes the data member QQuickText::RenderType
    #      QQuickTextPrivate::renderType
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate10renderType', value.value,
    )

  @updateType.SET
  def _setUpdateType(self, value: UpdateType) -> None:
    """
    Writes Qt's data member 'QQuickTextPrivate::UpdateType
    QQuickTextPrivate::updateType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextPrivate.UpdateType):
      raise TypeException('updateType', value, QQuickTextPrivate.UpdateType)
    #  writes the data member UpdateType QQuickTextPrivate::updateType
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate10updateType', value.value,
    )

  @assignedFont.SET
  def _setAssignedFont(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextPrivate::assignedFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('assignedFont', value, str)
    #  writes the data member QString QQuickTextPrivate::assignedFont
    self.uglySide.call('ritual_set_17QQuickTextPrivate12assignedFont', value)

  @maximumLineCountValid.SET
  def _setMaximumLineCountValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::maximumLineCountValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('maximumLineCountValid', value, bool)
    #  writes the data member bool QQuickTextPrivate::maximumLineCountValid
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate21maximumLineCountValid', value,
    )

  @updateOnComponentComplete.SET
  def _setUpdateOnComponentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextPrivate::updateOnComponentComplete'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updateOnComponentComplete', value, bool)
    #  writes the data member bool
    #      QQuickTextPrivate::updateOnComponentComplete
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate25updateOnComponentComplete', value,
    )

  @richText.SET
  def _setRichText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::richText'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('richText', value, bool)
    #  writes the data member bool QQuickTextPrivate::richText
    self.uglySide.call('ritual_set_17QQuickTextPrivate8richText', value)

  @styledText.SET
  def _setStyledText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::styledText'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('styledText', value, bool)
    #  writes the data member bool QQuickTextPrivate::styledText
    self.uglySide.call('ritual_set_17QQuickTextPrivate10styledText', value)

  @markdownText.SET
  def _setMarkdownText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::markdownText'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('markdownText', value, bool)
    #  writes the data member bool QQuickTextPrivate::markdownText
    self.uglySide.call('ritual_set_17QQuickTextPrivate12markdownText', value)

  @widthExceeded.SET
  def _setWidthExceeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::widthExceeded'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('widthExceeded', value, bool)
    #  writes the data member bool QQuickTextPrivate::widthExceeded
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate13widthExceeded', value,
    )

  @heightExceeded.SET
  def _setHeightExceeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::heightExceeded'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('heightExceeded', value, bool)
    #  writes the data member bool QQuickTextPrivate::heightExceeded
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate14heightExceeded', value,
    )

  @internalWidthUpdate.SET
  def _setInternalWidthUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::internalWidthUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('internalWidthUpdate', value, bool)
    #  writes the data member bool QQuickTextPrivate::internalWidthUpdate
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate19internalWidthUpdate', value,
    )

  @requireImplicitSize.SET
  def _setRequireImplicitSize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::requireImplicitSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requireImplicitSize', value, bool)
    #  writes the data member bool QQuickTextPrivate::requireImplicitSize
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate19requireImplicitSize', value,
    )

  @implicitWidthValid.SET
  def _setImplicitWidthValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::implicitWidthValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('implicitWidthValid', value, bool)
    #  writes the data member bool QQuickTextPrivate::implicitWidthValid
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate18implicitWidthValid', value,
    )

  @implicitHeightValid.SET
  def _setImplicitHeightValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::implicitHeightValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('implicitHeightValid', value, bool)
    #  writes the data member bool QQuickTextPrivate::implicitHeightValid
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate19implicitHeightValid', value,
    )

  @truncated.SET
  def _setTruncated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::truncated'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('truncated', value, bool)
    #  writes the data member bool QQuickTextPrivate::truncated
    self.uglySide.call('ritual_set_17QQuickTextPrivate9truncated', value)

  @hAlignImplicit.SET
  def _setHAlignImplicit(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::hAlignImplicit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hAlignImplicit', value, bool)
    #  writes the data member bool QQuickTextPrivate::hAlignImplicit
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate14hAlignImplicit', value,
    )

  @rightToLeftText.SET
  def _setRightToLeftText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::rightToLeftText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rightToLeftText', value, bool)
    #  writes the data member bool QQuickTextPrivate::rightToLeftText
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate15rightToLeftText', value,
    )

  @layoutTextElided.SET
  def _setLayoutTextElided(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::layoutTextElided'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('layoutTextElided', value, bool)
    #  writes the data member bool QQuickTextPrivate::layoutTextElided
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate16layoutTextElided', value,
    )

  @textHasChanged.SET
  def _setTextHasChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::textHasChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textHasChanged', value, bool)
    #  writes the data member bool QQuickTextPrivate::textHasChanged
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate14textHasChanged', value,
    )

  @needToUpdateLayout.SET
  def _setNeedToUpdateLayout(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::needToUpdateLayout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needToUpdateLayout', value, bool)
    #  writes the data member bool QQuickTextPrivate::needToUpdateLayout
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate18needToUpdateLayout', value,
    )

  @formatModifiesFontSize.SET
  def _setFormatModifiesFontSize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::formatModifiesFontSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('formatModifiesFontSize', value, bool)
    #  writes the data member bool QQuickTextPrivate::formatModifiesFontSize
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate22formatModifiesFontSize', value,
    )

  @polishSize.SET
  def _setPolishSize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextPrivate::polishSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('polishSize', value, bool)
    #  writes the data member bool QQuickTextPrivate::polishSize
    self.uglySide.call('ritual_set_17QQuickTextPrivate10polishSize', value)

  @updateSizeRecursionGuard.SET
  def _setUpdateSizeRecursionGuard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextPrivate::updateSizeRecursionGuard'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updateSizeRecursionGuard', value, bool)
    #  writes the data member bool
    #      QQuickTextPrivate::updateSizeRecursionGuard
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate24updateSizeRecursionGuard', value,
    )

  @containsUnscalableGlyphs.SET
  def _setContainsUnscalableGlyphs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextPrivate::containsUnscalableGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('containsUnscalableGlyphs', value, bool)
    #  writes the data member bool
    #      QQuickTextPrivate::containsUnscalableGlyphs
    self.uglySide.call(
        'ritual_set_17QQuickTextPrivate24containsUnscalableGlyphs', value,
    )

  @overload(QQuickText.HAlignment)
  @overload(QQuickText.HAlignment, bool)
  def setHAlign(
      self,
      alignment: QQuickText.HAlignment,
      forceAlign: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickTextPrivate::setHAlign(QQuickText::HAlignment a0,
    bool forceAlign)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#setHAlign

    Parameters
    ----------

    alignment : QQuickText.HAlignment
      Passed on as its number.

    forceAlign : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQuickTextPrivate::setHAlign(QQuickText::HAlignment a0, bool
    #      forceAlign)
    return self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate9setHAlignEN10QQuickText10HAlignmentEb',
        alignment.value, forceAlign,
    )

  @overload(QTextLine, float, float)
  def setLineGeometry(
      self,
      line: QTextLine,
      lineWidth: float,
      height: float,
  ) -> float:
    """
    Calls Qt's 'void QQuickTextPrivate::setLineGeometry(QTextLine &line,
    qreal lineWidth, qreal &height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#setLineGeometry

    Parameters
    ----------

    line : QTextLine
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    lineWidth : float
      Passed on as it is.

    height : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    float
      What Qt left in 'height', in that order.
    """
    #  void QQuickTextPrivate::setLineGeometry(QTextLine &line, qreal
    #      lineWidth, qreal &height)
    height = ctypes.c_double(height)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate15setLineGeometryER9QTextLinedRd',
        self._addressOf(line), lineWidth, ctypes.addressof(height),
    )
    return height.value

  @overload(float)
  @overload(float, bool)
  def setTopPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::setTopPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#setTopPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextPrivate::setTopPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate13setTopPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setLeftPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::setLeftPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#setLeftPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextPrivate::setLeftPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate14setLeftPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setRightPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::setRightPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#setRightPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextPrivate::setRightPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate15setRightPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setBottomPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::setBottomPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#setBottomPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextPrivate::setBottomPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate16setBottomPaddingEdb', value, reset,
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
    Notes what was given, for Qt's 'QQuickTextPrivate::QQuickTextPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#QQuickTextPrivate
    """
    #  QQuickTextPrivate::QQuickTextPrivate()
    self._noteCreation(QQuickTextPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickTextPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickText]:
    """
    Calls Qt's 'QQuickText *QQuickTextPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#q_func

    Returns
    -------

    Optional[QQuickText]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickText *QQuickTextPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QQuickTextPrivate6q_funcEv')
    return QQuickText._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#init
    """
    #  void QQuickTextPrivate::init()
    self.uglySide.call('ritual_ZN17QQuickTextPrivate4initEv')

  @overload(float, float)
  def updateBaseline(self, baseline: float, dy: float) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::updateBaseline(qreal baseline, qreal
    dy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#updateBaseline

    Parameters
    ----------

    baseline : float
      Passed on as it is.

    dy : float
      Passed on as it is.
    """
    #  void QQuickTextPrivate::updateBaseline(qreal baseline, qreal dy)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate14updateBaselineEdd', baseline, dy,
    )

  def updateSize(self) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::updateSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#updateSize
    """
    #  void QQuickTextPrivate::updateSize()
    self.uglySide.call('ritual_ZN17QQuickTextPrivate10updateSizeEv')

  @overload(QSizeF)
  def signalSizeChange(self, previousSize: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::signalSizeChange(const QSizeF
    &previousSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#signalSizeChange

    Parameters
    ----------

    previousSize : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickTextPrivate::signalSizeChange(const QSizeF &previousSize)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate16signalSizeChangeERK6QSizeF',
        self._valueOf(previousSize),
    )

  def updateLayout(self) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::updateLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#updateLayout
    """
    #  void QQuickTextPrivate::updateLayout()
    self.uglySide.call('ritual_ZN17QQuickTextPrivate12updateLayoutEv')

  def determineHorizontalAlignment(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextPrivate::determineHorizontalAlignment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html
    """
    #  bool QQuickTextPrivate::determineHorizontalAlignment()
    return self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate28determineHorizontalAlignmentEv',
    )

  def mirrorChange(self) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::mirrorChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#mirrorChange
    """
    #  void QQuickTextPrivate::mirrorChange()
    ritual = 'ritual_ZN17QQuickTextPrivate12mirrorChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQuickTextPrivate12mirrorChangeEv'
    self.uglySide.call(ritual)

  def isLineLaidOutConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextPrivate::isLineLaidOutConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#isLineLaidOutConnected
    """
    #  bool QQuickTextPrivate::isLineLaidOutConnected()
    return self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate22isLineLaidOutConnectedEv',
    )

  @overload(QTextLine, QList[QTextLayout.FormatRange])
  def positionInlineImages(
      self,
      line: QTextLine,
      formats: QList[QTextLayout.FormatRange],
  ) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::positionInlineImages(const QTextLine
    &line, const QList<QTextLayout::FormatRange> &formats)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#positionInlineImages

    Parameters
    ----------

    line : QTextLine
      Passed on as a value: Qt reads the C++ QTextLine, which stays Python's
      own.

    formats : QList[QTextLayout.FormatRange]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickTextPrivate::positionInlineImages(const QTextLine &line,
    #      const QList<QTextLayout::FormatRange> &formats)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate20positionInlineImagesERK9QTextLineRK5'
        'QListIN11QTextLayout11FormatRangeEE',
        self._valueOf(line), self._valueOf(formats),
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  def elideFormats(
      self,
      start: int,
      length: int,
      offset: int,
      elidedFormats: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::elideFormats(int start, int length,
    int offset, QList<QTextLayout::FormatRange> *elidedFormats)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#elideFormats

    Parameters
    ----------

    start : int
      Passed on as it is.

    length : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    elidedFormats : Optional[int]
      The address of a 'QList<QTextLayout::FormatRange>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickTextPrivate::elideFormats(int start, int length, int
    #      offset, QList<QTextLayout::FormatRange> *elidedFormats)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate12elideFormatsEiiiP5QListIN11QTextLayo'
        'ut11FormatRangeEE',
        start, length, offset, elidedFormats,
    )

  def clearFormats(self) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::clearFormats()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#clearFormats
    """
    #  void QQuickTextPrivate::clearFormats()
    self.uglySide.call('ritual_ZN17QQuickTextPrivate12clearFormatsEv')

  @overload(QHoverEvent)
  @overload(NoneType)
  def processHoverEvent(self, event: Optional[QHoverEvent]) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::processHoverEvent(QHoverEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#processHoverEvent

    Parameters
    ----------

    event : Optional[QHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextPrivate::processHoverEvent(QHoverEvent *event)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate17processHoverEventEP11QHoverEvent',
        self._addressOf(event),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def transformChanged(self, transformedItem: Optional[QQuickItem]) -> bool:
    """
    Calls Qt's 'bool QQuickTextPrivate::transformChanged(QQuickItem
    *transformedItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#transformChanged

    Parameters
    ----------

    transformedItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickTextPrivate::transformChanged(QQuickItem *transformedItem)
    ritual = 'ritual_ZN17QQuickTextPrivate16transformChangedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickTextPrivate16transformChangedEP10QQuickItem')
    return self.uglySide.call(ritual, self._addressOf(transformedItem))

  def ensureDoc(self) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::ensureDoc()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextprivate.html#ensureDoc
    """
    #  void QQuickTextPrivate::ensureDoc()
    self.uglySide.call('ritual_ZN17QQuickTextPrivate9ensureDocEv')

  def updateDocumentText(self) -> None:
    """
    Calls Qt's 'void QQuickTextPrivate::updateDocumentText()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#updateDocumentText
    """
    #  void QQuickTextPrivate::updateDocumentText()
    self.uglySide.call('ritual_ZN17QQuickTextPrivate18updateDocumentTextEv')

  @overload(object)
  def setupTextLayout(self, baseline: object) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickTextPrivate::setupTextLayout(qreal *const
    baseline)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#setupTextLayout

    Parameters
    ----------

    baseline : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickTextPrivate::setupTextLayout(qreal *const baseline)
    baseline = self._memoryOf(baseline, ctypes.c_double, True)
    address = self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate15setupTextLayoutEPd', baseline[0],
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QTextLine, float, int)
  @overload(QTextLine, float, int, int)
  def setupCustomLineGeometry(
      self,
      line: QTextLine,
      height: float,
      fullLayoutTextLength: int,
      lineOffset: int = 0,
  ) -> float:
    """
    Calls Qt's 'void QQuickTextPrivate::setupCustomLineGeometry(QTextLine
    &line, qreal &height, int fullLayoutTextLength, int lineOffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#setupCustomLineGeometry

    Parameters
    ----------

    line : QTextLine
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    height : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    fullLayoutTextLength : int
      Passed on as it is.

    lineOffset : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    float
      What Qt left in 'height', in that order.
    """
    #  void QQuickTextPrivate::setupCustomLineGeometry(QTextLine &line, qreal
    #      &height, int fullLayoutTextLength, int lineOffset)
    height = ctypes.c_double(height)
    self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate23setupCustomLineGeometryER9QTextLineR'
        'dii',
        self._addressOf(line), ctypes.addressof(height),
        fullLayoutTextLength, lineOffset,
    )
    return height.value

  def isLinkActivatedConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextPrivate::isLinkActivatedConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#isLinkActivatedConnected
    """
    #  bool QQuickTextPrivate::isLinkActivatedConnected()
    return self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate24isLinkActivatedConnectedEv',
    )

  def isLinkHoveredConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextPrivate::isLinkHoveredConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextprivate.html#isLinkHoveredConnected
    """
    #  bool QQuickTextPrivate::isLinkHoveredConnected()
    return self.uglySide.call(
        'ritual_ZN17QQuickTextPrivate22isLinkHoveredConnectedEv',
    )

  @staticmethod
  def links(*__, **_) -> Never:
    """
    Qt's 'QStringList QQuickTextPrivate::links() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQuickTextPrivate.links' has no cute function yet. Qt's "
        "'QStringList QQuickTextPrivate::links() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")
