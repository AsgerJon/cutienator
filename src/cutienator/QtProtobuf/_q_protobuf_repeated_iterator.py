"""
QProtobufRepeatedIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufrepeatediterator.h, Qt 6.12.0. Changes made here are
#  lost, save 'fromHash', written by hand on 2026-12-06, and 'fromList',
#  whose docstring and message were written by hand on 2026-12-12, and
#  '_needList', 'next', 'addNext', 'push', written by hand on 2026-12-23, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QProtobufMessage


class QProtobufRepeatedIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QProtobufRepeatedIterator: a plain Python object
  standing in front of one C++ QProtobufRepeatedIterator.

  What exists
  -----------

  Every function of Qt's QProtobufRepeatedIterator that has a ritual and that
  Python can call so far, 7 names in all: 'swap', 'isValid', 'hasNext',
  'next', 'addNext', 'push', 'fromHash'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QProtobufRepeatedIterator::~QProtobufRepeatedIterator()': the
    destructor: Python never removes a C++ QProtobufRepeatedIterator.
  - Qt's 'QProtobufRepeatedIterator::QProtobufRepeatedIterator(
    QProtobufRepeatedIterator &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QProtobufRepeatedIterator
    &QProtobufRepeatedIterator::operator=(QProtobufRepeatedIterator
    &&other)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  6 of the 17 functions Qt declares: 4 a template; 2 forbidden. 1 more
  template, 'fromHash', has a ritual written by hand.

  What to expect
  --------------

  - The C++ QProtobufRepeatedIterator is created at the first use, not by
    'QProtobufRepeatedIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProtobufRepeatedIterator, save the one
    'fromHash' gave, which Python owns.
  - Each name of Qt's QProtobufRepeatedIterator that has no cute function
    yet, 'fromList', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  - Qt's template taking its types from an argument, 'fromHash', is written
    by hand: the types are those of the cute QHash given, as
    'fromHash(QHash[int, str]({1: "one"}))'. A QHash of types Qt's template
    refuses, and anything that is no QHash, is refused with 'TypeError' and
    never reaches C++.
  """

  class Operation(CuteNum, scoped=True):
    """
    The enum 'QProtobufRepeatedIterator::Operation' of Qt, with the 5 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    HasNext = Kee[int](0)
    Next = Kee[int](1)
    AddNext = Kee[int](2)
    Push = Kee[int](3)
    Deleter = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProtobufRepeatedIterator'

  #  Qt's '~QProtobufRepeatedIterator()'. C++ cannot copy the class, and
  #  nothing of Qt takes one over, so Python owns the C++
  #  QProtobufRepeatedIterator behind a cute one a program made, and removes
  #  it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN25QProtobufRepeatedIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QProtobufRepeatedIterator::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html#isValid
    """
    #  bool QProtobufRepeatedIterator::isValid() const
    return self.uglySide.call(
        'ritual_ZNK25QProtobufRepeatedIterator7isValidEv',
    )

  def hasNext(self) -> bool:
    """
    Calls Qt's 'bool QProtobufRepeatedIterator::hasNext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html#hasNext
    """
    #  bool QProtobufRepeatedIterator::hasNext() const
    return self.uglySide.call(
        'ritual_ZNK25QProtobufRepeatedIterator7hasNextEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'QProtobufRepeatedIterator::QProtobufRepeatedIterator()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html
    """
    #  QProtobufRepeatedIterator::QProtobufRepeatedIterator()
    self._noteCreation(QProtobufRepeatedIterator, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN25QProtobufRepeatedIteratorC1Ev',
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

  @overload(THIS)
  def swap(self, other: QProtobufRepeatedIterator) -> None:
    """
    Calls Qt's 'void
    QProtobufRepeatedIterator::swap(QProtobufRepeatedIterator &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html#swap

    Parameters
    ----------

    other : QProtobufRepeatedIterator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QProtobufRepeatedIterator::swap(QProtobufRepeatedIterator &other)
    self.uglySide.call(
        'ritual_ZN25QProtobufRepeatedIterator4swapERS_',
        self._valueOf(other),
    )

  def _needList(self, isRead: bool = False) -> None:
    """
    Refuses to go on where there is no list, or no message any more to read.
    Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    RuntimeError
      It is of no list, as 'QProtobufRepeatedIterator()' makes one; or it is
      behind the last message, and 'isRead' says that one is read.
    """
    if not QProtobufRepeatedIterator.isValid(self):
      info = """This QProtobufRepeatedIterator is of no list of messages."""
      raise RuntimeError(info)
    if isRead and not QProtobufRepeatedIterator.hasNext(self):
      raise RuntimeError('There is no message behind the last: ask hasNext.')

  def next(self) -> Optional[QProtobufMessage]:
    """
    Calls Qt's 'QProtobufMessage *QProtobufRepeatedIterator::next()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html#next

    Returns
    -------

    Optional[QProtobufMessage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QProtobufMessage *QProtobufRepeatedIterator::next()
    self._needList(True)
    address = self.uglySide.call(
        'ritual_ZN25QProtobufRepeatedIterator4nextEv',
    )
    from . import QProtobufMessage
    return QProtobufMessage._cuteAt(address)

  def addNext(self) -> Optional[QProtobufMessage]:
    """
    Calls Qt's 'QProtobufMessage *QProtobufRepeatedIterator::addNext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html#addNext

    Returns
    -------

    Optional[QProtobufMessage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QProtobufMessage *QProtobufRepeatedIterator::addNext()
    self._needList()
    address = self.uglySide.call(
        'ritual_ZN25QProtobufRepeatedIterator7addNextEv',
    )
    from . import QProtobufMessage
    return QProtobufMessage._cuteAt(address)

  def push(self) -> None:
    """
    Calls Qt's 'void QProtobufRepeatedIterator::push()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html#push
    """
    #  void QProtobufRepeatedIterator::push()
    self._needList()
    self.uglySide.call('ritual_ZN25QProtobufRepeatedIterator4pushEv')

  @staticmethod
  def fromHash(hash: object) -> QProtobufRepeatedIterator:
    """
    Gives an iterator over a QHash, by which Qt's serializers read and fill
    a map of protobuf, as Qt's template 'QProtobufRepeatedIterator
    QProtobufRepeatedIterator::fromHash<K, V>(QHash<K, V> &hash)'. Written
    by hand, on a ritual written by hand: the types of the keys and of the
    values are those of the specialization given, as C++ takes them from
    the argument, 'QHash[int, str]' being 'QHash<int, QString>'.

    'next' gives each pair in turn, as a QProtobufMessage with the
    properties 'key' and 'value'; 'addNext' gives an empty one to fill, and
    'push' puts it into the QHash. It is one message for all of them, which
    Qt keeps inside the iterator: the cute one holds the iterator, so the
    iterator lives for as long as the message is held.

    Qt's own words:
    https://doc.qt.io/qt-6/qprotobufrepeatediterator.html#fromHash

    Parameters
    ----------

    hash : QHash
      A cute QHash of a specialization Qt's template takes: its keys of a
      type protobuf has keys of maps of, its values of a type of protobuf.
      Of these cutienator has 'QHash[int, int]', 'QHash[int, str]' and
      'QHash[int, QByteArray]', the int being protobuf's 'sint32'. Qt reads
      and changes the QHash itself, which stays Python's own, and the
      iterator holds it for as long as it lives.

    Returns
    -------

    QProtobufRepeatedIterator
      A new iterator, which Python owns: other than one made by
      'QProtobufRepeatedIterator()', its C++ object is removed, with its
      message, once the program holds neither of the two any more.

    Raises
    ------

    TypeError
      'hash' is no QHash, as a dict or a QMap, or it is one of another
      specialization: Qt's template refuses its types while C++ compiles,
      or the ritual has no instance of the template for them.
    """
    from ..cute import CuteMap
    from ..QtCore import QHash
    spelled = "'%s'" % type(hash).__name__
    if isinstance(hash, QHash):
      specialization = type(hash)._getSpecialization()
      names = (CuteMap._cppOf(specialization.__key_name__),
               CuteMap._cppOf(specialization.__value_name__))
      spelled = "'QHash<%s, %s>'" % names
      #  The number of the QMetaType of each side, by the name C++ has
      #  for it; 0 for a name Qt's meta-types do not know.
      keyType, valueType = (Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', name.encode()) for name in names)
      #  QProtobufRepeatedIterator QProtobufRepeatedIterator::fromHash<K,
      #      V>(QHash<K, V> &hash)
      address = Rituals.callFrom(
          'QtProtobuf', 'ritual_cute_repeated_iterator_from_hash',
          CuteMixin._valueOf(hash), keyType, valueType)
      if address is not None:
        #  A new cute object in any case: the C++ object is new, so a
        #  cute object found at its address stood for one gone before.
        found = QProtobufRepeatedIterator._cuteAnew(address)
        #  The ritual made it for Python alone, so Python removes it, and
        #  with it the message it keeps; and Qt walks the QHash itself,
        #  which therefore lives as long as the iterator.
        found.uglySide.setDeleteRitual(
            'ritual_ZN25QProtobufRepeatedIteratorD1Ev')
        found.__walked_hash__ = hash
        #  The one message of the iterator, which 'next' and 'addNext'
        #  both give, and which goes when the iterator is removed. Asked
        #  for by 'addNext', which on a new iterator changes nothing; the
        #  cute message and the cute iterator hold each other, so neither
        #  is left standing in front of nothing: 'fromHash(hash).next()'
        #  keeps the iterator. Made anew, as the iterator is.
        from . import QProtobufMessage
        #  QProtobufMessage *QProtobufRepeatedIterator::addNext()
        message = QProtobufMessage._cuteAnew(found.uglySide.call(
            'ritual_ZN25QProtobufRepeatedIterator7addNextEv'))
        message.__held_inside__ = found
        found.__kept_message__ = message
        return found
    infoSpec = """Qt's 'QProtobufRepeatedIterator::fromHash' takes a
    QHash whose keys and values are of types of protobuf, of which
    cutienator has 'QHash[int, int]', 'QHash[int, str]' and 'QHash[int,
    QByteArray]'; not %s."""
    raise TypeError(' '.join((infoSpec % spelled).split()))

  @staticmethod
  def fromList(*__, **_) -> Never:
    """
    Qt's 'QProtobufRepeatedIterator
    QProtobufRepeatedIterator::fromList<T>(QList<T> &list)': a function for
    each type of message T, which Qt's template takes only of a class built
    on QProtobufMessage with Qt's macro Q_PROTOBUF_OBJECT, as qtprotobufgen
    writes them from a .proto file (QtProtobuf::is_protobuf_message).
    QtProtobuf itself declares no such class, and cutienator has none: there
    is no T to make a function of.

    The road: a part of cutienator for classes of messages, as Qt's
    QtProtobufWellKnownTypes (google.protobuf.Timestamp, Duration, Any, and
    the rest), or a program's own, made by qtprotobufgen and built into a
    target file of its own; and for each class of it, an instance of the
    template in a ritual written by hand, as
    'ritual_cute_repeated_iterator_from_hash' is for 'fromHash', picked by
    the QMetaType of the messages; then this function, as 'fromHash' is,
    taking a cute QList of such messages. Written by hand on 2026-12-12.
    """
    raise NotImplementedError(
        "'QProtobufRepeatedIterator.fromList' has no cute function yet. "
        "Qt's template 'QProtobufRepeatedIterator::fromList<T>(QList<T> "
        "&list)' takes a list of a class of messages qtprotobufgen writes, "
        "of which cutienator has none; see the docstring.")
