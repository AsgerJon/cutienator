"""
QWebEngineHistory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebenginehistory.h, Qt 6.12.0. Changes made here are
#  lost, save '__removed_with__', written by hand on 2026-12-17, and
#  'goToItem', written by hand on 2026-12-20, and '__rlshift__',
#  '__rrshift__', '_findFault', '_findFaultIn', '__doc__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QMetaObject
  from . import QWebEngineHistoryItem, QWebEngineHistoryModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QWebEngineHistoryItem = WAIT['QWebEngineHistoryItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineHistory(QObject):
  """
  The cute side of Qt's QWebEngineHistory: a plain Python object standing in
  front of one C++ QWebEngineHistory.

  It is built on the cute 'QObject', as Qt's QWebEngineHistory is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebEngineHistory that has a ritual and that Python
  can call so far, 22 names in all: 'metaObject', 'tr', 'clear', 'items',
  'backItems', 'forwardItems', 'canGoBack', 'canGoForward', 'back',
  'forward', 'goToItem', 'backItem', 'currentItem', 'forwardItem', 'itemAt',
  'currentItemIndex', 'count', 'itemsModel', 'backItemsModel',
  'forwardItemsModel', '__rlshift__', '__rrshift__'. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebEngineHistory::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWebEngineHistory::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  9 of the 33 functions Qt declares: 7 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWebEngineHistory is created by 'QWebEngineHistory(...)' at once,
    as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebEngineHistory.
  - Qt tells when it has removed the C++ QWebEngineHistory. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QWebEngineHistory::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#tr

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
    #  QString QWebEngineHistory::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN17QWebEngineHistory2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineHistory'

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater' is
  #  refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its page or its view'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWebEngineHistory::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebEngineHistory::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def items(self) -> QList[QWebEngineHistoryItem]:
    """
    Calls Qt's 'QList<QWebEngineHistoryItem> QWebEngineHistory::items()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#items

    Returns
    -------

    QList[QWebEngineHistoryItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEngineHistoryItem> QWebEngineHistory::items() const
    address = self.uglySide.call('ritual_ZNK17QWebEngineHistory5itemsEv')
    from . import QWebEngineHistoryItem
    return QList[QWebEngineHistoryItem]._cuteOwning(address)

  @overload(int)
  def backItems(self, maxItems: int) -> QList[QWebEngineHistoryItem]:
    """
    Calls Qt's 'QList<QWebEngineHistoryItem> QWebEngineHistory::backItems(int
    maxItems) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#backItems

    Parameters
    ----------

    maxItems : int
      Passed on as it is.

    Returns
    -------

    QList[QWebEngineHistoryItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEngineHistoryItem> QWebEngineHistory::backItems(int
    #      maxItems) const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory9backItemsEi', maxItems,
    )
    from . import QWebEngineHistoryItem
    return QList[QWebEngineHistoryItem]._cuteOwning(address)

  @overload(int)
  def forwardItems(self, maxItems: int) -> QList[QWebEngineHistoryItem]:
    """
    Calls Qt's 'QList<QWebEngineHistoryItem>
    QWebEngineHistory::forwardItems(int maxItems) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistory.html#forwardItems

    Parameters
    ----------

    maxItems : int
      Passed on as it is.

    Returns
    -------

    QList[QWebEngineHistoryItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEngineHistoryItem> QWebEngineHistory::forwardItems(int
    #      maxItems) const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory12forwardItemsEi', maxItems,
    )
    from . import QWebEngineHistoryItem
    return QList[QWebEngineHistoryItem]._cuteOwning(address)

  def canGoBack(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineHistory::canGoBack() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#canGoBack
    """
    #  bool QWebEngineHistory::canGoBack() const
    return self.uglySide.call('ritual_ZNK17QWebEngineHistory9canGoBackEv')

  def canGoForward(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineHistory::canGoForward() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistory.html#canGoForward
    """
    #  bool QWebEngineHistory::canGoForward() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory12canGoForwardEv',
    )

  def backItem(self) -> QWebEngineHistoryItem:
    """
    Calls Qt's 'QWebEngineHistoryItem QWebEngineHistory::backItem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#backItem

    Returns
    -------

    QWebEngineHistoryItem
      A new cute QWebEngineHistoryItem around the copy Qt gave back. Python
      owns it.
    """
    #  QWebEngineHistoryItem QWebEngineHistory::backItem() const
    address = self.uglySide.call('ritual_ZNK17QWebEngineHistory8backItemEv')
    from . import QWebEngineHistoryItem
    return QWebEngineHistoryItem._cuteOwning(address)

  def currentItem(self) -> QWebEngineHistoryItem:
    """
    Calls Qt's 'QWebEngineHistoryItem QWebEngineHistory::currentItem()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#currentItem

    Returns
    -------

    QWebEngineHistoryItem
      A new cute QWebEngineHistoryItem around the copy Qt gave back. Python
      owns it.
    """
    #  QWebEngineHistoryItem QWebEngineHistory::currentItem() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory11currentItemEv',
    )
    from . import QWebEngineHistoryItem
    return QWebEngineHistoryItem._cuteOwning(address)

  def forwardItem(self) -> QWebEngineHistoryItem:
    """
    Calls Qt's 'QWebEngineHistoryItem QWebEngineHistory::forwardItem()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#forwardItem

    Returns
    -------

    QWebEngineHistoryItem
      A new cute QWebEngineHistoryItem around the copy Qt gave back. Python
      owns it.
    """
    #  QWebEngineHistoryItem QWebEngineHistory::forwardItem() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory11forwardItemEv',
    )
    from . import QWebEngineHistoryItem
    return QWebEngineHistoryItem._cuteOwning(address)

  @overload(int)
  def itemAt(self, i: int) -> QWebEngineHistoryItem:
    """
    Calls Qt's 'QWebEngineHistoryItem QWebEngineHistory::itemAt(int i)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#itemAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QWebEngineHistoryItem
      A new cute QWebEngineHistoryItem around the copy Qt gave back. Python
      owns it.
    """
    #  QWebEngineHistoryItem QWebEngineHistory::itemAt(int i) const
    address = self.uglySide.call('ritual_ZNK17QWebEngineHistory6itemAtEi', i)
    from . import QWebEngineHistoryItem
    return QWebEngineHistoryItem._cuteOwning(address)

  def currentItemIndex(self) -> int:
    """
    Calls Qt's 'int QWebEngineHistory::currentItemIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistory.html#currentItemIndex
    """
    #  int QWebEngineHistory::currentItemIndex() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory16currentItemIndexEv',
    )

  def count(self) -> int:
    """
    Calls Qt's 'int QWebEngineHistory::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#count
    """
    #  int QWebEngineHistory::count() const
    return self.uglySide.call('ritual_ZNK17QWebEngineHistory5countEv')

  def itemsModel(self) -> Optional[QWebEngineHistoryModel]:
    """
    Calls Qt's 'QWebEngineHistoryModel *QWebEngineHistory::itemsModel()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#itemsModel

    Returns
    -------

    Optional[QWebEngineHistoryModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineHistoryModel *QWebEngineHistory::itemsModel() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory10itemsModelEv',
    )
    from . import QWebEngineHistoryModel
    return QWebEngineHistoryModel._cuteAt(address)

  def backItemsModel(self) -> Optional[QWebEngineHistoryModel]:
    """
    Calls Qt's 'QWebEngineHistoryModel *QWebEngineHistory::backItemsModel()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistory.html#backItemsModel

    Returns
    -------

    Optional[QWebEngineHistoryModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineHistoryModel *QWebEngineHistory::backItemsModel() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory14backItemsModelEv',
    )
    from . import QWebEngineHistoryModel
    return QWebEngineHistoryModel._cuteAt(address)

  def forwardItemsModel(self) -> Optional[QWebEngineHistoryModel]:
    """
    Calls Qt's 'QWebEngineHistoryModel
    *QWebEngineHistory::forwardItemsModel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistory.html#forwardItemsModel

    Returns
    -------

    Optional[QWebEngineHistoryModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineHistoryModel *QWebEngineHistory::forwardItemsModel() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineHistory17forwardItemsModelEv',
    )
    from . import QWebEngineHistoryModel
    return QWebEngineHistoryModel._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> QDataStream:
    """
    Saves the history into a stream, 'stream << page.history()', by Qt's
    'QDataStream &operator<<(QDataStream &stream, const QWebEngineHistory
    &history)'. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistory.html#operator-lt-lt

    Parameters
    ----------

    stream : QDataStream
      The stream Qt writes to.

    Returns
    -------

    QDataStream
      The stream.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QWebEngineHistory &a1)
    Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZlsR11QDataStreamRK17QWebEngineHistory',
        CuteMixin._lentAddressOf(stream), self.uglySide.getAddress(),
    )
    return stream

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDataStream)
  def __rrshift__(self, stream: QDataStream) -> QDataStream:
    """
    Loads a saved history from a stream in the place of this one, 'stream >>
    page.history()', by Qt's 'QDataStream &operator>>(QDataStream &stream,
    QWebEngineHistory &history)'. The page then shows the page that was the
    current one. Written by hand.

    Where the stream holds no saved history, this one stays as it is, and the
    'status' of the stream says so, as for every other value: ReadPastEnd, or
    ReadCorruptData.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginehistory.html#operator-gt-gt

    Parameters
    ----------

    stream : QDataStream
      The stream Qt reads from.

    Returns
    -------

    QDataStream
      The stream.
    """
    address = self.uglySide.getAddress()
    fault = self._findFault(stream)
    if fault is not None:
      stream.setStatus(fault)
      return stream
    #  QDataStream &operator>>(QDataStream &a0, QWebEngineHistory &a1)
    Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZrsR11QDataStreamR17QWebEngineHistory',
        CuteMixin._lentAddressOf(stream), address,
    )
    return stream

  @overload.fallback
  def __rrshift__(self, *args: object) -> object:
    """As '__rlshift__' of anything but a QDataStream."""
    return NotImplemented

  @staticmethod
  def _findFault(stream: QDataStream) -> Optional[QDataStream.Status]:
    """
    Looks at what a stream holds next, without reading it, and gives the
    status of a stream that holds no saved history, or None where Qt can read
    on. Written by hand.

    Of more bytes than are looked at first, more are asked for until the
    history is whole or the stream has no more; see '_findFaultIn'.
    """
    from ..QtCore import QIODevice
    from ..QtCore import QDataStream
    device = stream.device()
    if device is None:
      #  Qt reads a 0 for the version then, and tells itself.
      return None
    order = 'big'
    if stream.byteOrder() == QDataStream.ByteOrder.LittleEndian:
      order = 'little'
    size = 1 << 16
    while True:
      held = bytes(QIODevice.peek(device, size))
      fault = QWebEngineHistory._findFaultIn(held, order)
      if fault != QDataStream.Status.ReadPastEnd or len(held) < size:
        return fault
      size *= 4

  @staticmethod
  def _findFaultIn(held: bytes, order: str) -> Optional[QDataStream.Status]:
    """
    Looks through the bytes of a saved history as Qt reads them, and gives
    what '_findFault' does. Written by hand, after
    'deserializeNavigationHistory' in Qt's 'web_contents_adapter.cpp'.

    A saved history begins with three numbers of 32 bits: its version, how
    many pages it has, and which of them is the current one, or -1. Qt looks
    at the version alone: it makes room for as many pages as the second says,
    and takes the page the third says. Of each page it hands on the policy of
    the referrer, and the state, which Chromium wrote. A count below 0, a
    place that is none of the pages, a policy that is none, and a state of
    nothing each end the program.

    Parameters
    ----------

    held : bytes
      What the stream holds, or the beginning of it.

    order : str
      The order of the bytes of a number, 'big' or 'little'.
    """
    from ..QtCore import QDataStream
    pastEnd = QDataStream.Status.ReadPastEnd
    corrupt = QDataStream.Status.ReadCorruptData
    at = 0

    def take(size: int) -> bytes:
      """Gives the next bytes, fewer where there are no more."""
      nonlocal at
      at += size
      return held[at - size:at]

    def number(signed: bool = True) -> int:
      """Gives the next number of 32 bits."""
      return int.from_bytes(take(4), order, signed=signed)

    def text() -> bytes:
      """Gives the bytes of the next text, whose length is before it, or
      2 ** 32 - 1 for a text of nothing."""
      size = number(False)
      return b'' if size == 0xffffffff else take(size)

    if len(held) < 12:
      return pastEnd
    version, count, current = number(), number(), number()
    if version not in (3, 4):
      #  Qt reads no further then, and tells itself.
      return None
    if count < 0 or not (current == -1 or 0 <= current < count):
      return corrupt
    for _ in range(count):
      text()  #  The address.
      text()  #  The title.
      state = text()
      take(5)  #  The transition, and whether there is data of a 'post'.
      text()  #  The referrer.
      policy = number()
      text()  #  The address asked for first.
      take(13)  #  A user agent of its own or not, the time, the status.
      if version == 4:
        text()  #  The address of the icon.
      if at > len(held):
        return pastEnd
      #  'content::Referrer' has the policies 0 to 8.
      if not 0 <= policy <= 8:
        return corrupt
      #  The state: its length, its version, and since version 26 a text with
      #  its length before it, each a number of 32 bits, the low byte first.
      #  Chromium reads that text without a look whether there is any.
      if len(state) >= 12 and not any(state[8:12]) and int.from_bytes(
          state[4:8], 'little', signed=True) >= 26:
        return corrupt
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'void QWebEngineHistory::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#clear
    """
    #  void QWebEngineHistory::clear()
    self.uglySide.call('ritual_ZN17QWebEngineHistory5clearEv')

  def back(self) -> None:
    """
    Calls Qt's 'void QWebEngineHistory::back()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#back
    """
    #  void QWebEngineHistory::back()
    self.uglySide.call('ritual_ZN17QWebEngineHistory4backEv')

  def forward(self) -> None:
    """
    Calls Qt's 'void QWebEngineHistory::forward()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#forward
    """
    #  void QWebEngineHistory::forward()
    self.uglySide.call('ritual_ZN17QWebEngineHistory7forwardEv')

  @overload(QWebEngineHistoryItem)
  def goToItem(self, item: QWebEngineHistoryItem) -> None:
    """
    Calls Qt's 'void QWebEngineHistory::goToItem(const QWebEngineHistoryItem
    &item)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginehistory.html#goToItem

    Parameters
    ----------

    item : QWebEngineHistoryItem
      Passed on as a value: Qt reads the C++ QWebEngineHistoryItem, which
      stays Python's own. Valid: one of this history, of an entry it has.
      Whether an item is of another page is not checked: Qt gives no way
      to see whose it is.

    Raises
    ------

    ValueError
      'item' is not valid. Written by hand on 2026-12-20: Qt hands
      Chromium the place of the item's entry unchecked, and Chromium ends
      the program for a place its history does not have, as that of
      'backItem()' on a page with nothing before.
    """
    #  void QWebEngineHistory::goToItem(const QWebEngineHistoryItem &item)
    if not item.isValid():
      infoSpec = """Qt's 'QWebEngineHistory::goToItem' was given an item
      that is not valid: one of no entry of its history (as 'backItem()'
      with nothing before), or of one gone since (as after 'clear()')."""
      raise ValueError(' '.join(infoSpec.split()))
    self.uglySide.call(
        'ritual_ZN17QWebEngineHistory8goToItemERK21QWebEngineHistoryItem',
        self._valueOf(item),
    )
