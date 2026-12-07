"""
QRhiVertexInputLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost,
#  save 'setAttributes', 'setBindings', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Iterable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDebug
  from . import QRhiVertexInputAttribute, QRhiVertexInputBinding
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QRhiVertexInputLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiVertexInputLayout: a plain Python object standing
  in front of one C++ QRhiVertexInputLayout.

  C++ hands a QRhiVertexInputLayout around as a copy, so every C++
  QRhiVertexInputLayout behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiVertexInputLayout that has a ritual and that
  Python can call so far, 13 names in all: 'setBindings', 'cbeginBindings',
  'cendBindings', 'bindingAt', 'bindingCount', 'setAttributes',
  'cbeginAttributes', 'cendAttributes', 'attributeAt', 'attributeCount',
  '__eq__', '__ne__', '__rlshift__'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QRhiVertexInputLayout::setBindings(std::
    initializer_list<QRhiVertexInputBinding> list)': its ritual is not
    called: 'setBindings' takes one iterable of Python for this form too,
    by the ritual written by hand.
  - Qt's 'void QRhiVertexInputLayout::setAttributes(std::
    initializer_list<QRhiVertexInputAttribute> list)': its ritual is not
    called: 'setAttributes' takes one iterable of Python for this form too,
    by the ritual written by hand.
  - Qt's 'QRhiVertexInputLayout::~QRhiVertexInputLayout()': the destructor:
    Python removes its C++ QRhiVertexInputLayout by it, and has no other use
    for it.

  What has no ritual
  ------------------

  None of the 18 functions Qt declares: its 2 templates, 'setBindings' and
  'setAttributes', have a ritual written by hand each.

  What to expect
  --------------

  - The C++ QRhiVertexInputLayout is created at the first use, not by
    'QRhiVertexInputLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVertexInputLayout back gives a copy the ritual
    made for Python, in a new cute QRhiVertexInputLayout.
  - Qt's templates taking a pair of iterators, 'setBindings' and
    'setAttributes', are written by hand: the pair is one iterable of
    Python, as 'setBindings(first, last)' is 'setBindings([a, b])', and the
    list in braces of C++ is called the same way. What is no iterable, or
    holds anything but objects of the class Qt takes, is refused with
    'TypeException' and never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVertexInputLayout'

  #  Qt's '~QRhiVertexInputLayout()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiVertexInputLayout behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QRhiVertexInputLayoutD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def cbeginBindings(self) -> Optional[QRhiVertexInputBinding]:
    """
    Calls Qt's 'const QRhiVertexInputBinding
    *QRhiVertexInputLayout::cbeginBindings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#cbeginBindings

    Returns
    -------

    Optional[QRhiVertexInputBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiVertexInputBinding *QRhiVertexInputLayout::cbeginBindings()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout14cbeginBindingsEv',
    )
    from . import QRhiVertexInputBinding
    return QRhiVertexInputBinding._cuteAt(address)

  def cendBindings(self) -> Optional[QRhiVertexInputBinding]:
    """
    Calls Qt's 'const QRhiVertexInputBinding
    *QRhiVertexInputLayout::cendBindings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#cendBindings

    Returns
    -------

    Optional[QRhiVertexInputBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiVertexInputBinding *QRhiVertexInputLayout::cendBindings()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout12cendBindingsEv',
    )
    from . import QRhiVertexInputBinding
    return QRhiVertexInputBinding._cuteAt(address)

  @overload(int)
  def bindingAt(self, index: int) -> Optional[QRhiVertexInputBinding]:
    """
    Calls Qt's 'const QRhiVertexInputBinding
    *QRhiVertexInputLayout::bindingAt(qsizetype index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#bindingAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiVertexInputBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiVertexInputBinding
    #      *QRhiVertexInputLayout::bindingAt(qsizetype index) const
    address = self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout9bindingAtEx', index,
    )
    from . import QRhiVertexInputBinding
    return QRhiVertexInputBinding._cuteAt(address)

  def bindingCount(self) -> int:
    """
    Calls Qt's 'qsizetype QRhiVertexInputLayout::bindingCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#bindingCount
    """
    #  qsizetype QRhiVertexInputLayout::bindingCount() const
    return self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout12bindingCountEv',
    )

  def cbeginAttributes(self) -> Optional[QRhiVertexInputAttribute]:
    """
    Calls Qt's 'const QRhiVertexInputAttribute
    *QRhiVertexInputLayout::cbeginAttributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#cbeginAttributes

    Returns
    -------

    Optional[QRhiVertexInputAttribute]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiVertexInputAttribute
    #      *QRhiVertexInputLayout::cbeginAttributes() const
    address = self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout16cbeginAttributesEv',
    )
    from . import QRhiVertexInputAttribute
    return QRhiVertexInputAttribute._cuteAt(address)

  def cendAttributes(self) -> Optional[QRhiVertexInputAttribute]:
    """
    Calls Qt's 'const QRhiVertexInputAttribute
    *QRhiVertexInputLayout::cendAttributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#cendAttributes

    Returns
    -------

    Optional[QRhiVertexInputAttribute]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiVertexInputAttribute
    #      *QRhiVertexInputLayout::cendAttributes() const
    address = self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout14cendAttributesEv',
    )
    from . import QRhiVertexInputAttribute
    return QRhiVertexInputAttribute._cuteAt(address)

  @overload(int)
  def attributeAt(self, index: int) -> Optional[QRhiVertexInputAttribute]:
    """
    Calls Qt's 'const QRhiVertexInputAttribute
    *QRhiVertexInputLayout::attributeAt(qsizetype index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#attributeAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiVertexInputAttribute]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiVertexInputAttribute
    #      *QRhiVertexInputLayout::attributeAt(qsizetype index) const
    address = self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout11attributeAtEx', index,
    )
    from . import QRhiVertexInputAttribute
    return QRhiVertexInputAttribute._cuteAt(address)

  def attributeCount(self) -> int:
    """
    Calls Qt's 'qsizetype QRhiVertexInputLayout::attributeCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#attributeCount
    """
    #  qsizetype QRhiVertexInputLayout::attributeCount() const
    return self.uglySide.call(
        'ritual_ZNK21QRhiVertexInputLayout14attributeCountEv',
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

  def __copy__(self) -> QRhiVertexInputLayout:
    """
    Gives a new QRhiVertexInputLayout made by Qt's copy constructor: a C++
    QRhiVertexInputLayout of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiVertexInputLayout(self)

  def __deepcopy__(self, memo: dict) -> QRhiVertexInputLayout:
    """As '__copy__': C++ copies a QRhiVertexInputLayout whole."""
    return QRhiVertexInputLayout(self)

  @overload(THIS)
  def __eq__(self, b: QRhiVertexInputLayout) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiVertexInputLayout &a, const
    QRhiVertexInputLayout &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#operator==

    Parameters
    ----------

    b : QRhiVertexInputLayout
      Passed on as a value: Qt reads the C++ QRhiVertexInputLayout, which
      stays Python's own.
    """
    #  bool operator==(const QRhiVertexInputLayout &a, const
    #      QRhiVertexInputLayout &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK21QRhiVertexInputLayoutS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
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
  def __ne__(self, b: QRhiVertexInputLayout) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiVertexInputLayout &a, const
    QRhiVertexInputLayout &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#operator!=

    Parameters
    ----------

    b : QRhiVertexInputLayout
      Passed on as a value: Qt reads the C++ QRhiVertexInputLayout, which
      stays Python's own.
    """
    #  bool operator!=(const QRhiVertexInputLayout &a, const
    #      QRhiVertexInputLayout &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK21QRhiVertexInputLayoutS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QRhiVertexInputLayout
    &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#operator<<

    Parameters
    ----------

    a0 : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug a0, const QRhiVertexInputLayout &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_Zls6QDebugRK21QRhiVertexInputLayout',
        CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVertexInputLayout::QRhiVertexInputLayout()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#QRhiVertexInputLayout
    """
    #  QRhiVertexInputLayout::QRhiVertexInputLayout()
    self._noteCreation(QRhiVertexInputLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QRhiVertexInputLayoutC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVertexInputLayout) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVertexInputLayout::QRhiVertexInputLayout(const QRhiVertexInputLayout
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#QRhiVertexInputLayout

    Parameters
    ----------

    other : QRhiVertexInputLayout
      Passed on as a value: Qt reads the C++ QRhiVertexInputLayout, which
      stays Python's own.
    """
    #  QRhiVertexInputLayout::QRhiVertexInputLayout(const
    #      QRhiVertexInputLayout &other)
    self._noteCreation(QRhiVertexInputLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QRhiVertexInputLayoutC1ERKS_',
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

  def setAttributes(self, list: Iterable[QRhiVertexInputAttribute]) -> None:
    """
    Sets the attributes of the layout, as Qt's template 'void
    QRhiVertexInputLayout::setAttributes<InputIterator>(InputIterator
    first, InputIterator last)' and Qt's 'void
    QRhiVertexInputLayout::setAttributes(std::
    initializer_list<QRhiVertexInputAttribute> list)': the pair of
    iterators and the list in braces of C++ are one iterable of Python, as
    'setAttributes([first, second])'. Written by hand: a ritual written by
    hand runs Qt's template over the objects, and Qt keeps a copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#setAttributes

    Parameters
    ----------

    list : Iterable[QRhiVertexInputAttribute]
      A list, a tuple, a generator or any other iterable of Python, holding
      QRhiVertexInputAttribute objects and nothing else. An empty one
      leaves the layout without attributes.

    Raises
    ------

    TypeException
      'list' is no iterable, or holds something that is no
      QRhiVertexInputAttribute. Nothing reaches C++ then, and the layout
      keeps what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.waitaminute import TypeException
    from . import QRhiVertexInputAttribute
    try:
      iterator = iter(list)
    except TypeError as typeError:
      raise TypeException('list', list, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiVertexInputAttribute):
        raise TypeException(
            'list[%d]' % index, item, QRhiVertexInputAttribute)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_set_vertex_attributes',
        ctypes.addressof(array), len(items),
    )

  def setBindings(self, list: Iterable[QRhiVertexInputBinding]) -> None:
    """
    Sets the bindings of the layout, as Qt's template 'void
    QRhiVertexInputLayout::setBindings<InputIterator>(InputIterator first,
    InputIterator last)' and Qt's 'void
    QRhiVertexInputLayout::setBindings(std::
    initializer_list<QRhiVertexInputBinding> list)': the pair of iterators
    and the list in braces of C++ are one iterable of Python, as
    'setBindings([first, second])'. Written by hand: a ritual written by
    hand runs Qt's template over the objects, and Qt keeps a copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivertexinputlayout.html#setBindings

    Parameters
    ----------

    list : Iterable[QRhiVertexInputBinding]
      A list, a tuple, a generator or any other iterable of Python, holding
      QRhiVertexInputBinding objects and nothing else. An empty one leaves
      the layout without bindings.

    Raises
    ------

    TypeException
      'list' is no iterable, or holds something that is no
      QRhiVertexInputBinding. Nothing reaches C++ then, and the layout
      keeps what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.waitaminute import TypeException
    from . import QRhiVertexInputBinding
    try:
      iterator = iter(list)
    except TypeError as typeError:
      raise TypeException('list', list, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiVertexInputBinding):
        raise TypeException(
            'list[%d]' % index, item, QRhiVertexInputBinding)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_set_vertex_bindings',
        ctypes.addressof(array), len(items),
    )
