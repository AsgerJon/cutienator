"""
QLabel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qlabel.h, Qt 6.12.0. Changes made here are lost, save
#  '_cuteLabelProviders', 'resourceProvider', 'setResourceProvider', written
#  by hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash
from . import QFrame, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Never, Optional, Tuple

  from ..QtCore import QEvent, QMetaObject, QSize
  from ..QtGui import QContextMenuEvent, QFocusEvent, QKeyEvent, QMouseEvent
  from ..QtGui import QMovie, QPaintEvent, QPicture, QPixmap
  from . import QLabelPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QEvent = WAIT['QEvent']
  QFocusEvent = WAIT['QFocusEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QMovie = WAIT['QMovie']
  QPaintEvent = WAIT['QPaintEvent']
  QPicture = WAIT['QPicture']
  QPixmap = WAIT['QPixmap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLabel(QFrame):
  """
  The cute side of Qt's QLabel: a plain Python object standing in front of
  one C++ QLabel.

  It is built on the cute 'QFrame', as Qt's QLabel is built on Qt's QFrame,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLabel that has a ritual and that Python can call so
  far, 53 names in all: 'metaObject', 'tr', 'text', 'pixmap', 'picture',
  'movie', 'textFormat', 'setTextFormat', 'alignment', 'setAlignment',
  'setWordWrap', 'wordWrap', 'indent', 'setIndent', 'margin', 'setMargin',
  'hasScaledContents', 'setScaledContents', 'sizeHint', 'minimumSizeHint',
  'setBuddy', 'buddy', 'heightForWidth', 'openExternalLinks',
  'setOpenExternalLinks', 'setTextInteractionFlags', 'textInteractionFlags',
  'setSelection', 'hasSelectedText', 'selectedText', 'selectionStart',
  'setText', 'setPixmap', 'setPicture', 'setMovie', 'setNum', 'clear',
  'linkActivated', 'linkHovered', 'event', 'keyPressEvent', 'paintEvent',
  'changeEvent', 'mousePressEvent', 'mouseMoveEvent', 'mouseReleaseEvent',
  'contextMenuEvent', 'focusInEvent', 'focusOutEvent', 'focusNextPrevChild',
  'd_func', 'resourceProvider', 'setResourceProvider'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QLabel::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QLabel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QLabel::~QLabel()': the destructor: Python never removes a C++
    QLabel.
  - Qt's 'const QLabelPrivate *QLabel::d_func() const': takes in Python what
    'QLabelPrivate *QLabel::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 66 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QLabel is created at the first use, not by 'QLabel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLabel.
  - Qt tells when it has removed the C++ QLabel. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's resource provider of the label, a std::function, is written by
    hand: 'setResourceProvider' takes any function of Python, called with
    a QUrl, as 'label.setResourceProvider(lambda url: image)', and Python
    holds it as long as Qt keeps it; 'resourceProvider' gives that
    function back.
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
    Calls Qt's 'QString QLabel::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#tr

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
    #  QString QLabel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN6QLabel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLabel'
  #  The signals Qt declares in QLabel, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('linkActivated', 'linkHovered')

  #  A C++ QLabel Python makes is of a Cute++ class, in which Python can take
  #  functions over. This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLabel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QLabel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QLabel::metaObject() const
    address = self.uglySide.call('ritual_ZNK6QLabel10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString QLabel::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QLabel::text() const
    return self.uglySide.call('ritual_ZNK6QLabel4textEv')

  @overload(Qt.ReturnByValueConstant)
  def pixmap(self, a0: Qt.ReturnByValueConstant) -> QPixmap:
    """
    Calls Qt's 'QPixmap QLabel::pixmap(Qt::ReturnByValueConstant a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#pixmap

    Parameters
    ----------

    a0 : Qt.ReturnByValueConstant
      Passed on as its number.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QLabel::pixmap(Qt::ReturnByValueConstant a0) const
    address = self.uglySide.call(
        'ritual_ZNK6QLabel6pixmapEN2Qt21ReturnByValueConstantE', a0.value,
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  @overload()
  def pixmap(self) -> QPixmap:
    """
    Calls Qt's 'QPixmap QLabel::pixmap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#pixmap

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QLabel::pixmap() const
    address = self.uglySide.call('ritual_ZNK6QLabel6pixmapEv')
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(Qt.ReturnByValueConstant)
  def picture(self, a0: Qt.ReturnByValueConstant) -> QPicture:
    """
    Calls Qt's 'QPicture QLabel::picture(Qt::ReturnByValueConstant a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#picture

    Parameters
    ----------

    a0 : Qt.ReturnByValueConstant
      Passed on as its number.

    Returns
    -------

    QPicture
      A new cute QPicture around the copy Qt gave back. Python owns it.
    """
    #  QPicture QLabel::picture(Qt::ReturnByValueConstant a0) const
    address = self.uglySide.call(
        'ritual_ZNK6QLabel7pictureEN2Qt21ReturnByValueConstantE', a0.value,
    )
    from ..QtGui import QPicture
    return QPicture._cuteOwning(address)

  @overload()
  def picture(self) -> QPicture:
    """
    Calls Qt's 'QPicture QLabel::picture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#picture

    Returns
    -------

    QPicture
      A new cute QPicture around the copy Qt gave back. Python owns it.
    """
    #  QPicture QLabel::picture() const
    address = self.uglySide.call('ritual_ZNK6QLabel7pictureEv')
    from ..QtGui import QPicture
    return QPicture._cuteOwning(address)

  def movie(self) -> Optional[QMovie]:
    """
    Calls Qt's 'QMovie *QLabel::movie() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#movie

    Returns
    -------

    Optional[QMovie]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMovie *QLabel::movie() const
    address = self.uglySide.call('ritual_ZNK6QLabel5movieEv')
    from ..QtGui import QMovie
    return QMovie._cuteAt(address)

  def textFormat(self) -> Qt.TextFormat:
    """
    Calls Qt's 'Qt::TextFormat QLabel::textFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#textFormat

    Returns
    -------

    Qt.TextFormat
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TextFormat(number)'
      gives.
    """
    #  Qt::TextFormat QLabel::textFormat() const
    return Qt.TextFormat(self.uglySide.call(
        'ritual_ZNK6QLabel10textFormatEv',
    ))

  def alignment(self) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QLabel::alignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#alignment

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QLabel::alignment() const
    return Qt.Alignment(self.uglySide.call('ritual_ZNK6QLabel9alignmentEv'))

  def wordWrap(self) -> bool:
    """
    Calls Qt's 'bool QLabel::wordWrap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#wordWrap
    """
    #  bool QLabel::wordWrap() const
    return self.uglySide.call('ritual_ZNK6QLabel8wordWrapEv')

  def indent(self) -> int:
    """
    Calls Qt's 'int QLabel::indent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#indent
    """
    #  int QLabel::indent() const
    return self.uglySide.call('ritual_ZNK6QLabel6indentEv')

  def margin(self) -> int:
    """
    Calls Qt's 'int QLabel::margin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#margin
    """
    #  int QLabel::margin() const
    return self.uglySide.call('ritual_ZNK6QLabel6marginEv')

  def hasScaledContents(self) -> bool:
    """
    Calls Qt's 'bool QLabel::hasScaledContents() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#hasScaledContents
    """
    #  bool QLabel::hasScaledContents() const
    return self.uglySide.call('ritual_ZNK6QLabel17hasScaledContentsEv')

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QLabel::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QLabel::sizeHint() const
    ritual = 'ritual_ZNK6QLabel8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QLabel8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QLabel::minimumSizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#minimumSizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QLabel::minimumSizeHint() const
    ritual = 'ritual_ZNK6QLabel15minimumSizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QLabel15minimumSizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def buddy(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QLabel::buddy() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#buddy

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QLabel::buddy() const
    address = self.uglySide.call('ritual_ZNK6QLabel5buddyEv')
    return QWidget._cuteAt(address)

  @overload(int)
  def heightForWidth(self, w: int) -> int:
    """
    Calls Qt's 'int QLabel::heightForWidth(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#heightForWidth

    Parameters
    ----------

    w : int
      Passed on as it is.
    """
    #  int QLabel::heightForWidth(int a0) const
    ritual = 'ritual_ZNK6QLabel14heightForWidthEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QLabel14heightForWidthEi'
    return self.uglySide.call(ritual, w)

  def openExternalLinks(self) -> bool:
    """
    Calls Qt's 'bool QLabel::openExternalLinks() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#openExternalLinks
    """
    #  bool QLabel::openExternalLinks() const
    return self.uglySide.call('ritual_ZNK6QLabel17openExternalLinksEv')

  def textInteractionFlags(self) -> Qt.TextInteractionFlags:
    """
    Calls Qt's 'Qt::TextInteractionFlags QLabel::textInteractionFlags()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#textInteractionFlags

    Returns
    -------

    Qt.TextInteractionFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::TextInteractionFlags QLabel::textInteractionFlags() const
    return Qt.TextInteractionFlags(self.uglySide.call(
        'ritual_ZNK6QLabel20textInteractionFlagsEv',
    ))

  def hasSelectedText(self) -> bool:
    """
    Calls Qt's 'bool QLabel::hasSelectedText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#hasSelectedText
    """
    #  bool QLabel::hasSelectedText() const
    return self.uglySide.call('ritual_ZNK6QLabel15hasSelectedTextEv')

  def selectedText(self) -> str:
    """
    Calls Qt's 'QString QLabel::selectedText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#selectedText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QLabel::selectedText() const
    return self.uglySide.call('ritual_ZNK6QLabel12selectedTextEv')

  def selectionStart(self) -> int:
    """
    Calls Qt's 'int QLabel::selectionStart() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#selectionStart
    """
    #  int QLabel::selectionStart() const
    return self.uglySide.call('ritual_ZNK6QLabel14selectionStartEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.TextFormat)
  def setTextFormat(self, format: Qt.TextFormat) -> None:
    """
    Calls Qt's 'void QLabel::setTextFormat(Qt::TextFormat a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setTextFormat

    Parameters
    ----------

    format : Qt.TextFormat
      Passed on as its number.
    """
    #  void QLabel::setTextFormat(Qt::TextFormat a0)
    self.uglySide.call(
        'ritual_ZN6QLabel13setTextFormatEN2Qt10TextFormatE', format.value,
    )

  @overload(Qt.Alignment)
  def setAlignment(self, alignment: Qt.Alignment) -> None:
    """
    Calls Qt's 'void QLabel::setAlignment(Qt::Alignment a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setAlignment

    Parameters
    ----------

    alignment : Qt.Alignment
      Passed on as its number.
    """
    #  void QLabel::setAlignment(Qt::Alignment a0)
    self.uglySide.call(
        'ritual_ZN6QLabel12setAlignmentE6QFlagsIN2Qt13AlignmentFlagEE',
        alignment.value,
    )

  @overload(bool)
  def setWordWrap(self, on: bool) -> None:
    """
    Calls Qt's 'void QLabel::setWordWrap(bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setWordWrap

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QLabel::setWordWrap(bool on)
    self.uglySide.call('ritual_ZN6QLabel11setWordWrapEb', on)

  @overload(int)
  def setIndent(self, indent: int) -> None:
    """
    Calls Qt's 'void QLabel::setIndent(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setIndent

    Parameters
    ----------

    indent : int
      Passed on as it is.
    """
    #  void QLabel::setIndent(int a0)
    self.uglySide.call('ritual_ZN6QLabel9setIndentEi', indent)

  @overload(int)
  def setMargin(self, margin: int) -> None:
    """
    Calls Qt's 'void QLabel::setMargin(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setMargin

    Parameters
    ----------

    margin : int
      Passed on as it is.
    """
    #  void QLabel::setMargin(int a0)
    self.uglySide.call('ritual_ZN6QLabel9setMarginEi', margin)

  @overload(bool)
  def setScaledContents(self, enable: bool) -> None:
    """
    Calls Qt's 'void QLabel::setScaledContents(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setScaledContents

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QLabel::setScaledContents(bool a0)
    self.uglySide.call('ritual_ZN6QLabel17setScaledContentsEb', enable)

  @overload(QWidget)
  @overload(NoneType)
  def setBuddy(self, buddy: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QLabel::setBuddy(QWidget *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setBuddy

    Parameters
    ----------

    buddy : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::setBuddy(QWidget *a0)
    self.uglySide.call(
        'ritual_ZN6QLabel8setBuddyEP7QWidget', self._addressOf(buddy),
    )

  @overload(bool)
  def setOpenExternalLinks(self, open: bool) -> None:
    """
    Calls Qt's 'void QLabel::setOpenExternalLinks(bool open)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setOpenExternalLinks

    Parameters
    ----------

    open : bool
      Passed on as it is.
    """
    #  void QLabel::setOpenExternalLinks(bool open)
    self.uglySide.call('ritual_ZN6QLabel20setOpenExternalLinksEb', open)

  @overload(Qt.TextInteractionFlags)
  def setTextInteractionFlags(self, flags: Qt.TextInteractionFlags) -> None:
    """
    Calls Qt's 'void QLabel::setTextInteractionFlags(Qt::TextInteractionFlags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlabel.html#setTextInteractionFlags

    Parameters
    ----------

    flags : Qt.TextInteractionFlags
      Passed on as its number.
    """
    #  void QLabel::setTextInteractionFlags(Qt::TextInteractionFlags flags)
    self.uglySide.call(
        'ritual_ZN6QLabel23setTextInteractionFlagsE6QFlagsIN2Qt19TextIntera'
        'ctionFlagEE',
        flags.value,
    )

  @overload(int, int)
  def setSelection(self, start: int, length: int) -> None:
    """
    Calls Qt's 'void QLabel::setSelection(int a0, int a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setSelection

    Parameters
    ----------

    start : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QLabel::setSelection(int a0, int a1)
    self.uglySide.call('ritual_ZN6QLabel12setSelectionEii', start, length)

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QLabel::setText(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLabel::setText(const QString &a0)
    self.uglySide.call('ritual_ZN6QLabel7setTextERK7QString', text)

  @overload(QPixmap)
  def setPixmap(self, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'void QLabel::setPixmap(const QPixmap &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setPixmap

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  void QLabel::setPixmap(const QPixmap &a0)
    self.uglySide.call(
        'ritual_ZN6QLabel9setPixmapERK7QPixmap', self._valueOf(pixmap),
    )

  @overload(QPicture)
  def setPicture(self, picture: QPicture) -> None:
    """
    Calls Qt's 'void QLabel::setPicture(const QPicture &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setPicture

    Parameters
    ----------

    picture : QPicture
      Passed on as a value: Qt reads the C++ QPicture, which stays Python's
      own.
    """
    #  void QLabel::setPicture(const QPicture &a0)
    self.uglySide.call(
        'ritual_ZN6QLabel10setPictureERK8QPicture', self._valueOf(picture),
    )

  @overload(QMovie)
  @overload(NoneType)
  def setMovie(self, movie: Optional[QMovie]) -> None:
    """
    Calls Qt's 'void QLabel::setMovie(QMovie *movie)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setMovie

    Parameters
    ----------

    movie : Optional[QMovie]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::setMovie(QMovie *movie)
    self.uglySide.call(
        'ritual_ZN6QLabel8setMovieEP6QMovie', self._addressOf(movie),
    )

  @overload(int)
  def setNum(self, num: int) -> None:
    """
    Calls Qt's 'void QLabel::setNum(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setNum

    Parameters
    ----------

    num : int
      Passed on as it is.
    """
    #  void QLabel::setNum(int a0)
    self.uglySide.call('ritual_ZN6QLabel6setNumEi', num)

  @overload(float)
  def setNum(self, num: float) -> None:
    """
    Calls Qt's 'void QLabel::setNum(double a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setNum

    Parameters
    ----------

    num : float
      Passed on as it is.
    """
    #  void QLabel::setNum(double a0)
    self.uglySide.call('ritual_ZN6QLabel6setNumEd', num)

  @staticmethod
  def _cuteLabelProviders() -> Tuple[Dict[int, Callable], Any, Any, Any]:
    """Gives what Python holds for the resource providers of Python it
    hands the labels, made once and kept by the module: the function of
    each by its key, the two functions of C the provider of C++ calls,
    'call' and 'drop', and the next key. Written by hand, for
    'setResourceProvider' and 'resourceProvider'.

    Qt calls 'call' with the key of a function, the address of the URL, which
    Python copies for the function, and the empty QVariant Qt gives as the
    resource, which 'call' fills with what the function gave, as
    'setResourceProvider' says. While an exception is kept, 'call' calls no
    function and makes no copy: removing one would raise it. Qt calls 'drop'
    with the key when it lets go of the last copy of the provider, and Python
    lets go of the function then."""
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import itertools
    state = globals().get('__label_resource_providers__', None)
    if state is not None:
      return state
    waiting = dict()

    def call(key: int, url: int, answer: int) -> None:
      """Asks a provider of Python for a resource, for Qt."""
      from ..QtCore import QUrl, QVariant
      try:
        if Rituals.hasKeptException():
          return
        #  QUrl::QUrl(const QUrl &copy)
        given = QUrl._cuteOwning(Rituals.callFrom(
            'QtCore', 'ritual_ZN4QUrlC1ERKS_', url))
        made = waiting[key](given)
        if made is None:
          return
        made = QVariant.fromValue(made)
        #  QVariant &QVariant::operator=(const QVariant &other)
        Rituals.callFrom(
            'QtCore', 'ritual_ZN8QVariantaSERKS_', answer,
            CuteMixin._valueOf(made))
      except BaseException as exception:
        Rituals.keepException(exception)

    def drop(key: int) -> None:
      """Lets go of a provider Qt lets go of."""
      waiting.pop(key, None)

    callShape = ctypes.CFUNCTYPE(
        None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
    dropShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
    state = (waiting, callShape(call), dropShape(drop), itertools.count(1))
    #  Of two threads asking at once, the second takes what the first made.
    return globals().setdefault('__label_resource_providers__', state)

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
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def __init__(
      self,
      parent: Optional[QWidget] = None,
      f: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Notes what was given, for Qt's 'QLabel::QLabel(QWidget *parent,
    Qt::WindowFlags f)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#QLabel

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    f : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QLabel::QLabel(QWidget *parent, Qt::WindowFlags f)
    self._noteCreation(QLabel, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN6QLabelC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE',
        self._addressOf(parent), f.value,
    ))

  @overload(str)
  @overload(str, QWidget)
  @overload(str, NoneType)
  @overload(str, QWidget, Qt.WindowFlags)
  @overload(str, NoneType, Qt.WindowFlags)
  def __init__(
      self,
      text: str,
      parent: Optional[QWidget] = None,
      f: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Notes what was given, for Qt's 'QLabel::QLabel(const QString &text,
    QWidget *parent, Qt::WindowFlags f)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#QLabel

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    f : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QLabel::QLabel(const QString &text, QWidget *parent, Qt::WindowFlags
    #      f)
    self._noteCreation(QLabel, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN6QLabelC1ERK7QStringP7QWidget6QFlagsIN2Qt10WindowTypeEE',
        text, self._addressOf(parent), f.value,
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QLabel::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#clear
    """
    #  void QLabel::clear()
    self.uglySide.call('ritual_ZN6QLabel5clearEv')

  @overload(str)
  def linkActivated(self, link: str) -> None:
    """
    Calls Qt's 'void QLabel::linkActivated(const QString &link)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#linkActivated

    Parameters
    ----------

    link : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLabel::linkActivated(const QString &link)
    self.uglySide.call('ritual_ZN6QLabel13linkActivatedERK7QString', link)

  @overload(str)
  def linkHovered(self, link: str) -> None:
    """
    Calls Qt's 'void QLabel::linkHovered(const QString &link)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#linkHovered

    Parameters
    ----------

    link : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLabel::linkHovered(const QString &link)
    self.uglySide.call('ritual_ZN6QLabel11linkHoveredERK7QString', link)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QLabel::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QLabel::event(QEvent *e)
    ritual = 'ritual_ZN6QLabel5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, ev: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QLabel::keyPressEvent(QKeyEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#keyPressEvent

    Parameters
    ----------

    ev : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::keyPressEvent(QKeyEvent *ev)
    ritual = 'ritual_ZN6QLabel13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel13keyPressEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, a0: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QLabel::paintEvent(QPaintEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#paintEvent

    Parameters
    ----------

    a0 : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::paintEvent(QPaintEvent *a0)
    ritual = 'ritual_ZN6QLabel10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QEvent)
  @overload(NoneType)
  def changeEvent(self, ev: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QLabel::changeEvent(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#changeEvent

    Parameters
    ----------

    ev : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::changeEvent(QEvent *a0)
    ritual = 'ritual_ZN6QLabel11changeEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel11changeEventEP6QEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, ev: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QLabel::mousePressEvent(QMouseEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#mousePressEvent

    Parameters
    ----------

    ev : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::mousePressEvent(QMouseEvent *ev)
    ritual = 'ritual_ZN6QLabel15mousePressEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel15mousePressEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, ev: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QLabel::mouseMoveEvent(QMouseEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#mouseMoveEvent

    Parameters
    ----------

    ev : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::mouseMoveEvent(QMouseEvent *ev)
    ritual = 'ritual_ZN6QLabel14mouseMoveEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel14mouseMoveEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, ev: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QLabel::mouseReleaseEvent(QMouseEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#mouseReleaseEvent

    Parameters
    ----------

    ev : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::mouseReleaseEvent(QMouseEvent *ev)
    ritual = 'ritual_ZN6QLabel17mouseReleaseEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel17mouseReleaseEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QContextMenuEvent)
  @overload(NoneType)
  def contextMenuEvent(self, ev: Optional[QContextMenuEvent]) -> None:
    """
    Calls Qt's 'void QLabel::contextMenuEvent(QContextMenuEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#contextMenuEvent

    Parameters
    ----------

    ev : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::contextMenuEvent(QContextMenuEvent *ev)
    ritual = 'ritual_ZN6QLabel16contextMenuEventEP17QContextMenuEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel16contextMenuEventEP17QContextMenuEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusInEvent(self, ev: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QLabel::focusInEvent(QFocusEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#focusInEvent

    Parameters
    ----------

    ev : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::focusInEvent(QFocusEvent *ev)
    ritual = 'ritual_ZN6QLabel12focusInEventEP11QFocusEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel12focusInEventEP11QFocusEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusOutEvent(self, ev: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QLabel::focusOutEvent(QFocusEvent *ev)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#focusOutEvent

    Parameters
    ----------

    ev : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLabel::focusOutEvent(QFocusEvent *ev)
    ritual = 'ritual_ZN6QLabel13focusOutEventEP11QFocusEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel13focusOutEventEP11QFocusEvent'
    self.uglySide.call(ritual, self._addressOf(ev))

  @overload(bool)
  def focusNextPrevChild(self, next: bool) -> bool:
    """
    Calls Qt's 'bool QLabel::focusNextPrevChild(bool next)'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#focusNextPrevChild

    Parameters
    ----------

    next : bool
      Passed on as it is.
    """
    #  bool QLabel::focusNextPrevChild(bool next)
    ritual = 'ritual_ZN6QLabel18focusNextPrevChildEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QLabel18focusNextPrevChildEb'
    return self.uglySide.call(ritual, next)

  def d_func(self) -> Optional[QLabelPrivate]:
    """
    Calls Qt's 'QLabelPrivate *QLabel::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#d_func

    Returns
    -------

    Optional[QLabelPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLabelPrivate *QLabel::d_func()
    address = self.uglySide.call('ritual_ZN6QLabel6d_funcEv')
    from . import QLabelPrivate
    return QLabelPrivate._cuteAt(address)

  def resourceProvider(self) -> Optional[Callable]:
    """
    Calls Qt's 'QTextDocument::ResourceProvider QLabel::resourceProvider()
    const': the function the label asks for a resource of its rich text
    it cannot load itself, as 'provider = label.resourceProvider()'.
    Written by hand; see '_cuteLabelProviders'.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#resourceProvider

    Returns
    -------

    Optional[Callable]
      The function of Python 'setResourceProvider' was given, itself; for
      one of C++, a function of Python calling it, which takes a QUrl and
      gives a QVariant, as 'QTextDocument.resourceProvider' gives one;
      None where there is none.
    """
    #  QTextDocument::ResourceProvider QLabel::resourceProvider() const
    address = self.uglySide.call('ritual_ZNK6QLabel16resourceProviderEv')
    dropRitual = 'ritual_drop_QLabel__QTextDocument_ResourceProvider'
    try:
      key = Rituals.callFrom(
          'QtWidgets', 'ritual_cute_label_resource_provider_key', address)
    except BaseException:
      Rituals.callFrom('QtWidgets', dropRitual, address)
      raise
    if key is None:
      #  Brought in here: ClassGenerator keeps a function written by
      #  hand, and not a line at the top of the file bringing in for it.
      from ..QtGui import QTextDocument
      #  Empty, or a provider of C++: QTextDocument reads the same type of
      #  Qt, and removes the copy or leaves it to what it gives.
      return QTextDocument._cuteTakeProvider(address)
    try:
      #  Held: the copy here holds it, as long as this call runs.
      return QLabel._cuteLabelProviders()[0][key]
    finally:
      Rituals.callFrom('QtWidgets', dropRitual, address)

  @overload(object)
  def setResourceProvider(self, provider: Optional[Callable]) -> None:
    """
    Calls Qt's 'void QLabel::setResourceProvider(const
    QTextDocument::ResourceProvider &provider)': hands the label the
    function it asks for a resource of its rich text it cannot load
    itself, as 'label.setResourceProvider(lambda url: ...)'. Written by
    hand; see '_cuteLabelProviders'.

    Qt calls the function with the URL of the resource, as an 'img' of
    the text names it, where the document of the text has none of that
    URL and 'loadResource' gives none. The function is called with
    Python's own copy of the URL, a QUrl, and gives the resource: a
    QVariant, or anything 'QVariant.fromValue' takes, as a QImage, a
    QPixmap, bytes for a QByteArray or a str for text; None for no
    resource, an empty QVariant. What it raises is kept by
    'Rituals.keepException' and raised where Python next comes back from
    Qt, and Qt gets no resource; while an exception is kept, the
    function is not called.

    The label keeps the function until it is handed another or is
    removed, and so does the document of its rich text; Python holds it
    exactly as long. As Qt says, the label does not own it: Python does.

    Qt's own words: https://doc.qt.io/qt-6/qlabel.html#setResourceProvider

    Parameters
    ----------

    provider : Optional[Callable]
      Called with a QUrl; gives the resource. None is passed on as an
      empty std::function: the label then asks the default provider of
      QTextDocument.

    Raises
    ------

    TypeException
      'provider' is neither None nor anything Python can call.

    TypeError
      'provider' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    #  void QLabel::setResourceProvider(const
    #      QTextDocument::ResourceProvider &provider)
    ritual = 'ritual_cute_label_set_resource_provider'
    if provider is None:
      self.uglySide.call(ritual, None, None, None)
      return
    if not callable(provider):
      raise TypeException('provider', provider, Callable)
    try:
      signature = inspect.signature(provider)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      signature = None
    if signature is not None:
      try:
        signature.bind(None)
      except TypeError as typeError:
        infoSpec = """Qt's 'QLabel::setResourceProvider' takes a function
        it calls with a QUrl, and %r cannot be called so: %s."""
        info = infoSpec % (provider, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    #  Asked before the function is held: asking runs a ritual, which
    #  raises 'RuntimeError' for a label Qt removed, or an exception
    #  kept, and Qt then takes nothing.
    address = self.uglySide.getAddress()
    waiting, call, drop, keys = QLabel._cuteLabelProviders()
    key = next(keys)
    waiting[key] = provider
    try:
      Rituals.callFrom(
          'QtWidgets', ritual, address,
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it. What
      #  else is raised is raised after Qt took the provider, as an
      #  exception kept, and Qt lets go of it by 'drop'.
      waiting.pop(key, None)
      raise


#  Qt's 'QHash<QLabel *, QString>', which 'QHash[QLabel, str]' gives. It is
#  completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    QLabel, str, 'text',
    keyCrossing='address',
    make='ritual_map_make_QHash_QLabel_ptr_QString',
    put='ritual_map_put_QHash_QLabel_ptr_QString',
    size='ritual_map_size_QHash_QLabel_ptr_QString',
    key='ritual_map_key_QHash_QLabel_ptr_QString',
    value='ritual_map_value_QHash_QLabel_ptr_QString',
    has='ritual_map_has_QHash_QLabel_ptr_QString',
    get='ritual_map_get_QHash_QLabel_ptr_QString',
    drop='ritual_map_drop_QHash_QLabel_ptr_QString',
)
