"""
QPicture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpicture.h, Qt 6.12.0. Changes made here are lost, save 'data_ptr',
#  '__doc__', written by hand on 2026-12-12, 'data', written by hand on
#  2026-12-14, and 'paintEngine', written by hand on 2026-12-15, and 'load',
#  'save', written by hand on 2026-12-15, and '__rlshift__', written by hand
#  on 2026-12-17, and 'load', 'setData', 'swap', 'detach', written by hand on
#  2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QPaintDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDataStream, QIODevice, QRect
  from . import QPaintEngine, QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QIODevice = WAIT['QIODevice']
  QPainter = WAIT['QPainter']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPicture(QPaintDevice):
  """
  The cute side of Qt's QPicture: a plain Python object standing in front of
  one C++ QPicture.

  It is built on the cute 'QPaintDevice', as Qt's QPicture is built on Qt's
  QPaintDevice, and has everything that class has.

  C++ hands a QPicture around as a copy, so every C++ QPicture behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPicture that has a ritual and that Python can call
  so far, 16 names in all: 'isNull', 'devType', 'size', 'data', 'setData',
  'play', 'load', 'save', 'boundingRect', 'setBoundingRect', 'swap',
  'detach', 'isDetached', '__rlshift__', 'paintEngine', 'metric'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPicture::~QPicture()': the destructor: Python removes its C++
    QPicture by it, and has no other use for it.
  - Qt's 'QPicture &QPicture::operator=(const QPicture &p)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QPicture &QPicture::operator=(QPicture &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QDataStream &operator>>(QDataStream &in, QPicture &p)': an operator
    between other classes, written inside this one.
  - Qt's 'DataPtr &QPicture::data_ptr()', which Qt marks internal: gives
    'QExplicitlySharedDataPointer<QPicturePrivate>', of Qt's private header
    'qpicture_p.h', outside Qt's public API, which cutienator binds alone;
    see 'data_ptr'.

  What has no ritual
  ------------------

  4 of the 29 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QPicture is created at the first use, not by 'QPicture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPicture back gives a copy the ritual made for
    Python, in a new cute QPicture.
  - Each name of Qt's QPicture that has no cute function yet, 'data_ptr',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  - A class of a program built on QPicture writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPicture'

  #  A C++ QPicture Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPicture'

  #  The functions Qt calls itself that QPicture is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setData': (
          ('_ZN8QPicture7setDataEPKcj',
           ('nothing', 'nothing', ''),
           (
               ('address', 'bytes', '1'),
               ('unsigned int', 'length', ''),
           )),
      ),
  }

  #  Qt's '~QPicture()'. Naming it makes this a value class: Python owns
  #  every C++ QPicture behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QPictureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QPicture::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#isNull
    """
    #  bool QPicture::isNull() const
    return self.uglySide.call('ritual_ZNK8QPicture6isNullEv')

  def devType(self) -> int:
    """
    Calls Qt's 'int QPicture::devType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#devType
    """
    #  int QPicture::devType() const
    ritual = 'ritual_ZNK8QPicture7devTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8QPicture7devTypeEv'
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'uint QPicture::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#size
    """
    #  uint QPicture::size() const
    return self.uglySide.call('ritual_ZNK8QPicture4sizeEv')

  def data(self) -> Optional[bytes]:
    """
    Calls Qt's 'const char *QPicture::data() const'.

    Written by hand on 2026-12-14 (the ledger's P49): the bytes of the
    picture, as many as 'size()' says. They are no text: read as one, up
    to the first zero byte and as UTF-8, they were cut short or refused.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#data

    Returns
    -------

    Optional[bytes]
      A copy of the bytes of the picture. None when Qt gave back none, as
      for a picture nothing was painted on.
    """
    #  const char *QPicture::data() const
    chars = self.uglySide.call('ritual_ZNK8QPicture4dataEv')
    return None if not chars else ctypes.string_at(chars,
        QPicture.size(self))

  def boundingRect(self) -> QRect:
    """
    Calls Qt's 'QRect QPicture::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#boundingRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPicture::boundingRect() const
    address = self.uglySide.call('ritual_ZNK8QPicture12boundingRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QPicture::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#isDetached
    """
    #  bool QPicture::isDetached() const
    return self.uglySide.call('ritual_ZNK8QPicture10isDetachedEv')

  def paintEngine(self) -> Optional[QPaintEngine]:
    """
    Calls Qt's 'QPaintEngine *QPicture::paintEngine() const'. Written by
    hand on 2026-12-15: the engine holds the picture.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#paintEngine

    Returns
    -------

    Optional[QPaintEngine]
      The cute object standing for what Qt gave back, which holds this one:
      Qt removes the engine with the picture. None when Qt gave back no
      object.
    """
    #  QPaintEngine *QPicture::paintEngine() const
    ritual = 'ritual_ZNK8QPicture11paintEngineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8QPicture11paintEngineEv'
    address = self.uglySide.call(ritual)
    from . import QPaintEngine
    return QPaintEngine._cuteOf(address, self)

  @overload(QPaintDevice.PaintDeviceMetric)
  def metric(self, m: QPaintDevice.PaintDeviceMetric) -> int:
    """
    Calls Qt's 'int QPicture::metric(PaintDeviceMetric m) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#metric

    Parameters
    ----------

    m : QPaintDevice.PaintDeviceMetric
      Passed on as its number.
    """
    #  int QPicture::metric(PaintDeviceMetric m) const
    ritual = 'ritual_ZNK8QPicture6metricEN12QPaintDevice17PaintDeviceMetricE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QPicture6metricEN12QPaintDevice17PaintDeviceMetri'
          'cE')
    return self.uglySide.call(ritual, m.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bytes)
  def setData(self, data: bytes) -> None:
    """
    Calls Qt's 'void QPicture::setData(const char *data, uint size)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#setData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this picture. C++ takes no data then, or ends
      the program at the painter's next line.
    """
    #  void QPicture::setData(const char *data, uint size)
    self._refusePainted('setData')
    ritual = 'ritual_ZN8QPicture7setDataEPKcj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8QPicture7setDataEPKcj'
    self.uglySide.call(ritual, data, len(data))

  @overload(QRect)
  def setBoundingRect(self, r: QRect) -> None:
    """
    Calls Qt's 'void QPicture::setBoundingRect(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#setBoundingRect

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QPicture::setBoundingRect(const QRect &r)
    self.uglySide.call(
        'ritual_ZN8QPicture15setBoundingRectERK5QRect', self._valueOf(r),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPicture:
    """
    Gives a new QPicture made by Qt's copy constructor: a C++ QPicture of its
    own, which Python owns, holding what this one holds.
    """
    return QPicture(self)

  def __deepcopy__(self, memo: dict) -> QPicture:
    """As '__copy__': C++ copies a QPicture whole."""
    return QPicture(self)

  @overload(QDataStream)
  def __rlshift__(self, in_: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &in, const QPicture &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#operator<<

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &in, const QPicture &p)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK8QPicture',
        self._addressOf(in_), self._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, formatVersion: int = -1) -> None:
    """
    Notes what was given, for Qt's 'QPicture::QPicture(int formatVersion)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#QPicture

    Parameters
    ----------

    formatVersion : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QPicture::QPicture(int formatVersion)
    self._noteCreation(QPicture, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPictureC1Ei', formatVersion,
    ))

  @overload(THIS)
  def __init__(self, a0: QPicture) -> None:
    """
    Calls Qt's 'QPicture::QPicture(const QPicture &a0)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#QPicture

    Parameters
    ----------

    a0 : QPicture
      Passed on as a value: Qt reads the C++ QPicture, which stays Python's
      own.
    """
    #  QPicture::QPicture(const QPicture &a0)
    self._noteCreation(QPicture, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPictureC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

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

  @overload(QPainter)
  @overload(NoneType)
  def play(self, p: Optional[QPainter]) -> bool:
    """
    Calls Qt's 'bool QPicture::play(QPainter *p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#play

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPicture::play(QPainter *p)
    return self.uglySide.call(
        'ritual_ZN8QPicture4playEP8QPainter', self._addressOf(p),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def load(self, dev: Optional[QIODevice]) -> bool:
    """
    Calls Qt's 'bool QPicture::load(QIODevice *dev)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#load

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this picture. C++ loads nothing then, or ends
      the program at the painter's next line.
    """
    #  bool QPicture::load(QIODevice *dev)
    self._refusePainted('load')
    return self.uglySide.call(
        'ritual_ZN8QPicture4loadEP9QIODevice', self._lentAddressOf(dev),
    )

  @overload(str)
  def load(self, fileName: str) -> bool:
    """
    Calls Qt's 'bool QPicture::load(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#load

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this picture. C++ loads nothing then, or ends
      the program at the painter's next line.
    """
    #  bool QPicture::load(const QString &fileName)
    self._refusePainted('load')
    return self.uglySide.call('ritual_ZN8QPicture4loadERK7QString', fileName)

  @overload(QIODevice)
  @overload(NoneType)
  def save(self, dev: Optional[QIODevice]) -> bool:
    """
    Calls Qt's 'bool QPicture::save(QIODevice *dev)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#save

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt writes into for
      the call alone: it stays Python's own. None is passed on as no object.
    """
    #  bool QPicture::save(QIODevice *dev)
    return self.uglySide.call(
        'ritual_ZN8QPicture4saveEP9QIODevice', self._lentAddressOf(dev),
    )

  @overload(str)
  def save(self, fileName: str) -> bool:
    """
    Calls Qt's 'bool QPicture::save(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#save

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QPicture::save(const QString &fileName)
    return self.uglySide.call('ritual_ZN8QPicture4saveERK7QString', fileName)

  @overload(THIS)
  def swap(self, other: QPicture) -> None:
    """
    Calls Qt's 'void QPicture::swap(QPicture &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#swap

    Parameters
    ----------

    other : QPicture
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Raises
    ------

    RuntimeError
      A QPainter is at work on one of the two. C++ ends the program at the
      painter's next line once the other one is gone.
    """
    #  void QPicture::swap(QPicture &other)
    self._refusePainted('swap')
    other._refusePainted('swap')
    self.uglySide.call('ritual_ZN8QPicture4swapERS_', self._valueOf(other))

  def detach(self) -> None:
    """
    Calls Qt's 'void QPicture::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qpicture.html#detach

    Raises
    ------

    RuntimeError
      A QPainter is at work on this picture, which shares what is recorded
      with a copy made meanwhile. The painter would go on in that of the
      copy, and C++ ends the program at its next line once the copy is gone.
    """
    #  void QPicture::detach()
    if not QPicture.isDetached(self):
      self._refusePainted('detach')
    self.uglySide.call('ritual_ZN8QPicture6detachEv')

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    Qt's 'DataPtr &QPicture::data_ptr()': Qt marks it internal; it gives the
    picture's own 'QExplicitlySharedDataPointer<QPicturePrivate>', the inside
    of the class. QPicturePrivate is declared in Qt's private header
    'qpicture_p.h' alone, outside Qt's public API, which cutienator binds
    alone since 2026-12-08, so no cute class stands for it. What C++ reads it
    for, Python has by Qt's public functions: 'isDetached()' and 'detach()'
    tell of and end the sharing of the data, and 'data()' and 'size()' give
    what it holds. So it stays a stub, as the ledger's ruling (b) on Qt's
    pointers to their own data has it. The road: the address of the data
    given as a number, which tells whether two pictures share their data, as
    QUrl.data_ptr gives it since 2026-12-12, read by a hand ritual calling
    Qt's public 'data()' of the QExplicitlySharedDataPointer; or a cute class
    of QPicturePrivate, which needs an exception for Qt's private header
    'qpicture_p.h', as the one Signal/Slot has.
    """
    raise NotImplementedError(
        "'QPicture.data_ptr' has no cute function. Qt's 'DataPtr "
        "&QPicture::data_ptr()', which Qt marks internal: gives the "
        "picture's own 'QExplicitlySharedDataPointer<QPicturePrivate>', the "
        "inside of the class. QPicturePrivate is declared in Qt's private "
        "header 'qpicture_p.h' alone, outside Qt's public API, which "
        "cutienator binds alone since 2026-12-08, so no cute class stands "
        "for it. What C++ reads it for, Python has by Qt's public "
        "functions: 'isDetached()' and 'detach()' tell of and end the "
        "sharing of the data, and 'data()' and 'size()' give what it holds. "
        "So it stays a stub, as the ledger's ruling (b) on Qt's pointers to "
        "their own data has it. The road: the address of the data given as "
        "a number, which tells whether two pictures share their data, as "
        "QUrl.data_ptr gives it since 2026-12-12, read by a hand ritual "
        "calling Qt's public 'data()' of the QExplicitlySharedDataPointer; "
        "or a cute class of QPicturePrivate, which needs an exception for "
        "Qt's private header 'qpicture_p.h', as the one Signal/Slot has.")
