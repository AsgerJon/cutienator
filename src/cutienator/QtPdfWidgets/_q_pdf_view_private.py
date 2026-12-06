"""
QPdfViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfview_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPdfViewPrivate to be private: it declares the class in a header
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
from ..QtCore import QHash, QList, QMetaObject
from ..QtPdf import QPdfDocument
from . import QPdfView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF, QRect, QSize
  from ..QtGui import QImage, QTransform
  from ..QtPdf import QPdfLink
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPdfViewPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPdfViewPrivate: a plain Python object standing in
  front of one C++ QPdfViewPrivate.

  What exists
  -----------

  Every function of Qt's QPdfViewPrivate that has a ritual and that Python
  can call so far, 16 names in all: 'q_func', 'init',
  'documentStatusChanged', 'currentPageChanged', 'currentZoomChanged',
  'calculateViewport', 'setViewport', 'updateScrollBars', 'pageRendered',
  'invalidateDocumentLayout', 'invalidatePageCache', 'yPositionForPage',
  'pagePosition', 'screenScaleTransform', 'calculateDocumentLayout',
  'updateDocumentLayout'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QPdfViewPrivate that Python can read
  are attributes, 19 in all: 'q_ptr', 'm_document', 'm_searchModel',
  'm_pageNavigator', 'm_pageRenderer', 'm_pageMode', 'm_zoomMode',
  'm_zoomFactor', 'm_currentSearchResultIndex', 'm_pageSpacing',
  'm_documentMargins', 'm_blockPageScrolling',
  'm_documentStatusChangedConnection', 'm_viewport', 'm_pageCache',
  'm_cachedPagesLRU', 'm_pageCacheLimit', 'm_documentLayout',
  'm_screenResolution'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPdfView *QPdfViewPrivate::q_func() const': takes in Python
    what 'QPdfView *QPdfViewPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QPdfDocument>
    QPdfViewPrivate::m_document': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QPdfSearchModel>
    QPdfViewPrivate::m_searchModel': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  1 of the 19 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QPdfViewPrivate is created at the first use, not by
    'QPdfViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPdfViewPrivate.
  - Each name of Qt's QPdfViewPrivate that has no cute function yet,
    'scrollTo', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QPdfViewPrivate, each a class in here as in
  #  C++.

  class DocumentLayout(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPdfViewPrivate::DocumentLayout: a plain Python
    object standing in front of one C++ QPdfViewPrivate::DocumentLayout.

    C++ hands a QPdfViewPrivate::DocumentLayout around as a copy, so every
    C++ QPdfViewPrivate::DocumentLayout behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QPdfViewPrivate::DocumentLayout yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QPdfViewPrivate::DocumentLayout that Python can read are attributes, 1 in
    all: 'documentSize'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPdfViewPrivate::DocumentLayout::~DocumentLayout()': the
      destructor: Python removes its C++ QPdfViewPrivate::DocumentLayout by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QPdfViewPrivate::DocumentLayout is created at the first use,
      not by 'QPdfViewPrivate::DocumentLayout(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPdfViewPrivate::DocumentLayout back gives a copy
      the ritual made for Python, in a new cute
      QPdfViewPrivate::DocumentLayout.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPdfViewPrivate::DocumentLayout'

    #  Qt's '~QPdfViewPrivate::DocumentLayout()'. Naming it makes this a
    #  value class: Python owns every C++ QPdfViewPrivate::DocumentLayout
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QPdfViewPrivate14DocumentLayoutD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPdfViewPrivate::DocumentLayout, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    documentSize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @documentSize.GET
    def _getDocumentSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QPdfViewPrivate::DocumentLayout::documentSize' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QPdfViewPrivate::DocumentLayout. It keeps this object alive while it is
      held.
      """
      #  reads the data member QSize
      #      QPdfViewPrivate::DocumentLayout::documentSize
      address = self.uglySide.call(
          'ritual_get_15QPdfViewPrivate14DocumentLayout12documentSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @documentSize.SET
    def _setDocumentSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QPdfViewPrivate::DocumentLayout::documentSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('documentSize', value, QSize)
      #  writes the data member QSize
      #      QPdfViewPrivate::DocumentLayout::documentSize
      self.uglySide.call(
          'ritual_set_15QPdfViewPrivate14DocumentLayout12documentSize',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DocumentLayout:
      """
      Gives a new QPdfViewPrivate::DocumentLayout made by Qt's copy
      constructor: a C++ QPdfViewPrivate::DocumentLayout of its own, which
      Python owns, holding what this one holds.
      """
      return QPdfViewPrivate.DocumentLayout(self)

    def __deepcopy__(self, memo: dict) -> DocumentLayout:
      """As '__copy__': C++ copies a QPdfViewPrivate::DocumentLayout whole."""
      return QPdfViewPrivate.DocumentLayout(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPdfViewPrivate::DocumentLayout::DocumentLayout()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfviewprivate-documentlayout.html
      """
      #  QPdfViewPrivate::DocumentLayout::DocumentLayout()
      self._noteCreation(
          QPdfViewPrivate.DocumentLayout, lambda: Rituals.callFrom(
              'QtPdfWidgets',
              'ritual_ZN15QPdfViewPrivate14DocumentLayoutC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QPdfViewPrivate.DocumentLayout) -> None:
      """
      Notes what was given, for Qt's
      'QPdfViewPrivate::DocumentLayout::DocumentLayout(const
      QPdfViewPrivate::DocumentLayout &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpdfviewprivate-documentlayout.html

      Parameters
      ----------

      other : QPdfViewPrivate.DocumentLayout
        Passed on as a value: Qt reads the C++
        QPdfViewPrivate::DocumentLayout, which stays Python's own.
      """
      #  QPdfViewPrivate::DocumentLayout::DocumentLayout(const
      #      QPdfViewPrivate::DocumentLayout &other)
      self._noteCreation(
          QPdfViewPrivate.DocumentLayout, lambda: Rituals.callFrom(
              'QtPdfWidgets',
              'ritual_ZN15QPdfViewPrivate14DocumentLayoutC1ERKS0_',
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
  __qt_class__ = 'QPdfViewPrivate'

  #  What C++ makes a QPdfViewPrivate of, unasked, where a QPdfViewPrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QPdfViewPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPdfView',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_document = Field()
  m_searchModel = Field()
  m_pageNavigator = Field()
  m_pageRenderer = Field()
  m_pageMode = Field()
  m_zoomMode = Field()
  m_zoomFactor = Field()
  m_currentSearchResultIndex = Field()
  m_pageSpacing = Field()
  m_documentMargins = Field()
  m_blockPageScrolling = Field()
  m_documentStatusChangedConnection = Field()
  m_viewport = Field()
  m_pageCache = Field()
  m_cachedPagesLRU = Field()
  m_pageCacheLimit = Field()
  m_documentLayout = Field()
  m_screenResolution = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QPdfView]:
    """
    Reads Qt's data member 'QPdfView * QPdfViewPrivate::q_ptr'.
    """
    #  reads the data member QPdfView * QPdfViewPrivate::q_ptr
    address = self.uglySide.call('ritual_get_15QPdfViewPrivate5q_ptr')
    return QPdfView._cuteAt(address)

  @m_document.GET
  def _getM_document(self) -> Optional[QPdfDocument]:
    """
    Reads Qt's data member 'QPointer<QPdfDocument>
    QPdfViewPrivate::m_document'.
    """
    #  reads the data member QPointer<QPdfDocument>
    #      QPdfViewPrivate::m_document
    address = self.uglySide.call('ritual_get_15QPdfViewPrivate10m_document')
    return QPdfDocument._cuteAt(address)

  @m_searchModel.GET
  def _getM_searchModel(self) -> Optional[QPdfSearchModel]:
    """
    Reads Qt's data member 'QPointer<QPdfSearchModel>
    QPdfViewPrivate::m_searchModel'.
    """
    #  reads the data member QPointer<QPdfSearchModel>
    #      QPdfViewPrivate::m_searchModel
    address = self.uglySide.call(
        'ritual_get_15QPdfViewPrivate13m_searchModel',
    )
    from ..QtPdf import QPdfSearchModel
    return QPdfSearchModel._cuteAt(address)

  @m_pageNavigator.GET
  def _getM_pageNavigator(self) -> Optional[QPdfPageNavigator]:
    """
    Reads Qt's data member 'QPdfPageNavigator *
    QPdfViewPrivate::m_pageNavigator'.
    """
    #  reads the data member QPdfPageNavigator *
    #      QPdfViewPrivate::m_pageNavigator
    address = self.uglySide.call(
        'ritual_get_15QPdfViewPrivate15m_pageNavigator',
    )
    from ..QtPdf import QPdfPageNavigator
    return QPdfPageNavigator._cuteAt(address)

  @m_pageRenderer.GET
  def _getM_pageRenderer(self) -> Optional[QPdfPageRenderer]:
    """
    Reads Qt's data member 'QPdfPageRenderer *
    QPdfViewPrivate::m_pageRenderer'.
    """
    #  reads the data member QPdfPageRenderer *
    #      QPdfViewPrivate::m_pageRenderer
    address = self.uglySide.call(
        'ritual_get_15QPdfViewPrivate14m_pageRenderer',
    )
    from ..QtPdf import QPdfPageRenderer
    return QPdfPageRenderer._cuteAt(address)

  @m_pageMode.GET
  def _getM_pageMode(self) -> QPdfView.PageMode:
    """
    Reads Qt's data member 'QPdfView::PageMode QPdfViewPrivate::m_pageMode'.
    """
    #  reads the data member QPdfView::PageMode QPdfViewPrivate::m_pageMode
    return QPdfView.PageMode(self.uglySide.call(
        'ritual_get_15QPdfViewPrivate10m_pageMode',
    ))

  @m_zoomMode.GET
  def _getM_zoomMode(self) -> QPdfView.ZoomMode:
    """
    Reads Qt's data member 'QPdfView::ZoomMode QPdfViewPrivate::m_zoomMode'.
    """
    #  reads the data member QPdfView::ZoomMode QPdfViewPrivate::m_zoomMode
    return QPdfView.ZoomMode(self.uglySide.call(
        'ritual_get_15QPdfViewPrivate10m_zoomMode',
    ))

  @m_zoomFactor.GET
  def _getM_zoomFactor(self) -> float:
    """
    Reads Qt's data member 'qreal QPdfViewPrivate::m_zoomFactor'.
    """
    #  reads the data member qreal QPdfViewPrivate::m_zoomFactor
    return self.uglySide.call('ritual_get_15QPdfViewPrivate12m_zoomFactor')

  @m_currentSearchResultIndex.GET
  def _getM_currentSearchResultIndex(self) -> int:
    """
    Reads Qt's data member 'int QPdfViewPrivate::m_currentSearchResultIndex'.
    """
    #  reads the data member int QPdfViewPrivate::m_currentSearchResultIndex
    return self.uglySide.call(
        'ritual_get_15QPdfViewPrivate26m_currentSearchResultIndex',
    )

  @m_pageSpacing.GET
  def _getM_pageSpacing(self) -> int:
    """
    Reads Qt's data member 'int QPdfViewPrivate::m_pageSpacing'.
    """
    #  reads the data member int QPdfViewPrivate::m_pageSpacing
    return self.uglySide.call('ritual_get_15QPdfViewPrivate13m_pageSpacing')

  @m_documentMargins.GET
  def _getM_documentMargins(self) -> QMargins:
    """
    Reads Qt's data member 'QMargins QPdfViewPrivate::m_documentMargins' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfViewPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMargins QPdfViewPrivate::m_documentMargins
    address = self.uglySide.call(
        'ritual_get_15QPdfViewPrivate17m_documentMargins',
    )
    from ..QtCore import QMargins
    return QMargins._cuteInside(address, self)

  @m_blockPageScrolling.GET
  def _getM_blockPageScrolling(self) -> bool:
    """
    Reads Qt's data member 'bool QPdfViewPrivate::m_blockPageScrolling'.
    """
    #  reads the data member bool QPdfViewPrivate::m_blockPageScrolling
    return self.uglySide.call(
        'ritual_get_15QPdfViewPrivate20m_blockPageScrolling',
    )

  @m_documentStatusChangedConnection.GET
  def _getM_documentStatusChangedConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QPdfViewPrivate::m_documentStatusChangedConnection' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPdfViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QPdfViewPrivate::m_documentStatusChangedConnection
    address = self.uglySide.call(
        'ritual_get_15QPdfViewPrivate33m_documentStatusChangedConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_viewport.GET
  def _getM_viewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPdfViewPrivate::m_viewport' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPdfViewPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QPdfViewPrivate::m_viewport
    address = self.uglySide.call('ritual_get_15QPdfViewPrivate10m_viewport')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_pageCache.GET
  def _getM_pageCache(self) -> QHash[int, QImage]:
    """
    Reads Qt's data member 'QHash<int, QImage> QPdfViewPrivate::m_pageCache'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPdfViewPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QHash<int, QImage> QPdfViewPrivate::m_pageCache
    address = self.uglySide.call('ritual_get_15QPdfViewPrivate11m_pageCache')
    from ..QtGui import QImage
    return QHash[int, QImage]._cuteInside(address, self)

  @m_cachedPagesLRU.GET
  def _getM_cachedPagesLRU(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QPdfViewPrivate::m_cachedPagesLRU' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfViewPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<int> QPdfViewPrivate::m_cachedPagesLRU
    address = self.uglySide.call(
        'ritual_get_15QPdfViewPrivate16m_cachedPagesLRU',
    )
    return QList[int]._cuteInside(address, self)

  @m_pageCacheLimit.GET
  def _getM_pageCacheLimit(self) -> int:
    """
    Reads Qt's data member 'int QPdfViewPrivate::m_pageCacheLimit'.
    """
    #  reads the data member int QPdfViewPrivate::m_pageCacheLimit
    return self.uglySide.call(
        'ritual_get_15QPdfViewPrivate16m_pageCacheLimit',
    )

  @m_documentLayout.GET
  def _getM_documentLayout(self) -> DocumentLayout:
    """
    Reads Qt's data member 'QPdfViewPrivate::DocumentLayout
    QPdfViewPrivate::m_documentLayout' in place: what it gives stands for the
    member itself, and a change made through it changes this QPdfViewPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member DocumentLayout QPdfViewPrivate::m_documentLayout
    address = self.uglySide.call(
        'ritual_get_15QPdfViewPrivate16m_documentLayout',
    )
    return QPdfViewPrivate.DocumentLayout._cuteInside(address, self)

  @m_screenResolution.GET
  def _getM_screenResolution(self) -> float:
    """
    Reads Qt's data member 'qreal QPdfViewPrivate::m_screenResolution'.
    """
    #  reads the data member qreal QPdfViewPrivate::m_screenResolution
    return self.uglySide.call(
        'ritual_get_15QPdfViewPrivate18m_screenResolution',
    )

  @overload(int)
  def yPositionForPage(self, page: int) -> float:
    """
    Calls Qt's 'qreal QPdfViewPrivate::yPositionForPage(int page) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#yPositionForPage

    Parameters
    ----------

    page : int
      Passed on as it is.
    """
    #  qreal QPdfViewPrivate::yPositionForPage(int page) const
    return self.uglySide.call(
        'ritual_ZNK15QPdfViewPrivate16yPositionForPageEi', page,
    )

  @overload(int)
  def screenScaleTransform(self, page: int) -> QTransform:
    """
    Calls Qt's 'QTransform QPdfViewPrivate::screenScaleTransform(int page)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#screenScaleTransform

    Parameters
    ----------

    page : int
      Passed on as it is.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QPdfViewPrivate::screenScaleTransform(int page) const
    address = self.uglySide.call(
        'ritual_ZNK15QPdfViewPrivate20screenScaleTransformEi', page,
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def calculateDocumentLayout(self) -> DocumentLayout:
    """
    Calls Qt's 'DocumentLayout QPdfViewPrivate::calculateDocumentLayout()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#calculateDocumentLayout

    Returns
    -------

    DocumentLayout
      A new cute QPdfViewPrivate::DocumentLayout around the copy Qt gave
      back. Python owns it.
    """
    #  DocumentLayout QPdfViewPrivate::calculateDocumentLayout() const
    address = self.uglySide.call(
        'ritual_ZNK15QPdfViewPrivate23calculateDocumentLayoutEv',
    )
    return QPdfViewPrivate.DocumentLayout._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QPdfView) -> None:
    """
    Writes Qt's data member 'QPdfView * QPdfViewPrivate::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPdfView, NoneType)):
      raise TypeException('q_ptr', value, QPdfView, NoneType)
    #  writes the data member QPdfView * QPdfViewPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate5q_ptr', self._addressOf(value),
    )

  @m_pageNavigator.SET
  def _setM_pageNavigator(self, value: QPdfPageNavigator) -> None:
    """
    Writes Qt's data member 'QPdfPageNavigator *
    QPdfViewPrivate::m_pageNavigator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPdf import QPdfPageNavigator
    if not isinstance(value, (QPdfPageNavigator, NoneType)):
      raise TypeException(
          'm_pageNavigator', value, QPdfPageNavigator, NoneType)
    #  writes the data member QPdfPageNavigator *
    #      QPdfViewPrivate::m_pageNavigator
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate15m_pageNavigator',
        self._addressOf(value),
    )

  @m_pageRenderer.SET
  def _setM_pageRenderer(self, value: QPdfPageRenderer) -> None:
    """
    Writes Qt's data member 'QPdfPageRenderer *
    QPdfViewPrivate::m_pageRenderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPdf import QPdfPageRenderer
    if not isinstance(value, (QPdfPageRenderer, NoneType)):
      raise TypeException(
          'm_pageRenderer', value, QPdfPageRenderer, NoneType)
    #  writes the data member QPdfPageRenderer *
    #      QPdfViewPrivate::m_pageRenderer
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate14m_pageRenderer',
        self._addressOf(value),
    )

  @m_pageMode.SET
  def _setM_pageMode(self, value: QPdfView.PageMode) -> None:
    """
    Writes Qt's data member 'QPdfView::PageMode QPdfViewPrivate::m_pageMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPdfView.PageMode):
      raise TypeException('m_pageMode', value, QPdfView.PageMode)
    #  writes the data member QPdfView::PageMode QPdfViewPrivate::m_pageMode
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate10m_pageMode', value.value,
    )

  @m_zoomMode.SET
  def _setM_zoomMode(self, value: QPdfView.ZoomMode) -> None:
    """
    Writes Qt's data member 'QPdfView::ZoomMode QPdfViewPrivate::m_zoomMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPdfView.ZoomMode):
      raise TypeException('m_zoomMode', value, QPdfView.ZoomMode)
    #  writes the data member QPdfView::ZoomMode QPdfViewPrivate::m_zoomMode
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate10m_zoomMode', value.value,
    )

  @m_zoomFactor.SET
  def _setM_zoomFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPdfViewPrivate::m_zoomFactor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zoomFactor', value, int, float)
    #  writes the data member qreal QPdfViewPrivate::m_zoomFactor
    self.uglySide.call('ritual_set_15QPdfViewPrivate12m_zoomFactor', value)

  @m_currentSearchResultIndex.SET
  def _setM_currentSearchResultIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QPdfViewPrivate::m_currentSearchResultIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentSearchResultIndex', value, int)
    #  writes the data member int QPdfViewPrivate::m_currentSearchResultIndex
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate26m_currentSearchResultIndex', value,
    )

  @m_pageSpacing.SET
  def _setM_pageSpacing(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfViewPrivate::m_pageSpacing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pageSpacing', value, int)
    #  writes the data member int QPdfViewPrivate::m_pageSpacing
    self.uglySide.call('ritual_set_15QPdfViewPrivate13m_pageSpacing', value)

  @m_documentMargins.SET
  def _setM_documentMargins(self, value: QMargins) -> None:
    """
    Writes Qt's data member 'QMargins QPdfViewPrivate::m_documentMargins'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMargins
    if not isinstance(value, QMargins):
      raise TypeException('m_documentMargins', value, QMargins)
    #  writes the data member QMargins QPdfViewPrivate::m_documentMargins
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate17m_documentMargins',
        self._valueOf(value, 'QMargins'),
    )

  @m_blockPageScrolling.SET
  def _setM_blockPageScrolling(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPdfViewPrivate::m_blockPageScrolling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blockPageScrolling', value, bool)
    #  writes the data member bool QPdfViewPrivate::m_blockPageScrolling
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate20m_blockPageScrolling', value,
    )

  @m_documentStatusChangedConnection.SET
  def _setM_documentStatusChangedConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QPdfViewPrivate::m_documentStatusChangedConnection'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_documentStatusChangedConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QPdfViewPrivate::m_documentStatusChangedConnection
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate33m_documentStatusChangedConnection',
        self._valueOf(value),
    )

  @m_viewport.SET
  def _setM_viewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPdfViewPrivate::m_viewport'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_viewport', value, QRect)
    #  writes the data member QRect QPdfViewPrivate::m_viewport
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate10m_viewport', self._valueOf(value),
    )

  @m_pageCache.SET
  def _setM_pageCache(self, value: QHash[int, QImage]) -> None:
    """
    Writes Qt's data member 'QHash<int, QImage>
    QPdfViewPrivate::m_pageCache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if isinstance(value, (list, tuple)):
      value = QHash[int, QImage](value)
    if not isinstance(value, QHash[int, QImage]):
      raise TypeException('m_pageCache', value, QHash[int, QImage])
    #  writes the data member QHash<int, QImage> QPdfViewPrivate::m_pageCache
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate11m_pageCache', self._valueOf(value),
    )

  @m_cachedPagesLRU.SET
  def _setM_cachedPagesLRU(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QPdfViewPrivate::m_cachedPagesLRU'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_cachedPagesLRU', value, QList[int])
    #  writes the data member QList<int> QPdfViewPrivate::m_cachedPagesLRU
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate16m_cachedPagesLRU',
        self._valueOf(value),
    )

  @m_pageCacheLimit.SET
  def _setM_pageCacheLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfViewPrivate::m_pageCacheLimit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pageCacheLimit', value, int)
    #  writes the data member int QPdfViewPrivate::m_pageCacheLimit
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate16m_pageCacheLimit', value,
    )

  @m_documentLayout.SET
  def _setM_documentLayout(self, value: DocumentLayout) -> None:
    """
    Writes Qt's data member 'QPdfViewPrivate::DocumentLayout
    QPdfViewPrivate::m_documentLayout'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPdfViewPrivate.DocumentLayout):
      raise TypeException(
          'm_documentLayout', value, QPdfViewPrivate.DocumentLayout)
    #  writes the data member DocumentLayout
    #      QPdfViewPrivate::m_documentLayout
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate16m_documentLayout',
        self._valueOf(value),
    )

  @m_screenResolution.SET
  def _setM_screenResolution(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPdfViewPrivate::m_screenResolution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_screenResolution', value, int, float)
    #  writes the data member qreal QPdfViewPrivate::m_screenResolution
    self.uglySide.call(
        'ritual_set_15QPdfViewPrivate18m_screenResolution', value,
    )

  @overload(QRect)
  def setViewport(self, viewport: QRect) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::setViewport(QRect viewport)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfviewprivate.html#setViewport

    Parameters
    ----------

    viewport : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QPdfViewPrivate::setViewport(QRect viewport)
    self.uglySide.call(
        'ritual_ZN15QPdfViewPrivate11setViewportE5QRect',
        self._valueOf(viewport),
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

  @overload(QPdfView)
  @overload(NoneType)
  def __init__(self, q: Optional[QPdfView]) -> None:
    """
    Notes what was given, for Qt's 'QPdfViewPrivate::QPdfViewPrivate(QPdfView
    *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#QPdfViewPrivate

    Parameters
    ----------

    q : Optional[QPdfView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPdfViewPrivate::QPdfViewPrivate(QPdfView *q)
    self._noteCreation(QPdfViewPrivate, lambda: Rituals.callFrom(
        'QtPdfWidgets', 'ritual_ZN15QPdfViewPrivateC1EP8QPdfView',
        self._addressOf(q),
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

  def q_func(self) -> Optional[QPdfView]:
    """
    Calls Qt's 'QPdfView *QPdfViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfviewprivate.html#q_func

    Returns
    -------

    Optional[QPdfView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPdfView *QPdfViewPrivate::q_func()
    address = self.uglySide.call('ritual_ZN15QPdfViewPrivate6q_funcEv')
    return QPdfView._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfviewprivate.html#init
    """
    #  void QPdfViewPrivate::init()
    self.uglySide.call('ritual_ZN15QPdfViewPrivate4initEv')

  @overload(QPdfDocument.Status)
  def documentStatusChanged(self, status: QPdfDocument.Status) -> None:
    """
    Calls Qt's 'void
    QPdfViewPrivate::documentStatusChanged(QPdfDocument::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#documentStatusChanged

    Parameters
    ----------

    status : QPdfDocument.Status
      Passed on as its number.
    """
    #  void QPdfViewPrivate::documentStatusChanged(QPdfDocument::Status
    #      status)
    self.uglySide.call(
        'ritual_ZN15QPdfViewPrivate21documentStatusChangedEN12QPdfDocument6'
        'StatusE',
        status.value,
    )

  @overload(int)
  def currentPageChanged(self, currentPage: int) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::currentPageChanged(int currentPage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#currentPageChanged

    Parameters
    ----------

    currentPage : int
      Passed on as it is.
    """
    #  void QPdfViewPrivate::currentPageChanged(int currentPage)
    self.uglySide.call(
        'ritual_ZN15QPdfViewPrivate18currentPageChangedEi', currentPage,
    )

  @overload(float)
  def currentZoomChanged(self, currentZoom: float) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::currentZoomChanged(qreal currentZoom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#currentZoomChanged

    Parameters
    ----------

    currentZoom : float
      Passed on as it is.
    """
    #  void QPdfViewPrivate::currentZoomChanged(qreal currentZoom)
    self.uglySide.call(
        'ritual_ZN15QPdfViewPrivate18currentZoomChangedEd', currentZoom,
    )

  def calculateViewport(self) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::calculateViewport()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#calculateViewport
    """
    #  void QPdfViewPrivate::calculateViewport()
    self.uglySide.call('ritual_ZN15QPdfViewPrivate17calculateViewportEv')

  def updateScrollBars(self) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::updateScrollBars()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#updateScrollBars
    """
    #  void QPdfViewPrivate::updateScrollBars()
    self.uglySide.call('ritual_ZN15QPdfViewPrivate16updateScrollBarsEv')

  @overload(int, QSize, QImage, int)
  def pageRendered(
      self,
      pageNumber: int,
      imageSize: QSize,
      image: QImage,
      requestId: int,
  ) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::pageRendered(int pageNumber, QSize
    imageSize, const QImage &image, quint64 requestId)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfviewprivate.html#pageRendered

    Parameters
    ----------

    pageNumber : int
      Passed on as it is.

    imageSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    requestId : int
      Passed on as it is.
    """
    #  void QPdfViewPrivate::pageRendered(int pageNumber, QSize imageSize,
    #      const QImage &image, quint64 requestId)
    self.uglySide.call(
        'ritual_ZN15QPdfViewPrivate12pageRenderedEi5QSizeRK6QImagey',
        pageNumber, self._valueOf(imageSize), self._valueOf(image),
        requestId,
    )

  def invalidateDocumentLayout(self) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::invalidateDocumentLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#invalidateDocumentLayout
    """
    #  void QPdfViewPrivate::invalidateDocumentLayout()
    self.uglySide.call(
        'ritual_ZN15QPdfViewPrivate24invalidateDocumentLayoutEv',
    )

  def invalidatePageCache(self) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::invalidatePageCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#invalidatePageCache
    """
    #  void QPdfViewPrivate::invalidatePageCache()
    self.uglySide.call('ritual_ZN15QPdfViewPrivate19invalidatePageCacheEv')

  @overload(QPointF)
  def pagePosition(self, viewPosition: QPointF) -> QPdfLink:
    """
    Calls Qt's 'QPdfLink QPdfViewPrivate::pagePosition(const QPointF
    &viewPosition)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdfviewprivate.html#pagePosition

    Parameters
    ----------

    viewPosition : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPdfLink
      A new cute QPdfLink around the copy Qt gave back. Python owns it.
    """
    #  QPdfLink QPdfViewPrivate::pagePosition(const QPointF &viewPosition)
    address = self.uglySide.call(
        'ritual_ZN15QPdfViewPrivate12pagePositionERK7QPointF',
        self._valueOf(viewPosition, 'QPointF'),
    )
    from ..QtPdf import QPdfLink
    return QPdfLink._cuteOwning(address)

  def updateDocumentLayout(self) -> None:
    """
    Calls Qt's 'void QPdfViewPrivate::updateDocumentLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfviewprivate.html#updateDocumentLayout
    """
    #  void QPdfViewPrivate::updateDocumentLayout()
    self.uglySide.call('ritual_ZN15QPdfViewPrivate20updateDocumentLayoutEv')

  @staticmethod
  def scrollTo(*__, **_) -> Never:
    """
    Qt's 'void QPdfViewPrivate::scrollTo(const QPdfLink &link)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'qLcWLink'.
    """
    raise NotImplementedError(
        "'QPdfViewPrivate.scrollTo' has no cute function yet. Qt's 'void "
        "QPdfViewPrivate::scrollTo(const QPdfLink &link)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'qLcWLink'.")
