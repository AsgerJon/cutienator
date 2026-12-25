"""
QtSharedPointer::ExternalRefCountData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsharedpointer_impl.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-07, and 'destroy', written by hand
#  on 2026-12-25, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ...cute import CuteMixin, CuteNum, MetaCute, WAIT
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from .. import QObject, Qt
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ExternalRefCountData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtSharedPointer::ExternalRefCountData: a plain Python
  object standing in front of one C++ QtSharedPointer::ExternalRefCountData.

  What exists
  -----------

  Every function of Qt's QtSharedPointer::ExternalRefCountData that has a
  ritual and that Python can call so far, 4 names in all: 'destroy',
  'getAndRef', 'setQObjectShared', 'checkQObjectShared'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtSharedPointer::ExternalRefCountData that Python can read are
  attributes, 1 in all: 'destroyer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtSharedPointer::ExternalRefCountData::~ExternalRefCountData()':
    the destructor: Python never removes a C++
    QtSharedPointer::ExternalRefCountData.
  - Qt's 'void *QtSharedPointer::ExternalRefCountData::operator
    new(std::size_t a0, void *ptr)': an operator Python has no name for.
  - Qt's 'void QtSharedPointer::ExternalRefCountData::operator delete(void
    *ptr)': an operator Python has no name for.
  - Qt's 'void QtSharedPointer::ExternalRefCountData::operator delete(void
    *a0, void *a1)': an operator Python has no name for.
  - Qt's 'writes the data member DestroyerFn
    QtSharedPointer::ExternalRefCountData::destroyer': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 13 functions Qt declares: 2 takes any number of arguments; 1
  forbidden.

  What to expect
  --------------

  - The C++ QtSharedPointer::ExternalRefCountData is created at the first
    use, not by 'QtSharedPointer::ExternalRefCountData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtSharedPointer::ExternalRefCountData,
    one it makes included. In C++ the last QSharedPointer or QWeakPointer
    holding one removes it, by its counts; Python has none to hand it to,
    so one Python makes stays until the program ends. Removing it while
    its counts are not 0 would fail Qt's own checks.
  - Its constructors are written by hand: the class keeps 'new' to
    itself, and the rituals make one as Qt's own 'getAndRef' does, by
    the global 'operator new' and Qt's placement 'new'. A destroyer is
    the address of a function of C, as 'destroyer' reads it, or None.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def getAndRef(obj: Optional[QObject]) -> Optional[ExternalRefCountData]:
    """
    Calls Qt's 'ExternalRefCountData
    *QtSharedPointer::ExternalRefCountData::getAndRef(const QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-externalrefcountdata.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[ExternalRefCountData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExternalRefCountData
    #      *QtSharedPointer::ExternalRefCountData::getAndRef(const QObject
    #      *a0)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN15QtSharedPointer20ExternalRefCountData9getAndRefEPK7QObj'
        'ect',
        CuteMixin._addressOf(obj),
    )
    return ExternalRefCountData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtSharedPointer::ExternalRefCountData'

  #  Qt's '~QtSharedPointer::ExternalRefCountData()'. C++ cannot copy the
  #  class, and nothing of Qt takes one over, so Python owns the C++
  #  QtSharedPointer::ExternalRefCountData behind a cute one a program made,
  #  and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN15QtSharedPointer20ExternalRefCountDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtSharedPointer::ExternalRefCountData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  destroyer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @destroyer.GET
  def _getDestroyer(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtSharedPointer::ExternalRefCountData::DestroyerFn
    QtSharedPointer::ExternalRefCountData::destroyer'.
    """
    #  reads the data member DestroyerFn
    #      QtSharedPointer::ExternalRefCountData::destroyer
    return self.uglySide.call(
        'ritual_get_15QtSharedPointer20ExternalRefCountData9destroyer',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, bool)
  @overload(NoneType, bool)
  def setQObjectShared(self, a0: Optional[QObject], enable: bool) -> None:
    """
    Calls Qt's 'void
    QtSharedPointer::ExternalRefCountData::setQObjectShared(const QObject
    *a0, bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-externalrefcountdata.html

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    enable : bool
      Passed on as it is.
    """
    #  void QtSharedPointer::ExternalRefCountData::setQObjectShared(const
    #      QObject *a0, bool enable)
    self.uglySide.call(
        'ritual_ZN15QtSharedPointer20ExternalRefCountData16setQObjectShared'
        'EPK7QObjectb',
        self._addressOf(a0), enable,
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

  @overload(int)
  @overload(NoneType)
  def __init__(self, d: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QtSharedPointer::ExternalRefCountData::ExternalRefCountData(DestroyerFn
    d)', which is called at the first use: both counts are 1, and 'destroy'
    calls 'd' with the address of this C++ object. Written by hand on
    2026-12-07: the class keeps 'new' to itself, so the ritual makes one by
    the global 'operator new' and Qt's placement 'new', as Qt's own
    'getAndRef' does.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-externalrefcountdata.html

    Parameters
    ----------

    d : Optional[int]
      The address of a function of C taking the address of an
      ExternalRefCountData and giving nothing, as 'destroyer' reads it, or
      as 'ctypes.cast(function, ctypes.c_void_p).value' gives it for a
      function 'ctypes.CFUNCTYPE' makes; that function is to be kept by
      the program as long as this object may call it. None, or 0, is
      passed on as no function, as C++ takes 'nullptr': 'destroy' then
      crashes, as in C++.

    Raises
    ------

    TypeException
      'd' is a bool: Qt takes no truth value as a function.

    OverflowError
      'd' is below 0 or above the largest address of the machine.
    """
    import ctypes
    from worktoy.waitaminute import TypeException
    if isinstance(d, bool):
      raise TypeException('d', d, int, NoneType)
    if d is not None and not 0 <= d < 2 ** (8 * ctypes.sizeof(
        ctypes.c_void_p)):
      infoSpec = """An address is a whole number from 0 to %d, but
      received %d."""
      info = infoSpec % (2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1, d)
      raise OverflowError(' '.join(info.split()))
    #  QtSharedPointer::ExternalRefCountData::ExternalRefCountData(
    #      DestroyerFn d)
    self._noteCreation(ExternalRefCountData, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN15QtSharedPointer20ExternalRefCountDataC2EPFvPS0_E',
        d or None,
    ))

  @overload(CuteNum)
  def __init__(self, a0: Qt.Initialization) -> None:
    """
    Notes what was given, for Qt's
    'QtSharedPointer::ExternalRefCountData::ExternalRefCountData(Qt::
    Initialization a0)', which is called at the first use: Qt sets
    nothing, so the counts and 'destroyer' hold what the memory held.
    Written by hand on 2026-12-07: the class keeps 'new' to itself, so the
    ritual makes one by the global 'operator new' and Qt's placement
    'new', as Qt's own 'getAndRef' does. The signature names every enum,
    as the file brings in no 'Qt' of its own; any other enum than
    'Qt.Initialization' is refused here, as C++ refuses it.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-externalrefcountdata.html

    Parameters
    ----------

    a0 : Qt.Initialization
      'Qt.Initialization.Uninitialized', passed on as its number.

    Raises
    ------

    TypeException
      'a0' is a member of another enum than 'Qt.Initialization'.
    """
    from worktoy.waitaminute import TypeException
    from .. import Qt
    if not isinstance(a0, Qt.Initialization):
      raise TypeException('a0', a0, Qt.Initialization)
    #  QtSharedPointer::ExternalRefCountData::ExternalRefCountData(Qt::
    #      Initialization a0)
    self._noteCreation(ExternalRefCountData, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN15QtSharedPointer20ExternalRefCountDataC2EN2Qt14Initiali'
        'zationE',
        a0.value,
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QtSharedPointer::ExternalRefCountData::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-externalrefcountdata.html#destroy

    Raises
    ------

    ValueError
      It names no destroyer: C++ calls the address 0 (by hand on 2026-12-25,
      the ledger's P324).
    """
    if not self._getDestroyer():
      raise ValueError('This ExternalRefCountData names no destroyer: '
                       'there is nothing to call.')
    #  void QtSharedPointer::ExternalRefCountData::destroy()
    self.uglySide.call(
        'ritual_ZN15QtSharedPointer20ExternalRefCountData7destroyEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def checkQObjectShared(self, a0: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QtSharedPointer::ExternalRefCountData::checkQObjectShared(const QObject
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtsharedpointer-externalrefcountdata.html

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtSharedPointer::ExternalRefCountData::checkQObjectShared(const
    #      QObject *a0)
    self.uglySide.call(
        'ritual_ZN15QtSharedPointer20ExternalRefCountData18checkQObjectShar'
        'edEPK7QObject',
        self._addressOf(a0),
    )
