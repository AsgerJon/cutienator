"""
QtPrivate::XmlStringRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
#  are lost, save '__iter__', '__reversed__', 'crbegin', 'crend', 'rbegin',
#  'rend', written by hand on 2026-12-05 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
#
#  Qt means QtPrivate::XmlStringRef to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Never, Optional

  from . import QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class XmlStringRef(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::XmlStringRef: a plain Python object
  standing in front of one C++ QtPrivate::XmlStringRef.

  C++ hands a QtPrivate::XmlStringRef around as a copy, so every C++
  QtPrivate::XmlStringRef behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::XmlStringRef that has a ritual and that
  Python can call so far, 20 names in all: 'clear', 'view', 'isEmpty',
  'isNull', 'toString', 'sliced', 'data', 'size', 'empty', 'begin', 'end',
  'cbegin', 'cend', '__eq__', '__ne__', '__le__', '__ge__', '__lt__',
  '__gt__', 'verify'. It can be made from Python, in 4 ways; see '__init__'.
  The data members of Qt's QtPrivate::XmlStringRef that Python can read are
  attributes, 3 in all: 'm_string', 'm_pos', 'm_size'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlString QtPrivate::XmlStringRef::operator QXmlString() const':
    an operator Python has no name for.
  - Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::rbegin() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::rend() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::crbegin() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::crend() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
  - Qt's 'bool operator==(QStringView lhs, const XmlStringRef &rhs)': takes
    in Python what 'bool operator==(const XmlStringRef &lhs, QStringView
    rhs)' takes.
  - Qt's 'bool operator!=(QStringView lhs, const XmlStringRef &rhs)': takes
    in Python what 'bool operator!=(const XmlStringRef &lhs, QStringView
    rhs)' takes.
  - Qt's 'bool operator>=(const XmlStringRef &lhs, QStringView rhs)': takes
    in Python what 'bool operator<=(QStringView lhs, const XmlStringRef
    &rhs)' takes.
  - Qt's 'bool operator>=(QStringView lhs, const XmlStringRef &rhs)': takes
    in Python what 'bool operator<=(const XmlStringRef &lhs, QStringView
    rhs)' takes.
  - Qt's 'bool operator>(const XmlStringRef &lhs, QStringView rhs)': takes in
    Python what 'bool operator<(QStringView lhs, const XmlStringRef &rhs)'
    takes.
  - Qt's 'bool operator>(QStringView lhs, const XmlStringRef &rhs)': takes in
    Python what 'bool operator<(const XmlStringRef &lhs, QStringView rhs)'
    takes.
  - Qt's 'QtPrivate::XmlStringRef::~XmlStringRef()': the destructor: Python
    removes its C++ QtPrivate::XmlStringRef by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QtPrivate::XmlStringRef is created at the first use, not by
    'QtPrivate::XmlStringRef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::XmlStringRef back gives a copy the ritual
    made for Python, in a new cute QtPrivate::XmlStringRef.
  - Each name of Qt's QtPrivate::XmlStringRef that has no cute function yet,
    'crbegin', 'crend', 'rbegin', 'rend', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::XmlStringRef'

  #  What C++ makes a QtPrivate::XmlStringRef of, unasked, where a
  #  QtPrivate::XmlStringRef is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QtPrivate::XmlStringRef is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QString',)

  #  Qt's '~QtPrivate::XmlStringRef()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::XmlStringRef behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate12XmlStringRefD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::XmlStringRef, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_string = Field()
  m_pos = Field()
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_string.GET
  def _getM_string(self) -> Optional[QString]:
    """
    Reads Qt's data member 'const QString *
    QtPrivate::XmlStringRef::m_string'.
    """
    #  reads the data member const QString *
    #      QtPrivate::XmlStringRef::m_string
    address = self.uglySide.call(
        'ritual_get_9QtPrivate12XmlStringRef8m_string',
    )
    from . import QString
    return QString._cuteAt(address)

  @m_pos.GET
  def _getM_pos(self) -> int:
    """
    Reads Qt's data member 'qsizetype QtPrivate::XmlStringRef::m_pos'.
    """
    #  reads the data member qsizetype QtPrivate::XmlStringRef::m_pos
    return self.uglySide.call('ritual_get_9QtPrivate12XmlStringRef5m_pos')

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'qsizetype QtPrivate::XmlStringRef::m_size'.
    """
    #  reads the data member qsizetype QtPrivate::XmlStringRef::m_size
    return self.uglySide.call('ritual_get_9QtPrivate12XmlStringRef6m_size')

  def view(self) -> str:
    """
    Calls Qt's 'QStringView QtPrivate::XmlStringRef::view() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#view

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QtPrivate::XmlStringRef::view() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef4viewEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::XmlStringRef::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#isEmpty
    """
    #  bool QtPrivate::XmlStringRef::isEmpty() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef7isEmptyEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::XmlStringRef::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#isNull
    """
    #  bool QtPrivate::XmlStringRef::isNull() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef6isNullEv')

  def toString(self) -> str:
    """
    Calls Qt's 'QString QtPrivate::XmlStringRef::toString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtPrivate::XmlStringRef::toString() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate12XmlStringRef8toStringEv',
    )

  @overload(int)
  def sliced(self, pos: int) -> XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QtPrivate::XmlStringRef::sliced(qsizetype pos)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QtPrivate::XmlStringRef::sliced(qsizetype pos) const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate12XmlStringRef6slicedEx', pos,
    )
    return XmlStringRef._cuteOwning(address)

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QtPrivate::XmlStringRef::sliced(qsizetype pos,
    qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#sliced

    Parameters
    ----------

    pos : int
      Passed on as it is.

    n : int
      Passed on as it is.

    Returns
    -------

    XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QtPrivate::XmlStringRef::sliced(qsizetype pos, qsizetype
    #      n) const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate12XmlStringRef6slicedExx', pos, n,
    )
    return XmlStringRef._cuteOwning(address)

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'const_pointer QtPrivate::XmlStringRef::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QtPrivate::XmlStringRef::const_pointer',
      as a number; None when Qt gave back no address.
    """
    #  const_pointer QtPrivate::XmlStringRef::data() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef4dataEv')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QtPrivate::XmlStringRef::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#size
    """
    #  qsizetype QtPrivate::XmlStringRef::size() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef4sizeEv')

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::XmlStringRef::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#empty
    """
    #  bool QtPrivate::XmlStringRef::empty() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef5emptyEv')

  def begin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QtPrivate::XmlStringRef::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#begin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QtPrivate::XmlStringRef::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator QtPrivate::XmlStringRef::begin() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef5beginEv')

  def end(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QtPrivate::XmlStringRef::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#end

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QtPrivate::XmlStringRef::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator QtPrivate::XmlStringRef::end() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef3endEv')

  def cbegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QtPrivate::XmlStringRef::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#cbegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QtPrivate::XmlStringRef::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator QtPrivate::XmlStringRef::cbegin() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef6cbeginEv')

  def cend(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator QtPrivate::XmlStringRef::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#cend

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QtPrivate::XmlStringRef::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator QtPrivate::XmlStringRef::cend() const
    return self.uglySide.call('ritual_ZNK9QtPrivate12XmlStringRef4cendEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_string.SET
  def _setM_string(self, value: QString) -> None:
    """
    Writes Qt's data member 'const QString *
    QtPrivate::XmlStringRef::m_string'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QString
    if not isinstance(value, (QString, NoneType)):
      raise TypeException('m_string', value, QString, NoneType)
    #  writes the data member const QString *
    #      QtPrivate::XmlStringRef::m_string
    self.uglySide.call(
        'ritual_set_9QtPrivate12XmlStringRef8m_string',
        self._addressOf(value),
    )

  @m_pos.SET
  def _setM_pos(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QtPrivate::XmlStringRef::m_pos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pos', value, int)
    #  writes the data member qsizetype QtPrivate::XmlStringRef::m_pos
    self.uglySide.call('ritual_set_9QtPrivate12XmlStringRef5m_pos', value)

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QtPrivate::XmlStringRef::m_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member qsizetype QtPrivate::XmlStringRef::m_size
    self.uglySide.call('ritual_set_9QtPrivate12XmlStringRef6m_size', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> XmlStringRef:
    """
    Gives a new QtPrivate::XmlStringRef made by Qt's copy constructor: a C++
    QtPrivate::XmlStringRef of its own, which Python owns, holding what this
    one holds.
    """
    return XmlStringRef(self)

  def __deepcopy__(self, memo: dict) -> XmlStringRef:
    """As '__copy__': C++ copies a QtPrivate::XmlStringRef whole."""
    return XmlStringRef(self)

  def __iter__(self) -> Iterator[str]:
    """
    Gives each character of the text in turn, as 'view' gives the text. The
    class has no 'at', so the characters come from 'view', each as a str of
    one character. Qt goes through them by 'begin()' and 'end()', which give
    bare addresses: this stands in for them. A character Qt keeps as two
    QChar (an emoji, say) comes as one str, so there can be fewer of them
    than 'size' says.
    """
    yield from self.view()

  def __reversed__(self) -> Iterator[str]:
    """
    Gives each character of the text in turn, as 'view' gives the text, from
    the last down to the first. Qt goes through them backwards by 'rbegin()'
    and 'rend()', whose iterators have no cute class: this stands in for
    them.
    """
    yield from reversed(self.view())

  @overload(THIS)
  def __eq__(self, rhs: XmlStringRef) -> bool:
    """
    Calls Qt's 'bool operator==(const XmlStringRef &lhs, const XmlStringRef
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator==

    Parameters
    ----------

    rhs : XmlStringRef
      Passed on as a value: Qt reads the C++ QtPrivate::XmlStringRef, which
      stays Python's own.
    """
    #  bool operator==(const XmlStringRef &lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateeqERKNS_12XmlStringRefES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __eq__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator==(const XmlStringRef &lhs, QStringView rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator==

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator==(const XmlStringRef &lhs, QStringView rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateeqERKNS_12XmlStringRefE11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: XmlStringRef) -> bool:
    """
    Calls Qt's 'bool operator!=(const XmlStringRef &lhs, const XmlStringRef
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator!=

    Parameters
    ----------

    rhs : XmlStringRef
      Passed on as a value: Qt reads the C++ QtPrivate::XmlStringRef, which
      stays Python's own.
    """
    #  bool operator!=(const XmlStringRef &lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateneERKNS_12XmlStringRefES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ne__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator!=(const XmlStringRef &lhs, QStringView rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator!=

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator!=(const XmlStringRef &lhs, QStringView rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateneERKNS_12XmlStringRefE11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: XmlStringRef) -> bool:
    """
    Calls Qt's 'bool operator<=(const XmlStringRef &lhs, const XmlStringRef
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator<=

    Parameters
    ----------

    rhs : XmlStringRef
      Passed on as a value: Qt reads the C++ QtPrivate::XmlStringRef, which
      stays Python's own.
    """
    #  bool operator<=(const XmlStringRef &lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateleERKNS_12XmlStringRefES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __le__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator<=(const XmlStringRef &lhs, QStringView rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator<=

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator<=(const XmlStringRef &lhs, QStringView rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateleERKNS_12XmlStringRefE11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: XmlStringRef) -> bool:
    """
    Calls Qt's 'bool operator>=(const XmlStringRef &lhs, const XmlStringRef
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator>=

    Parameters
    ----------

    rhs : XmlStringRef
      Passed on as a value: Qt reads the C++ QtPrivate::XmlStringRef, which
      stays Python's own.
    """
    #  bool operator>=(const XmlStringRef &lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivategeERKNS_12XmlStringRefES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __ge__(self, lhs: str) -> bool:
    """
    Calls Qt's 'bool operator<=(QStringView lhs, const XmlStringRef &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator<=

    Parameters
    ----------

    lhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator<=(QStringView lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateleE11QStringViewRKNS_12XmlStringRefE',
        lhs, CuteMixin._valueOf(self),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: XmlStringRef) -> bool:
    """
    Calls Qt's 'bool operator<(const XmlStringRef &lhs, const XmlStringRef
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator<

    Parameters
    ----------

    rhs : XmlStringRef
      Passed on as a value: Qt reads the C++ QtPrivate::XmlStringRef, which
      stays Python's own.
    """
    #  bool operator<(const XmlStringRef &lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateltERKNS_12XmlStringRefES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __lt__(self, rhs: str) -> bool:
    """
    Calls Qt's 'bool operator<(const XmlStringRef &lhs, QStringView rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator<

    Parameters
    ----------

    rhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator<(const XmlStringRef &lhs, QStringView rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateltERKNS_12XmlStringRefE11QStringView',
        CuteMixin._valueOf(self), rhs,
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: XmlStringRef) -> bool:
    """
    Calls Qt's 'bool operator>(const XmlStringRef &lhs, const XmlStringRef
    &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator>

    Parameters
    ----------

    rhs : XmlStringRef
      Passed on as a value: Qt reads the C++ QtPrivate::XmlStringRef, which
      stays Python's own.
    """
    #  bool operator>(const XmlStringRef &lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivategtERKNS_12XmlStringRefES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(str)
  def __gt__(self, lhs: str) -> bool:
    """
    Calls Qt's 'bool operator<(QStringView lhs, const XmlStringRef &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#operator<

    Parameters
    ----------

    lhs : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool operator<(QStringView lhs, const XmlStringRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateltE11QStringViewRKNS_12XmlStringRefE',
        lhs, CuteMixin._valueOf(self),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtPrivate::XmlStringRef::XmlStringRef()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#XmlStringRef
    """
    #  QtPrivate::XmlStringRef::XmlStringRef()
    self._noteCreation(XmlStringRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate12XmlStringRefC1Ev',
    ))

  @overload(QString, int, int)
  @overload(NoneType, int, int)
  def __init__(
      self,
      string: Optional[QString],
      pos: int,
      length: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::XmlStringRef::XmlStringRef(const QString *string, qsizetype
    pos, qsizetype length)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#XmlStringRef

    Parameters
    ----------

    string : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  QtPrivate::XmlStringRef::XmlStringRef(const QString *string, qsizetype
    #      pos, qsizetype length)
    self._noteCreation(XmlStringRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate12XmlStringRefC1EPK7QStringxx',
        self._addressOf(string), pos, length,
    ))

  @overload(QString)
  @overload(NoneType)
  def __init__(self, string: Optional[QString]) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::XmlStringRef::XmlStringRef(const QString *string)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#XmlStringRef

    Parameters
    ----------

    string : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtPrivate::XmlStringRef::XmlStringRef(const QString *string)
    self._noteCreation(XmlStringRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate12XmlStringRefC1EPK7QString',
        self._addressOf(string),
    ))

  @overload(THIS)
  def __init__(self, other: XmlStringRef) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::XmlStringRef::XmlStringRef(const QtPrivate::XmlStringRef
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#XmlStringRef

    Parameters
    ----------

    other : XmlStringRef
      Passed on as a value: Qt reads the C++ QtPrivate::XmlStringRef, which
      stays Python's own.
    """
    #  QtPrivate::XmlStringRef::XmlStringRef(const QtPrivate::XmlStringRef
    #      &other)
    self._noteCreation(XmlStringRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate12XmlStringRefC1ERKS0_',
        self._valueOf(other),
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
    Calls Qt's 'void QtPrivate::XmlStringRef::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#clear
    """
    #  void QtPrivate::XmlStringRef::clear()
    self.uglySide.call('ritual_ZN9QtPrivate12XmlStringRef5clearEv')

  @overload()
  @overload(int)
  @overload(int, int)
  def verify(self, pos: int = 0, n: int = 1) -> None:
    """
    Calls Qt's 'void QtPrivate::XmlStringRef::verify(qsizetype pos, qsizetype
    n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtprivate-xmlstringref.html#verify

    Parameters
    ----------

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QtPrivate::XmlStringRef::verify(qsizetype pos, qsizetype n) const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate12XmlStringRef6verifyExx', pos, n,
    )

  @staticmethod
  def crbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::crbegin() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QtPrivate.XmlStringRef.crbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QtPrivate::XmlStringRef::crbegin() const': "
        "gives an iterator of C++, "
        "'QtPrivate::XmlStringRef::const_reverse_iterator', which has no "
        "cute class: Python goes through it backwards with reversed(x).")

  @staticmethod
  def crend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::crend() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QtPrivate.XmlStringRef.crend' has no cute function yet. Qt's "
        "'const_reverse_iterator QtPrivate::XmlStringRef::crend() const': "
        "gives an iterator of C++, "
        "'QtPrivate::XmlStringRef::const_reverse_iterator', which has no "
        "cute class: Python goes through it backwards with reversed(x).")

  @staticmethod
  def rbegin(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::rbegin() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QtPrivate.XmlStringRef.rbegin' has no cute function yet. Qt's "
        "'const_reverse_iterator QtPrivate::XmlStringRef::rbegin() const': "
        "gives an iterator of C++, "
        "'QtPrivate::XmlStringRef::const_reverse_iterator', which has no "
        "cute class: Python goes through it backwards with reversed(x).")

  @staticmethod
  def rend(*__, **_) -> Never:
    """
    Qt's 'const_reverse_iterator QtPrivate::XmlStringRef::rend() const':
    gives an iterator of C++,
    'QtPrivate::XmlStringRef::const_reverse_iterator', which has no cute
    class: Python goes through it backwards with reversed(x).
    """
    raise NotImplementedError(
        "'QtPrivate.XmlStringRef.rend' has no cute function yet. Qt's "
        "'const_reverse_iterator QtPrivate::XmlStringRef::rend() const': "
        "gives an iterator of C++, "
        "'QtPrivate::XmlStringRef::const_reverse_iterator', which has no "
        "cute class: Python goes through it backwards with reversed(x).")
