"""
QtMetaTypePrivate::QPairVariantInterfaceImpl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QPairVariantInterfaceImpl(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl: a plain
  Python object standing in front of one C++
  QtMetaTypePrivate::QPairVariantInterfaceImpl.

  C++ hands a QtMetaTypePrivate::QPairVariantInterfaceImpl around as a copy,
  so every C++ QtMetaTypePrivate::QPairVariantInterfaceImpl behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl that
  has a ritual and that Python can call so far, 2 names in all: 'first',
  'second'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl that Python
  can read are attributes, 5 in all: '_pair', '_metaType_first',
  '_metaType_second', '_getFirst', '_getSecond'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaTypePrivate::QPairVariantInterfaceImpl::
    ~QPairVariantInterfaceImpl()': the destructor: Python removes its C++
    QtMetaTypePrivate::QPairVariantInterfaceImpl by it, and has no other use
    for it.
  - Qt's 'writes the data member const void *
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond': a data member
    of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 a template.

  What to expect
  --------------

  - The C++ QtMetaTypePrivate::QPairVariantInterfaceImpl is created at the
    first use, not by 'QtMetaTypePrivate::QPairVariantInterfaceImpl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaTypePrivate::QPairVariantInterfaceImpl back
    gives a copy the ritual made for Python, in a new cute
    QtMetaTypePrivate::QPairVariantInterfaceImpl.
  - Each name of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl that has
    no cute function yet, 'getFirstImpl', 'getSecondImpl', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaTypePrivate::QPairVariantInterfaceImpl'

  #  Qt's '~QtMetaTypePrivate::QPairVariantInterfaceImpl()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMetaTypePrivate::QPairVariantInterfaceImpl behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMetaTypePrivate::QPairVariantInterfaceImpl,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  _pair = Field()
  _metaType_first = Field()
  _metaType_second = Field()
  _getFirst = Field()
  _getSecond = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_pair.GET
  def _getPair(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void *
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair'.
    """
    #  reads the data member const void *
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair
    return self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl5_pair',
    )

  @_metaType_first.GET
  def _getMetaType_first(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtMetaTypePrivate::QPairVariantInterfaceImpl. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first
    address = self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl15_metaTy'
        'pe_first',
    )
    from . import QMetaType
    return QMetaType._cuteInside(address, self)

  @_metaType_second.GET
  def _getMetaType_second(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtMetaTypePrivate::QPairVariantInterfaceImpl. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second
    address = self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl16_metaTy'
        'pe_second',
    )
    from . import QMetaType
    return QMetaType._cuteInside(address, self)

  @_getFirst.GET
  def _getGetFirst(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst'.
    """
    #  reads the data member getFunc
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst
    return self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl9_getFirs'
        't',
    )

  @_getSecond.GET
  def _getGetSecond(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::getFunc
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond'.
    """
    #  reads the data member getFunc
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond
    return self.uglySide.call(
        'ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl10_getSec'
        'ond',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_metaType_first.SET
  def _setMetaType_first(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('_metaType_first', value, QMetaType)
    #  writes the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first
    self.uglySide.call(
        'ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl15_metaTy'
        'pe_first',
        self._valueOf(value),
    )

  @_metaType_second.SET
  def _setMetaType_second(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('_metaType_second', value, QMetaType)
    #  writes the data member QMetaType
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second
    self.uglySide.call(
        'ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl16_metaTy'
        'pe_second',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPairVariantInterfaceImpl:
    """
    Gives a new QtMetaTypePrivate::QPairVariantInterfaceImpl made by Qt's
    copy constructor: a C++ QtMetaTypePrivate::QPairVariantInterfaceImpl of
    its own, which Python owns, holding what this one holds.
    """
    return QPairVariantInterfaceImpl(self)

  def __deepcopy__(self, memo: dict) -> QPairVariantInterfaceImpl:
    """As '__copy__': C++ copies a QtMetaTypePrivate::QPairVariantInterfaceImpl whole."""
    return QPairVariantInterfaceImpl(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html
    """
    #  QtMetaTypePrivate::QPairVariantInterfaceImpl::
    #      QPairVariantInterfaceImpl()
    self._noteCreation(QPairVariantInterfaceImpl, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPairVariantInterfaceImpl) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl(
    const QtMetaTypePrivate::QPairVariantInterfaceImpl &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    Parameters
    ----------

    other : QPairVariantInterfaceImpl
      Passed on as a value: Qt reads the C++
      QtMetaTypePrivate::QPairVariantInterfaceImpl, which stays Python's own.
    """
    #  QtMetaTypePrivate::QPairVariantInterfaceImpl::
    #      QPairVariantInterfaceImpl(const
    #      QtMetaTypePrivate::QPairVariantInterfaceImpl &other)
    self._noteCreation(QPairVariantInterfaceImpl, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC1ERKS0_',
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

  @overload(object)
  def first(self, dataPtr: object) -> None:
    """
    Calls Qt's 'void QtMetaTypePrivate::QPairVariantInterfaceImpl::first(void
    *dataPtr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    Parameters
    ----------

    dataPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QtMetaTypePrivate::QPairVariantInterfaceImpl::first(void
    #      *dataPtr) const
    dataPtr = self._memoryOf(dataPtr, None, True)
    self.uglySide.call(
        'ritual_ZNK17QtMetaTypePrivate25QPairVariantInterfaceImpl5firstEPv',
        dataPtr[0],
    )

  @overload(object)
  def second(self, dataPtr: object) -> None:
    """
    Calls Qt's 'void
    QtMetaTypePrivate::QPairVariantInterfaceImpl::second(void *dataPtr)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetatypeprivate-qpairvariantinterfaceimpl.html

    Parameters
    ----------

    dataPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QtMetaTypePrivate::QPairVariantInterfaceImpl::second(void
    #      *dataPtr) const
    dataPtr = self._memoryOf(dataPtr, None, True)
    self.uglySide.call(
        'ritual_ZNK17QtMetaTypePrivate25QPairVariantInterfaceImpl6secondEPv',
        dataPtr[0],
    )

  @staticmethod
  def getFirstImpl(*__, **_) -> Never:
    """
    Qt's 'QtMetaTypePrivate::QPairVariantInterfaceImpl::getFirstImpl': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtMetaTypePrivate.QPairVariantInterfaceImpl.getFirstImpl' has no "
        "cute function yet. Qt's "
        "'QtMetaTypePrivate::QPairVariantInterfaceImpl::getFirstImpl': a "
        "template: a pattern and no single function.")

  @staticmethod
  def getSecondImpl(*__, **_) -> Never:
    """
    Qt's 'QtMetaTypePrivate::QPairVariantInterfaceImpl::getSecondImpl': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtMetaTypePrivate.QPairVariantInterfaceImpl.getSecondImpl' has no "
        "cute function yet. Qt's "
        "'QtMetaTypePrivate::QPairVariantInterfaceImpl::getSecondImpl': a "
        "template: a pattern and no single function.")
