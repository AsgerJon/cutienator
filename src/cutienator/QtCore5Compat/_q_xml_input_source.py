"""
QXmlInputSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost, save
#  '__copy__', '__deepcopy__', '__init__', written by hand on 2026-12-13 (the
#  last again on 2026-12-15), and 'EndOfData', 'EndOfDocument', written by
#  hand on 2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QChar, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXmlInputSource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlInputSource: a plain Python object standing in
  front of one C++ QXmlInputSource.

  C++ hands a QXmlInputSource around as a copy, so every C++ QXmlInputSource
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QXmlInputSource that has a ritual and that Python
  can call so far, 6 names in all: 'setData', 'fetchData', 'data', 'next',
  'reset', 'fromRawData'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlInputSource::~QXmlInputSource()': the destructor: Python
    removes its C++ QXmlInputSource by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QXmlInputSource is created by 'QXmlInputSource(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXmlInputSource back gives a copy the ritual made for
    Python, in a new cute QXmlInputSource.
  - A QXmlInputSource cannot be copied: 'copy.copy(x)', 'copy.deepcopy(x)'
    and 'QXmlInputSource(x)' raise 'TypeError'. Qt writes no copy
    constructor for it, and the one C++ writes itself ends the program; see
    '__copy__'. Written by hand.
  """

  #  What 'next' gives where the data end for now, and where the document
  #  does: 'static const char16_t EndOfData' and 'EndOfDocument'.
  EndOfData = '\ufffe'
  EndOfDocument = '\uffff'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlInputSource'

  #  A C++ QXmlInputSource Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QXmlInputSource'

  #  The functions Qt calls itself that QXmlInputSource is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setData': (
          ('_ZN15QXmlInputSource7setDataERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
          ('_ZN15QXmlInputSource7setDataERK10QByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'fetchData': (
          ('_ZN15QXmlInputSource9fetchDataEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'data': (
          ('_ZNK15QXmlInputSource4dataEv',
           ('address', 'text', ''),
           ()),
      ),
      'next': (
          ('_ZN15QXmlInputSource4nextEv',
           ('address', 'value', 'QtCore:QChar'),
           ()),
      ),
      'reset': (
          ('_ZN15QXmlInputSource5resetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'fromRawData': (
          ('_ZN15QXmlInputSource11fromRawDataERK10QByteArrayb',
           ('address', 'text', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Qt's '~QXmlInputSource()'. Naming it makes this a value class: Python
  #  owns every C++ QXmlInputSource behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QXmlInputSourceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def data(self) -> str:
    """
    Calls Qt's 'QString QXmlInputSource::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlinputsource.html#data

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QXmlInputSource::data() const
    ritual = 'ritual_ZNK15QXmlInputSource4dataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QXmlInputSource4dataEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setData(self, dat: str) -> None:
    """
    Calls Qt's 'void QXmlInputSource::setData(const QString &dat)'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlinputsource.html#setData

    Parameters
    ----------

    dat : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlInputSource::setData(const QString &dat)
    ritual = 'ritual_ZN15QXmlInputSource7setDataERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QXmlInputSource7setDataERK7QString'
    self.uglySide.call(ritual, dat)

  @overload(QByteArray)
  def setData(self, dat: QByteArray) -> None:
    """
    Calls Qt's 'void QXmlInputSource::setData(const QByteArray &dat)'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlinputsource.html#setData

    Parameters
    ----------

    dat : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QXmlInputSource::setData(const QByteArray &dat)
    ritual = 'ritual_ZN15QXmlInputSource7setDataERK10QByteArray'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QXmlInputSource7setDataERK10QByteArray'
    self.uglySide.call(ritual, self._valueOf(dat))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Never:
    """
    Refuses to copy a QXmlInputSource. Written by hand on 2026-12-13 (the
    ledger's P83). Qt writes no copy constructor for the class, so C++
    writes one itself, which copies only the address of the data the
    QXmlInputSource holds. The copy and the original would then both remove
    that one piece of data as they go, and the program ends with 'free():
    double free'. A program of C++ alone ends the same way, so the fault is
    Qt's own, and Python does not go there.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """A QXmlInputSource cannot be copied. Qt writes no copy
    constructor for it, and the one C++ writes itself copies only the
    address of its data, which the copy and the original would both
    remove as they go: that ends the program. Make a new QXmlInputSource
    of the same device, or hand it the same text with 'setData'."""
    raise TypeError(' '.join(infoSpec.split()))

  def __deepcopy__(self, memo: dict) -> Never:
    """As '__copy__': a QXmlInputSource cannot be copied, and
    'TypeError' says so."""
    return self.__copy__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QXmlInputSource::QXmlInputSource()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlinputsource.html#QXmlInputSource
    """
    #  QXmlInputSource::QXmlInputSource()
    self._noteCreation(QXmlInputSource, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN15QXmlInputSourceC1Ev',
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def __init__(self, dev: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'QXmlInputSource::QXmlInputSource(QIODevice *dev)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlinputsource.html#QXmlInputSource

    Parameters
    ----------

    dev : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt goes on using: it
      stays Python's own, and the QXmlInputSource holds it for as long as it
      lives. None is passed on as no object.
    """
    #  QXmlInputSource::QXmlInputSource(QIODevice *dev)
    self._noteCreation(QXmlInputSource, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN15QXmlInputSourceC1EP9QIODevice',
        self._lentAddressOf(dev),
    ))
    self._getUglySide()
    self._holdDevice(dev)

  @overload(THIS)
  def __init__(self, other: QXmlInputSource) -> None:
    """
    Refuses 'QXmlInputSource(other)', the copy of a QXmlInputSource, as
    '__copy__' does and for its reason: the constructor C++ writes itself,
    'QXmlInputSource::QXmlInputSource(const QXmlInputSource &other)', which
    Qt does not write, ends the program when both objects go. Written by
    hand on 2026-12-13 (the ledger's P83); nothing reaches C++.

    Parameters
    ----------

    other : QXmlInputSource
      Not read.

    Raises
    ------

    TypeError
      Always.
    """
    other.__copy__()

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

  def fetchData(self) -> None:
    """
    Calls Qt's 'void QXmlInputSource::fetchData()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlinputsource.html#fetchData
    """
    #  void QXmlInputSource::fetchData()
    ritual = 'ritual_ZN15QXmlInputSource9fetchDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QXmlInputSource9fetchDataEv'
    self.uglySide.call(ritual)

  def next(self) -> QChar:
    """
    Calls Qt's 'QChar QXmlInputSource::next()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlinputsource.html#next

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QXmlInputSource::next()
    ritual = 'ritual_ZN15QXmlInputSource4nextEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QXmlInputSource4nextEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QChar
    return QChar._cuteOwning(address)

  def reset(self) -> None:
    """
    Calls Qt's 'void QXmlInputSource::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlinputsource.html#reset
    """
    #  void QXmlInputSource::reset()
    ritual = 'ritual_ZN15QXmlInputSource5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QXmlInputSource5resetEv'
    self.uglySide.call(ritual)

  @overload(QByteArray)
  @overload(QByteArray, bool)
  def fromRawData(self, data: QByteArray, beginning: bool = False) -> str:
    """
    Calls Qt's 'QString QXmlInputSource::fromRawData(const QByteArray &data,
    bool beginning)'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlinputsource.html#fromRawData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    beginning : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QXmlInputSource::fromRawData(const QByteArray &data, bool
    #      beginning)
    ritual = 'ritual_ZN15QXmlInputSource11fromRawDataERK10QByteArrayb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QXmlInputSource11fromRawDataERK10QByteArrayb'
    return self.uglySide.call(ritual, self._valueOf(data), beginning)
