"""
QAssociativeIterable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qassociativeiterable.h, Qt 6.12.0. Changes made here are lost, save
#  'begin', 'constBegin', 'constEnd', 'constFind', 'end', 'find',
#  'mutableBegin', 'mutableEnd', 'mutableFind', '_ownConstIterator',
#  '_ownIterator', written by hand on 2026-12-05, and '__init__', written by
#  hand on 2026-12-19, and '__delete_ritual__', 'size', written by hand on
#  2026-12-26, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QMetaAssociation, QMetaType, QVariant
  from . import QAssociativeConstIterator, QAssociativeIterator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaAssociation = WAIT['QMetaAssociation']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class QAssociativeIterable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAssociativeIterable: a plain Python object standing
  in front of one C++ QAssociativeIterable.

  What exists
  -----------

  Every function of Qt's QAssociativeIterable that has a ritual and that
  Python can call so far, 16 names in all: 'size', 'begin', 'end',
  'constBegin', 'constEnd', 'mutableBegin', 'mutableEnd', 'find',
  'constFind', 'mutableFind', 'containsKey', 'insertKey', 'removeKey',
  'value', 'setValue', 'canRandomAccessIterate'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAssociativeIterable::QAssociativeIterable(const QMetaAssociation
    &metaAssociation, const QMetaType &metaType, const void *iterable)':
    takes in Python what 'QAssociativeIterable::QAssociativeIterable(const
    QMetaAssociation &metaAssociation, const QMetaType &metaType, void
    *iterable)' takes.
  - Qt's
    'QAssociativeIterable::QAssociativeIterable(QIterable<QMetaAssociation>
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QAssociativeIterable
    &QAssociativeIterable::operator=(QIterable<QMetaAssociation> &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 23 functions Qt declares: 3 a template.

  What to expect
  --------------

  - The C++ QAssociativeIterable is created at the first use, not by
    'QAssociativeIterable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - The C++ QAssociativeIterable of one a program made, or a QVariant gave,
    is Python's own: it is removed when the cute object goes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAssociativeIterable'

  #  Qt's '~QAssociativeIterable()'. Python owns the C++ one behind a cute
  #  one a program made or a QVariant gave, and removes it by this ritual
  #  when the cute object goes; the iterators it gave keep it as long as they
  #  are there. By hand on 2026-12-26 (the ledger's P386).
  __delete_ritual__ = 'ritual_ZN20QAssociativeIterableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant)
  def value(self, key: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QAssociativeIterable::value(const QVariant &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterable.html#value

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAssociativeIterable::value(const QVariant &key) const
    address = self.uglySide.call(
        'ritual_ZNK20QAssociativeIterable5valueERK8QVariant',
        self._valueOf(key),
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  def canRandomAccessIterate(self) -> bool:
    """
    Calls Qt's 'bool QAssociativeIterable::canRandomAccessIterate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#canRandomAccessIterate
    """
    #  bool QAssociativeIterable::canRandomAccessIterate() const
    return self.uglySide.call(
        'ritual_ZNK20QAssociativeIterable22canRandomAccessIterateEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant, QVariant)
  def setValue(self, key: QVariant, mapped: QVariant) -> None:
    """
    Calls Qt's 'void QAssociativeIterable::setValue(const QVariant &key,
    const QVariant &mapped)'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterable.html#setValue

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    mapped : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      It only reads; see '_needChangeable'.
    """
    #  void QAssociativeIterable::setValue(const QVariant &key, const
    #      QVariant &mapped)
    self._needChangeable()
    self.uglySide.call(
        'ritual_ZN20QAssociativeIterable8setValueERK8QVariantS2_',
        self._valueOf(key), self._valueOf(mapped),
    )

  @staticmethod
  def _ownConstIterator(address: int) -> QAssociativeConstIterator:
    """
    Gives a new cute QAssociativeConstIterator around the copy a ritual of
    QAssociativeIterable made with 'new', which Python owns and removes by
    the ritual of QAssociativeIterable for it. Written by hand:
    QAssociativeConstIterator names no '__delete_ritual__', so its
    '_cuteOwning' refuses to own one.
    """
    from . import QAssociativeConstIterator
    iterator = QAssociativeConstIterator._cuteAnew(address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QAssociativeIterable__QAssociativeIterable'
        '_const_iterator')
    return iterator

  @staticmethod
  def _ownIterator(address: int) -> QAssociativeIterator:
    """
    Gives a new cute QAssociativeIterator around the copy a ritual of
    QAssociativeIterable made with 'new', which Python owns and removes by
    the ritual of QAssociativeIterable for it. Written by hand:
    QAssociativeIterator names no '__delete_ritual__', so its '_cuteOwning'
    refuses to own one.
    """
    from . import QAssociativeIterator
    iterator = QAssociativeIterator._cuteAnew(address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QAssociativeIterable__QAssociativeIterable_iterator')
    return iterator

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
    'QAssociativeIterable::QAssociativeIterable()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#QAssociativeIterable
    """
    #  QAssociativeIterable::QAssociativeIterable()
    self._noteCreation(QAssociativeIterable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QAssociativeIterableC1Ev',
    ))

  @overload(QMetaAssociation, QMetaType, object)
  def __init__(
      self,
      metaAssociation: QMetaAssociation,
      metaType: QMetaType,
      iterable: object,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAssociativeIterable::QAssociativeIterable(const QMetaAssociation
    &metaAssociation, const QMetaType &metaType, void *iterable)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#QAssociativeIterable

    Parameters
    ----------

    metaAssociation : QMetaAssociation
      Passed on as a value: Qt reads the C++ QMetaAssociation, which stays
      Python's own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    iterable : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  QAssociativeIterable::QAssociativeIterable(const QMetaAssociation
    #      &metaAssociation, const QMetaType &metaType, void *iterable)
    iterable = self._memoryOf(iterable, None, True)
    from . import QMetaType
    QMetaType._cuteMadeByQt(
        iterable,
        'QAssociativeIterable::QAssociativeIterable',
        'iterable', 'a container')
    self._noteCreation(QAssociativeIterable, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN20QAssociativeIterableC1ERK16QMetaAssociationRK9QMetaType'
        'Pv',
        self._valueOf(metaAssociation), self._valueOf(metaType), iterable[0],
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QIterable<QMetaAssociation>::size() const', which
    QAssociativeIterable has of the class template it is built on: how many
    there are, or -1 where the container cannot tell. Written by hand on
    2026-12-26 (the ledger's P392).

    Qt's own words: https://doc.qt.io/qt-6/qiterable.html#size
    """
    #  qsizetype QIterable<QMetaAssociation>::size() const
    return self.uglySide.call('ritual_cute_QAssociativeIterable_size')

  def _needChangeable(self) -> None:
    """
    Looks whether what this one goes over may be changed by it. One that
    'QVariant.value' gave only reads, as in C++, where changing it ends the
    program. Written by hand on 2026-12-26 (the ledger's P392).

    Raises
    ------

    RuntimeError
      It only reads.
    """
    if self.uglySide.call('ritual_cute_QAssociativeIterable_only_reads'):
      infoSpec = """This '%s' only reads what it goes over, as each that
      'QVariant.value' gives."""
      raise RuntimeError(' '.join((infoSpec % type(self).__name__).split()))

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

  @overload(QVariant)
  def containsKey(self, key: QVariant) -> bool:
    """
    Calls Qt's 'bool QAssociativeIterable::containsKey(const QVariant &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#containsKey

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QAssociativeIterable::containsKey(const QVariant &key)
    return self.uglySide.call(
        'ritual_ZN20QAssociativeIterable11containsKeyERK8QVariant',
        self._valueOf(key),
    )

  @overload(QVariant)
  def insertKey(self, key: QVariant) -> None:
    """
    Calls Qt's 'void QAssociativeIterable::insertKey(const QVariant &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#insertKey

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      It only reads; see '_needChangeable'.
    """
    #  void QAssociativeIterable::insertKey(const QVariant &key)
    self._needChangeable()
    self.uglySide.call(
        'ritual_ZN20QAssociativeIterable9insertKeyERK8QVariant',
        self._valueOf(key),
    )

  @overload(QVariant)
  def removeKey(self, key: QVariant) -> None:
    """
    Calls Qt's 'void QAssociativeIterable::removeKey(const QVariant &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#removeKey

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      It only reads; see '_needChangeable'.
    """
    #  void QAssociativeIterable::removeKey(const QVariant &key)
    self._needChangeable()
    self.uglySide.call(
        'ritual_ZN20QAssociativeIterable9removeKeyERK8QVariant',
        self._valueOf(key),
    )

  def begin(self) -> QAssociativeConstIterator:
    """
    Calls Qt's 'const_iterator QAssociativeIterable::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterable.html#begin

    Returns
    -------

    QAssociativeConstIterator
      A new cute QAssociativeConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QAssociativeIterable::begin() const
    address = self.uglySide.call('ritual_ZNK20QAssociativeIterable5beginEv')
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constBegin(self) -> QAssociativeConstIterator:
    """
    Calls Qt's 'const_iterator QAssociativeIterable::constBegin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#constBegin

    Returns
    -------

    QAssociativeConstIterator
      A new cute QAssociativeConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QAssociativeIterable::constBegin() const
    address = self.uglySide.call(
        'ritual_ZNK20QAssociativeIterable10constBeginEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constEnd(self) -> QAssociativeConstIterator:
    """
    Calls Qt's 'const_iterator QAssociativeIterable::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterable.html#constEnd

    Returns
    -------

    QAssociativeConstIterator
      A new cute QAssociativeConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QAssociativeIterable::constEnd() const
    address = self.uglySide.call(
        'ritual_ZNK20QAssociativeIterable8constEndEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  @overload(QVariant)
  def constFind(self, key: QVariant) -> QAssociativeConstIterator:
    """
    Calls Qt's 'const_iterator QAssociativeIterable::constFind(const
    QVariant &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#constFind

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QAssociativeConstIterator
      A new cute QAssociativeConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QAssociativeIterable::constFind(const QVariant &key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QAssociativeIterable9constFindERK8QVariant',
        self._valueOf(key),
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def end(self) -> QAssociativeConstIterator:
    """
    Calls Qt's 'const_iterator QAssociativeIterable::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterable.html#end

    Returns
    -------

    QAssociativeConstIterator
      A new cute QAssociativeConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QAssociativeIterable::end() const
    address = self.uglySide.call('ritual_ZNK20QAssociativeIterable3endEv')
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  @overload(QVariant)
  def find(self, key: QVariant) -> QAssociativeConstIterator:
    """
    Calls Qt's 'const_iterator QAssociativeIterable::find(const QVariant
    &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterable.html#find

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QAssociativeConstIterator
      A new cute QAssociativeConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QAssociativeIterable::find(const QVariant &key) const
    address = self.uglySide.call(
        'ritual_ZNK20QAssociativeIterable4findERK8QVariant',
        self._valueOf(key),
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableBegin(self) -> QAssociativeIterator:
    """
    Calls Qt's 'iterator QAssociativeIterable::mutableBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#mutableBegin

    Returns
    -------

    QAssociativeIterator
      A new cute QAssociativeIterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    RuntimeError
      It only reads; see '_needChangeable'.
    """
    #  iterator QAssociativeIterable::mutableBegin()
    self._needChangeable()
    address = self.uglySide.call(
        'ritual_ZN20QAssociativeIterable12mutableBeginEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableEnd(self) -> QAssociativeIterator:
    """
    Calls Qt's 'iterator QAssociativeIterable::mutableEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#mutableEnd

    Returns
    -------

    QAssociativeIterator
      A new cute QAssociativeIterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    RuntimeError
      It only reads; see '_needChangeable'.
    """
    #  iterator QAssociativeIterable::mutableEnd()
    self._needChangeable()
    address = self.uglySide.call(
        'ritual_ZN20QAssociativeIterable10mutableEndEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  @overload(QVariant)
  def mutableFind(self, key: QVariant) -> QAssociativeIterator:
    """
    Calls Qt's 'iterator QAssociativeIterable::mutableFind(const QVariant
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterable.html#mutableFind

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QAssociativeIterator
      A new cute QAssociativeIterator around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    RuntimeError
      It only reads; see '_needChangeable'.
    """
    #  iterator QAssociativeIterable::mutableFind(const QVariant &key)
    self._needChangeable()
    address = self.uglySide.call(
        'ritual_ZN20QAssociativeIterable11mutableFindERK8QVariant',
        self._valueOf(key),
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator
