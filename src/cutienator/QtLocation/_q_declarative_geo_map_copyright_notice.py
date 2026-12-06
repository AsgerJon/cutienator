"""
QDeclarativeGeoMapCopyrightNotice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapcopyrightsnotice_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QDeclarativeGeoMapCopyrightNotice to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem, QQuickPaintedItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor, QImage, QMouseEvent, QPainter
  from . import QDeclarativeGeoMap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QDeclarativeGeoMap = WAIT['QDeclarativeGeoMap']
  QImage = WAIT['QImage']
  QMouseEvent = WAIT['QMouseEvent']
  QPainter = WAIT['QPainter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDeclarativeGeoMapCopyrightNotice(QQuickPaintedItem):
  """
  The cute side of Qt's QDeclarativeGeoMapCopyrightNotice: a plain Python
  object standing in front of one C++ QDeclarativeGeoMapCopyrightNotice.

  It is built on the cute 'QQuickPaintedItem', as Qt's
  QDeclarativeGeoMapCopyrightNotice is built on Qt's QQuickPaintedItem, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QDeclarativeGeoMapCopyrightNotice that has a ritual
  and that Python can call so far, 25 names in all: 'metaObject', 'tr',
  'setCopyrightsZ', 'setCopyrightsVisible', 'copyrightsVisible',
  'anchorToBottomLeft', 'setMapSource', 'mapSource', 'styleSheet',
  'setStyleSheet', 'copyrightsImageChanged', 'copyrightsChanged',
  'onCopyrightsStyleSheetChanged', 'linkActivated', 'mapSourceChanged',
  'backgroundColorChanged', 'styleSheetChanged', 'copyrightsVisibleChanged',
  'paint', 'mousePressEvent', 'mouseReleaseEvent', 'rasterizeHtmlAndUpdate',
  'connectMap', 'createCopyright', 'd_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  QDeclarativeGeoMapCopyrightNotice that Python can read are attributes, 9 in
  all: 'm_copyrightsHtml', 'm_html', 'm_copyrightsImage', 'm_activeAnchor',
  'm_copyrightsVisible', 'm_mapSource', 'm_backgroundColor', 'm_styleSheet',
  'm_userDefinedStyleSheet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDeclarativeGeoMapCopyrightNotice::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QDeclarativeGeoMapCopyrightNotice::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QDeclarativeGeoMapCopyrightNotice::~QDeclarativeGeoMapCopyrightNotice(
    )': the destructor: Python never removes a C++
    QDeclarativeGeoMapCopyrightNotice.
  - Qt's 'const QDeclarativeGeoMapCopyrightNoticePrivate
    *QDeclarativeGeoMapCopyrightNotice::d_func() const': takes in Python what
    'QDeclarativeGeoMapCopyrightNoticePrivate
    *QDeclarativeGeoMapCopyrightNotice::d_func()' takes.
  - Qt's 'writes the data member QPointer<QDeclarativeGeoMap>
    QDeclarativeGeoMapCopyrightNotice::m_mapSource': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 34 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QDeclarativeGeoMapCopyrightNotice is created at the first use,
    not by 'QDeclarativeGeoMapCopyrightNotice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDeclarativeGeoMapCopyrightNotice.
  - Qt tells when it has removed the C++ QDeclarativeGeoMapCopyrightNotice.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QDeclarativeGeoMapCopyrightNotice::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativeGeoMapCopyrightNotice::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtLocation',
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeclarativeGeoMapCopyrightNotice'
  #  The signals Qt declares in QDeclarativeGeoMapCopyrightNotice, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'linkActivated', 'mapSourceChanged', 'backgroundColorChanged',
      'styleSheetChanged', 'copyrightsVisibleChanged',
  )

  #  What C++ makes a QDeclarativeGeoMapCopyrightNotice of, unasked, where a
  #  QDeclarativeGeoMapCopyrightNotice is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QDeclarativeGeoMapCopyrightNotice is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  A C++ QDeclarativeGeoMapCopyrightNotice Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDeclarativeGeoMapCopyrightNotice'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeclarativeGeoMapCopyrightNotice, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_copyrightsHtml = Field()
  m_html = Field()
  m_copyrightsImage = Field()
  m_activeAnchor = Field()
  m_copyrightsVisible = Field()
  m_mapSource = Field()
  m_backgroundColor = Field()
  m_styleSheet = Field()
  m_userDefinedStyleSheet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_copyrightsHtml.GET
  def _getM_copyrightsHtml(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'QTextDocument *
    QDeclarativeGeoMapCopyrightNotice::m_copyrightsHtml'.
    """
    #  reads the data member QTextDocument *
    #      QDeclarativeGeoMapCopyrightNotice::m_copyrightsHtml
    address = self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice16m_copyrightsHtml',
    )
    from ..QtGui import QTextDocument
    return QTextDocument._cuteAt(address)

  @m_html.GET
  def _getM_html(self) -> str:
    """
    Reads Qt's data member 'QString
    QDeclarativeGeoMapCopyrightNotice::m_html'.
    """
    #  reads the data member QString
    #      QDeclarativeGeoMapCopyrightNotice::m_html
    return self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice6m_html',
    )

  @m_copyrightsImage.GET
  def _getM_copyrightsImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage
    QDeclarativeGeoMapCopyrightNotice::m_copyrightsImage' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDeclarativeGeoMapCopyrightNotice. It keeps this object alive while
    it is held.
    """
    #  reads the data member QImage
    #      QDeclarativeGeoMapCopyrightNotice::m_copyrightsImage
    address = self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice17m_copyrightsImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_activeAnchor.GET
  def _getM_activeAnchor(self) -> str:
    """
    Reads Qt's data member 'QString
    QDeclarativeGeoMapCopyrightNotice::m_activeAnchor'.
    """
    #  reads the data member QString
    #      QDeclarativeGeoMapCopyrightNotice::m_activeAnchor
    return self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice14m_activeAnchor',
    )

  @m_copyrightsVisible.GET
  def _getM_copyrightsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    QDeclarativeGeoMapCopyrightNotice::m_copyrightsVisible'.
    """
    #  reads the data member bool
    #      QDeclarativeGeoMapCopyrightNotice::m_copyrightsVisible
    return self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice19m_copyrightsVisibl'
        'e',
    )

  @m_mapSource.GET
  def _getM_mapSource(self) -> Optional[QDeclarativeGeoMap]:
    """
    Reads Qt's data member 'QPointer<QDeclarativeGeoMap>
    QDeclarativeGeoMapCopyrightNotice::m_mapSource'.
    """
    #  reads the data member QPointer<QDeclarativeGeoMap>
    #      QDeclarativeGeoMapCopyrightNotice::m_mapSource
    address = self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice11m_mapSource',
    )
    from . import QDeclarativeGeoMap
    return QDeclarativeGeoMap._cuteAt(address)

  @m_backgroundColor.GET
  def _getM_backgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QDeclarativeGeoMapCopyrightNotice::m_backgroundColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDeclarativeGeoMapCopyrightNotice. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor
    #      QDeclarativeGeoMapCopyrightNotice::m_backgroundColor
    address = self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice17m_backgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_styleSheet.GET
  def _getM_styleSheet(self) -> str:
    """
    Reads Qt's data member 'QString
    QDeclarativeGeoMapCopyrightNotice::m_styleSheet'.
    """
    #  reads the data member QString
    #      QDeclarativeGeoMapCopyrightNotice::m_styleSheet
    return self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice12m_styleSheet',
    )

  @m_userDefinedStyleSheet.GET
  def _getM_userDefinedStyleSheet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QDeclarativeGeoMapCopyrightNotice::m_userDefinedStyleSheet'.
    """
    #  reads the data member bool
    #      QDeclarativeGeoMapCopyrightNotice::m_userDefinedStyleSheet
    return self.uglySide.call(
        'ritual_get_33QDeclarativeGeoMapCopyrightNotice23m_userDefinedStyle'
        'Sheet',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QDeclarativeGeoMapCopyrightNotice::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDeclarativeGeoMapCopyrightNotice::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK33QDeclarativeGeoMapCopyrightNotice10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def copyrightsVisible(self) -> bool:
    """
    Calls Qt's 'bool QDeclarativeGeoMapCopyrightNotice::copyrightsVisible()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html
    """
    #  bool QDeclarativeGeoMapCopyrightNotice::copyrightsVisible() const
    return self.uglySide.call(
        'ritual_ZNK33QDeclarativeGeoMapCopyrightNotice17copyrightsVisibleEv',
    )

  def styleSheet(self) -> str:
    """
    Calls Qt's 'QString QDeclarativeGeoMapCopyrightNotice::styleSheet()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html#styleSheet

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativeGeoMapCopyrightNotice::styleSheet() const
    return self.uglySide.call(
        'ritual_ZNK33QDeclarativeGeoMapCopyrightNotice10styleSheetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_copyrightsHtml.SET
  def _setM_copyrightsHtml(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'QTextDocument *
    QDeclarativeGeoMapCopyrightNotice::m_copyrightsHtml'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('m_copyrightsHtml', value, QTextDocument, NoneType)
    #  writes the data member QTextDocument *
    #      QDeclarativeGeoMapCopyrightNotice::m_copyrightsHtml
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice16m_copyrightsHtml',
        self._addressOf(value),
    )

  @m_html.SET
  def _setM_html(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDeclarativeGeoMapCopyrightNotice::m_html'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_html', value, str)
    #  writes the data member QString
    #      QDeclarativeGeoMapCopyrightNotice::m_html
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice6m_html', value,
    )

  @m_copyrightsImage.SET
  def _setM_copyrightsImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage
    QDeclarativeGeoMapCopyrightNotice::m_copyrightsImage'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_copyrightsImage', value, QImage)
    #  writes the data member QImage
    #      QDeclarativeGeoMapCopyrightNotice::m_copyrightsImage
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice17m_copyrightsImage',
        self._valueOf(value),
    )

  @m_activeAnchor.SET
  def _setM_activeAnchor(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDeclarativeGeoMapCopyrightNotice::m_activeAnchor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_activeAnchor', value, str)
    #  writes the data member QString
    #      QDeclarativeGeoMapCopyrightNotice::m_activeAnchor
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice14m_activeAnchor',
        value,
    )

  @m_copyrightsVisible.SET
  def _setM_copyrightsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QDeclarativeGeoMapCopyrightNotice::m_copyrightsVisible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_copyrightsVisible', value, bool)
    #  writes the data member bool
    #      QDeclarativeGeoMapCopyrightNotice::m_copyrightsVisible
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice19m_copyrightsVisibl'
        'e',
        value,
    )

  @m_backgroundColor.SET
  def _setM_backgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QDeclarativeGeoMapCopyrightNotice::m_backgroundColor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_backgroundColor', value, QColor)
    #  writes the data member QColor
    #      QDeclarativeGeoMapCopyrightNotice::m_backgroundColor
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice17m_backgroundColor',
        self._valueOf(value),
    )

  @m_styleSheet.SET
  def _setM_styleSheet(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDeclarativeGeoMapCopyrightNotice::m_styleSheet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_styleSheet', value, str)
    #  writes the data member QString
    #      QDeclarativeGeoMapCopyrightNotice::m_styleSheet
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice12m_styleSheet',
        value,
    )

  @m_userDefinedStyleSheet.SET
  def _setM_userDefinedStyleSheet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QDeclarativeGeoMapCopyrightNotice::m_userDefinedStyleSheet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_userDefinedStyleSheet', value, bool)
    #  writes the data member bool
    #      QDeclarativeGeoMapCopyrightNotice::m_userDefinedStyleSheet
    self.uglySide.call(
        'ritual_set_33QDeclarativeGeoMapCopyrightNotice23m_userDefinedStyle'
        'Sheet',
        value,
    )

  @overload(float)
  def setCopyrightsZ(self, copyrightsZ: float) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapCopyrightNotice::setCopyrightsZ(qreal
    copyrightsZ)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    copyrightsZ : float
      Passed on as it is.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::setCopyrightsZ(qreal
    #      copyrightsZ)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice14setCopyrightsZEd',
        copyrightsZ,
    )

  @overload(bool)
  def setCopyrightsVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::setCopyrightsVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::setCopyrightsVisible(bool
    #      visible)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice20setCopyrightsVisible'
        'Eb',
        visible,
    )

  @overload(QDeclarativeGeoMap)
  @overload(NoneType)
  def setMapSource(self, mapSource: Optional[QDeclarativeGeoMap]) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::setMapSource(QDeclarativeGeoMap
    *mapSource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    mapSource : Optional[QDeclarativeGeoMap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QDeclarativeGeoMapCopyrightNotice::setMapSource(QDeclarativeGeoMap
    #      *mapSource)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice12setMapSourceEP18QDec'
        'larativeGeoMap',
        self._addressOf(mapSource),
    )

  @overload(str)
  def setStyleSheet(self, styleSheet: str) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapCopyrightNotice::setStyleSheet(const
    QString &styleSheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    styleSheet : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::setStyleSheet(const QString
    #      &styleSheet)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice13setStyleSheetERK7QSt'
        'ring',
        styleSheet,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QDeclarativeGeoMapCopyrightNotice::QDeclarativeGeoMapCopyrightNotice(
    QQuickItem *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDeclarativeGeoMapCopyrightNotice::
    #      QDeclarativeGeoMapCopyrightNotice(QQuickItem *parent)
    self._noteCreation(
        QDeclarativeGeoMapCopyrightNotice, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN33QDeclarativeGeoMapCopyrightNoticeC1EP10QQuickItem',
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

  def anchorToBottomLeft(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::anchorToBottomLeft()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html
    """
    #  void QDeclarativeGeoMapCopyrightNotice::anchorToBottomLeft()
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice18anchorToBottomLeftEv',
    )

  def mapSource(self) -> Optional[QDeclarativeGeoMap]:
    """
    Calls Qt's 'QDeclarativeGeoMap
    *QDeclarativeGeoMapCopyrightNotice::mapSource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html#mapSource

    Returns
    -------

    Optional[QDeclarativeGeoMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativeGeoMap *QDeclarativeGeoMapCopyrightNotice::mapSource()
    address = self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice9mapSourceEv',
    )
    from . import QDeclarativeGeoMap
    return QDeclarativeGeoMap._cuteAt(address)

  @overload(QImage)
  def copyrightsImageChanged(self, copyrightsImage: QImage) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::copyrightsImageChanged(const QImage
    &copyrightsImage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    copyrightsImage : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::copyrightsImageChanged(const
    #      QImage &copyrightsImage)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice22copyrightsImageChang'
        'edERK6QImage',
        self._valueOf(copyrightsImage),
    )

  @overload(str)
  def copyrightsChanged(self, copyrightsHtml: str) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::copyrightsChanged(const QString
    &copyrightsHtml)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    copyrightsHtml : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::copyrightsChanged(const
    #      QString &copyrightsHtml)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice17copyrightsChangedERK'
        '7QString',
        copyrightsHtml,
    )

  @overload(str)
  def onCopyrightsStyleSheetChanged(self, styleSheet: str) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::onCopyrightsStyleSheetChanged(const
    QString &styleSheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    styleSheet : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::onCopyrightsStyleSheetChanged(
    #      const QString &styleSheet)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice29onCopyrightsStyleShe'
        'etChangedERK7QString',
        styleSheet,
    )

  @overload(str)
  def linkActivated(self, link: str) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapCopyrightNotice::linkActivated(const
    QString &link)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    link : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::linkActivated(const QString
    #      &link)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice13linkActivatedERK7QSt'
        'ring',
        link,
    )

  def mapSourceChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapCopyrightNotice::mapSourceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html
    """
    #  void QDeclarativeGeoMapCopyrightNotice::mapSourceChanged()
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice16mapSourceChangedEv',
    )

  @overload(QColor)
  def backgroundColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::backgroundColorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::backgroundColorChanged(const
    #      QColor &color)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice22backgroundColorChang'
        'edERK6QColor',
        self._valueOf(color),
    )

  @overload(str)
  def styleSheetChanged(self, styleSheet: str) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::styleSheetChanged(const QString
    &styleSheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    styleSheet : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::styleSheetChanged(const
    #      QString &styleSheet)
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice17styleSheetChangedERK'
        '7QString',
        styleSheet,
    )

  def copyrightsVisibleChanged(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::copyrightsVisibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html
    """
    #  void QDeclarativeGeoMapCopyrightNotice::copyrightsVisibleChanged()
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice24copyrightsVisibleCha'
        'ngedEv',
    )

  @overload(QPainter)
  @overload(NoneType)
  def paint(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapCopyrightNotice::paint(QPainter
    *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::paint(QPainter *painter)
    ritual = 'ritual_ZN33QDeclarativeGeoMapCopyrightNotice5paintEP8QPainter'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN33QDeclarativeGeoMapCopyrightNotice5paintEP8QPainte'
          'r')
    self.uglySide.call(ritual, self._addressOf(painter))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::mousePressEvent(QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::mousePressEvent(QMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice15mousePressEventEP11Q'
        'MouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN33QDeclarativeGeoMapCopyrightNotice15mousePressEven'
          'tEP11QMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::mouseReleaseEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativeGeoMapCopyrightNotice::mouseReleaseEvent(QMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice17mouseReleaseEventEP1'
        '1QMouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN33QDeclarativeGeoMapCopyrightNotice17mouseReleaseEv'
          'entEP11QMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  def rasterizeHtmlAndUpdate(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapCopyrightNotice::rasterizeHtmlAndUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html
    """
    #  void QDeclarativeGeoMapCopyrightNotice::rasterizeHtmlAndUpdate()
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice22rasterizeHtmlAndUpda'
        'teEv',
    )

  def connectMap(self) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapCopyrightNotice::connectMap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html#connectMap
    """
    #  void QDeclarativeGeoMapCopyrightNotice::connectMap()
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice10connectMapEv',
    )

  def createCopyright(self) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapCopyrightNotice::createCopyright()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html
    """
    #  void QDeclarativeGeoMapCopyrightNotice::createCopyright()
    self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice15createCopyrightEv',
    )

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QDeclarativeGeoMapCopyrightNoticePrivate
    *QDeclarativeGeoMapCopyrightNotice::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapcopyrightnotice.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QDeclarativeGeoMapCopyrightNoticePrivate
      *', as a number; None when Qt gave back no address.
    """
    #  QDeclarativeGeoMapCopyrightNoticePrivate
    #      *QDeclarativeGeoMapCopyrightNotice::d_func()
    return self.uglySide.call(
        'ritual_ZN33QDeclarativeGeoMapCopyrightNotice6d_funcEv',
    )
