"""
QtMetaContainerPrivate::Association binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaassociation.h, Qt 6.12.0. Changes made here are lost, save
#  'begin', 'constBegin', 'constEnd', 'constFind', 'end', 'find',
#  'mutableBegin', 'mutableEnd', 'mutableFind', '_ownConstIterator',
#  '_ownIterator', written by hand on 2026-12-05, and '__init__', written by
#  hand on 2026-12-19, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from .. import QMetaAssociation, QMetaType, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaAssociation = WAIT['QMetaAssociation']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class Association(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaContainerPrivate::Association: a plain Python
  object standing in front of one C++ QtMetaContainerPrivate::Association.

  C++ hands a QtMetaContainerPrivate::Association around as a copy, so every
  C++ QtMetaContainerPrivate::Association behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QtMetaContainerPrivate::Association that has a
  ritual and that Python can call so far, 14 names in all: 'begin', 'end',
  'constBegin', 'constEnd', 'mutableBegin', 'mutableEnd', 'find',
  'constFind', 'mutableFind', 'containsKey', 'insertKey', 'removeKey',
  'value', 'setValue'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::Association::Association(const
    QMetaAssociation &metaAssociation, QMetaType metaType, const void
    *iterable)': takes in Python what
    'QtMetaContainerPrivate::Association::Association(const QMetaAssociation
    &metaAssociation, QMetaType metaType, void *iterable)' takes.
  - Qt's 'QtMetaContainerPrivate::Association::Association(
    QIterable<QMetaAssociation> &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'Association &QtMetaContainerPrivate::Association::operator=(
    QIterable<QMetaAssociation> &&other)': assignment: Python binds a name
    and has no operator for it.
  - Qt's 'QtMetaContainerPrivate::Association::~Association()': the
    destructor: Python removes its C++ QtMetaContainerPrivate::Association by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 24 functions Qt declares: 3 a template.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::Association is created at the first use,
    not by 'QtMetaContainerPrivate::Association(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::Association back gives a copy
    the ritual made for Python, in a new cute
    QtMetaContainerPrivate::Association.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::Association'

  #  Qt's '~QtMetaContainerPrivate::Association()'. Naming it makes this a
  #  value class: Python owns every C++ QtMetaContainerPrivate::Association
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QtMetaContainerPrivate11AssociationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant)
  def containsKey(self, key: QVariant) -> bool:
    """
    Calls Qt's 'bool QtMetaContainerPrivate::Association::containsKey(const
    QVariant &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QtMetaContainerPrivate::Association::containsKey(const QVariant
    #      &key) const
    return self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association11containsKeyERK8QV'
        'ariant',
        self._valueOf(key),
    )

  @overload(QVariant)
  def value(self, key: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QtMetaContainerPrivate::Association::value(const
    QVariant &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#value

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
    #  QVariant QtMetaContainerPrivate::Association::value(const QVariant
    #      &key) const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association5valueERK8QVariant',
        self._valueOf(key),
    )
    from .. import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant, QVariant)
  def setValue(self, key: QVariant, mapped: QVariant) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Association::setValue(const
    QVariant &key, const QVariant &mapped)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#setValue

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    mapped : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QtMetaContainerPrivate::Association::setValue(const QVariant
    #      &key, const QVariant &mapped)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate11Association8setValueERK8QVarian'
        'tS3_',
        self._valueOf(key), self._valueOf(mapped),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Association:
    """
    Gives a new QtMetaContainerPrivate::Association made by Qt's copy
    constructor: a C++ QtMetaContainerPrivate::Association of its own, which
    Python owns, holding what this one holds.
    """
    return Association(self)

  def __deepcopy__(self, memo: dict) -> Association:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::Association whole."""
    return Association(self)

  @staticmethod
  def _ownConstIterator(
      address: int,
  ) -> QtMetaContainerPrivate.AssociativeConstIterator:
    """
    Gives a new cute QtMetaContainerPrivate::AssociativeConstIterator around
    the copy a ritual of QtMetaContainerPrivate::Association made with 'new',
    which Python owns and removes by the ritual of
    QtMetaContainerPrivate::Association for it. Written by hand: what Qt
    gives is a 'QtMetaContainerPrivate::Association::ConstIterator', a
    'QTaggedIterator' built on
    QtMetaContainerPrivate::AssociativeConstIterator, so it is removed as
    that, not by the destructor of
    QtMetaContainerPrivate::AssociativeConstIterator.
    """
    from .. import QtMetaContainerPrivate
    iterator = QtMetaContainerPrivate.AssociativeConstIterator._cuteAnew(
        address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QtMetaContainerPrivate_Association__QtMetaContainerPri'
        'vate_Association_ConstIterator')
    return iterator

  @staticmethod
  def _ownIterator(
      address: int,
  ) -> QtMetaContainerPrivate.AssociativeIterator:
    """
    Gives a new cute QtMetaContainerPrivate::AssociativeIterator around the
    copy a ritual of QtMetaContainerPrivate::Association made with 'new',
    which Python owns and removes by the ritual of
    QtMetaContainerPrivate::Association for it. Written by hand: what Qt
    gives is a 'QtMetaContainerPrivate::Association::Iterator', a
    'QTaggedIterator' built on QtMetaContainerPrivate::AssociativeIterator,
    so it is removed as that, not by the destructor of
    QtMetaContainerPrivate::AssociativeIterator.
    """
    from .. import QtMetaContainerPrivate
    iterator = QtMetaContainerPrivate.AssociativeIterator._cuteAnew(address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QtMetaContainerPrivate_Association__QtMetaContainerPri'
        'vate_Association_Iterator')
    return iterator

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::Association::Association()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html
    """
    #  QtMetaContainerPrivate::Association::Association()
    self._noteCreation(Association, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QtMetaContainerPrivate11AssociationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Association) -> None:
    """
    Calls Qt's 'QtMetaContainerPrivate::Association::Association(const
    QtMetaContainerPrivate::Association &other)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html

    Parameters
    ----------

    other : Association
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::Association, which stays Python's own.
    """
    #  QtMetaContainerPrivate::Association::Association(const
    #      QtMetaContainerPrivate::Association &other)
    self._noteCreation(Association, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QtMetaContainerPrivate11AssociationC1ERKS0_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QMetaAssociation, QMetaType, object)
  def __init__(
      self,
      metaAssociation: QMetaAssociation,
      metaType: QMetaType,
      iterable: object,
  ) -> None:
    """
    Calls Qt's 'QtMetaContainerPrivate::Association::Association(const
    QMetaAssociation &metaAssociation, QMetaType metaType, void *iterable)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html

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
    #  QtMetaContainerPrivate::Association::Association(const
    #      QMetaAssociation &metaAssociation, QMetaType metaType, void
    #      *iterable)
    iterable = self._memoryOf(iterable, None, True)
    from .. import QMetaType
    QMetaType._cuteMadeByQt(
        iterable,
        'QtMetaContainerPrivate::Association::Association',
        'iterable', 'a container')
    self._noteCreation(Association, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate11AssociationC1ERK16QMetaAssociat'
        'ion9QMetaTypePv',
        self._valueOf(metaAssociation), self._valueOf(metaType), iterable[0],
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

  @overload(QVariant)
  def insertKey(self, key: QVariant) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Association::insertKey(const
    QVariant &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#insertKey

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QtMetaContainerPrivate::Association::insertKey(const QVariant
    #      &key)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate11Association9insertKeyERK8QVaria'
        'nt',
        self._valueOf(key),
    )

  @overload(QVariant)
  def removeKey(self, key: QVariant) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Association::removeKey(const
    QVariant &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#removeKey

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QtMetaContainerPrivate::Association::removeKey(const QVariant
    #      &key)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate11Association9removeKeyERK8QVaria'
        'nt',
        self._valueOf(key),
    )

  def begin(self) -> QtMetaContainerPrivate.AssociativeConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Association::begin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#begin

    Returns
    -------

    QtMetaContainerPrivate.AssociativeConstIterator
      A new cute QtMetaContainerPrivate::AssociativeConstIterator around the
      copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Association::begin() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association5beginEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constBegin(self) -> QtMetaContainerPrivate.AssociativeConstIterator:
    """
    Calls Qt's 'ConstIterator
    QtMetaContainerPrivate::Association::constBegin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#constBegin

    Returns
    -------

    QtMetaContainerPrivate.AssociativeConstIterator
      A new cute QtMetaContainerPrivate::AssociativeConstIterator around the
      copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Association::constBegin() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association10constBeginEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constEnd(self) -> QtMetaContainerPrivate.AssociativeConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Association::constEnd()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#constEnd

    Returns
    -------

    QtMetaContainerPrivate.AssociativeConstIterator
      A new cute QtMetaContainerPrivate::AssociativeConstIterator around the
      copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Association::constEnd() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association8constEndEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  @overload(QVariant)
  def constFind(
      self,
      key: QVariant,
  ) -> QtMetaContainerPrivate.AssociativeConstIterator:
    """
    Calls Qt's 'ConstIterator
    QtMetaContainerPrivate::Association::constFind(const QVariant &key)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#constFind

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QtMetaContainerPrivate.AssociativeConstIterator
      A new cute QtMetaContainerPrivate::AssociativeConstIterator around the
      copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Association::constFind(const
    #      QVariant &key) const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association9constFindERK8QVar'
        'iant',
        self._valueOf(key),
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def end(self) -> QtMetaContainerPrivate.AssociativeConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Association::end()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#end

    Returns
    -------

    QtMetaContainerPrivate.AssociativeConstIterator
      A new cute QtMetaContainerPrivate::AssociativeConstIterator around the
      copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Association::end() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association3endEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  @overload(QVariant)
  def find(
      self,
      key: QVariant,
  ) -> QtMetaContainerPrivate.AssociativeConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Association::find(const
    QVariant &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#find

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QtMetaContainerPrivate.AssociativeConstIterator
      A new cute QtMetaContainerPrivate::AssociativeConstIterator around the
      copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Association::find(const
    #      QVariant &key) const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate11Association4findERK8QVariant',
        self._valueOf(key),
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableBegin(self) -> QtMetaContainerPrivate.AssociativeIterator:
    """
    Calls Qt's 'Iterator
    QtMetaContainerPrivate::Association::mutableBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#mutableBegin

    Returns
    -------

    QtMetaContainerPrivate.AssociativeIterator
      A new cute QtMetaContainerPrivate::AssociativeIterator around the copy
      Qt gave back. Python owns it.
    """
    #  Iterator QtMetaContainerPrivate::Association::mutableBegin()
    address = self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate11Association12mutableBeginEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableEnd(self) -> QtMetaContainerPrivate.AssociativeIterator:
    """
    Calls Qt's 'Iterator QtMetaContainerPrivate::Association::mutableEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#mutableEnd

    Returns
    -------

    QtMetaContainerPrivate.AssociativeIterator
      A new cute QtMetaContainerPrivate::AssociativeIterator around the copy
      Qt gave back. Python owns it.
    """
    #  Iterator QtMetaContainerPrivate::Association::mutableEnd()
    address = self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate11Association10mutableEndEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  @overload(QVariant)
  def mutableFind(
      self,
      key: QVariant,
  ) -> QtMetaContainerPrivate.AssociativeIterator:
    """
    Calls Qt's 'Iterator QtMetaContainerPrivate::Association::mutableFind(
    const QVariant &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-association.html#mutableFind

    Parameters
    ----------

    key : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QtMetaContainerPrivate.AssociativeIterator
      A new cute QtMetaContainerPrivate::AssociativeIterator around the copy
      Qt gave back. Python owns it.
    """
    #  Iterator QtMetaContainerPrivate::Association::mutableFind(const
    #      QVariant &key)
    address = self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate11Association11mutableFindERK8QV'
        'ariant',
        self._valueOf(key),
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator
