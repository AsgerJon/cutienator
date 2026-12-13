"""
QOpcUaContentFilterElement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuacontentfilterelement.h, Qt 6.12.0. Changes made here are
#  lost, save 'filterOperandsRef', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QOpcUaAttributeOperand, QOpcUaElementOperand
  from . import QOpcUaLiteralOperand, QOpcUaSimpleAttributeOperand
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaAttributeOperand = WAIT['QOpcUaAttributeOperand']
  QOpcUaElementOperand = WAIT['QOpcUaElementOperand']
  QOpcUaLiteralOperand = WAIT['QOpcUaLiteralOperand']
  QOpcUaSimpleAttributeOperand = WAIT['QOpcUaSimpleAttributeOperand']
  QVariant = WAIT['QVariant']


class QOpcUaContentFilterElement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaContentFilterElement: a plain Python object
  standing in front of one C++ QOpcUaContentFilterElement.

  C++ hands a QOpcUaContentFilterElement around as a copy, so every C++
  QOpcUaContentFilterElement behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpcUaContentFilterElement that has a ritual and
  that Python can call so far, 8 names in all: '__lshift__',
  'filterOperator', 'setFilterOperator', 'filterOperands',
  'setFilterOperands', '__eq__', '__ne__', 'filterOperandsRef'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaContentFilterElement
    &QOpcUaContentFilterElement::operator=(const QOpcUaContentFilterElement
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QVariant QOpcUaContentFilterElement::operator QVariant() const': an
    operator Python has no name for.
  - Qt's 'QOpcUaContentFilterElement::~QOpcUaContentFilterElement()': the
    destructor: Python removes its C++ QOpcUaContentFilterElement by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QOpcUaContentFilterElement is created at the first use, not by
    'QOpcUaContentFilterElement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaContentFilterElement back gives a copy the
    ritual made for Python, in a new cute QOpcUaContentFilterElement.
  - Qt's 'filterOperandsRef' is written by hand: it gives the cute
    'QList[QVariant]' standing for the list this object holds, not a copy,
    and a change made through it changes this object, as C++'s reference
    does. As in C++, it is the list this object holds at the call: Qt
    shares what a copy of this object holds until one of the two is
    changed, so a list asked for before this object was copied and then
    changed stands for what the copy holds, and must not be used once the
    copy is gone.
  """

  #  The enums Qt writes inside QOpcUaContentFilterElement, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class FilterOperator(CuteNum):
    """
    The enum 'QOpcUaContentFilterElement::FilterOperator' of Qt, with the 18
    names Qt gives in it.
    """

    Equals = Kee[int](0)
    IsNull = Kee[int](1)
    GreaterThan = Kee[int](2)
    LessThan = Kee[int](3)
    GreaterThanOrEqual = Kee[int](4)
    LessThanOrEqual = Kee[int](5)
    Like = Kee[int](6)
    Not = Kee[int](7)
    Between = Kee[int](8)
    InList = Kee[int](9)
    And = Kee[int](10)
    Or = Kee[int](11)
    Cast = Kee[int](12)
    InView = Kee[int](13)
    OfType = Kee[int](14)
    RelatedTo = Kee[int](15)
    BitwiseAnd = Kee[int](16)
    BitwiseOr = Kee[int](17)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaContentFilterElement'

  #  Qt's '~QOpcUaContentFilterElement()'. Naming it makes this a value
  #  class: Python owns every C++ QOpcUaContentFilterElement behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QOpcUaContentFilterElementD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def filterOperator(self) -> FilterOperator:
    """
    Calls Qt's 'QOpcUaContentFilterElement::FilterOperator
    QOpcUaContentFilterElement::filterOperator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#filterOperator

    Returns
    -------

    FilterOperator
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FilterOperator(number)'
      gives.
    """
    #  QOpcUaContentFilterElement::FilterOperator
    #      QOpcUaContentFilterElement::filterOperator() const
    return QOpcUaContentFilterElement.FilterOperator(self.uglySide.call(
        'ritual_ZNK26QOpcUaContentFilterElement14filterOperatorEv',
    ))

  def filterOperands(self) -> QList[QVariant]:
    """
    Calls Qt's 'QList<QVariant> QOpcUaContentFilterElement::filterOperands()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#filterOperands

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QVariant> QOpcUaContentFilterElement::filterOperands() const
    address = self.uglySide.call(
        'ritual_ZNK26QOpcUaContentFilterElement14filterOperandsEv',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(FilterOperator)
  def setFilterOperator(self, filterOperator: FilterOperator) -> None:
    """
    Calls Qt's 'void QOpcUaContentFilterElement::setFilterOperator(
    QOpcUaContentFilterElement::FilterOperator filterOperator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#setFilterOperator

    Parameters
    ----------

    filterOperator : FilterOperator
      Passed on as its number.
    """
    #  void QOpcUaContentFilterElement::setFilterOperator(
    #      QOpcUaContentFilterElement::FilterOperator filterOperator)
    self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElement17setFilterOperatorENS_14Filt'
        'erOperatorE',
        filterOperator.value,
    )

  @overload(QList[QVariant])
  def setFilterOperands(self, filterOperands: QList[QVariant]) -> None:
    """
    Calls Qt's 'void QOpcUaContentFilterElement::setFilterOperands(const
    QList<QVariant> &filterOperands)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#setFilterOperands

    Parameters
    ----------

    filterOperands : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOpcUaContentFilterElement::setFilterOperands(const
    #      QList<QVariant> &filterOperands)
    self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElement17setFilterOperandsERK5QListI'
        '8QVariantE',
        self._valueOf(filterOperands),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaContentFilterElement:
    """
    Gives a new QOpcUaContentFilterElement made by Qt's copy constructor: a
    C++ QOpcUaContentFilterElement of its own, which Python owns, holding
    what this one holds.
    """
    return QOpcUaContentFilterElement(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaContentFilterElement:
    """As '__copy__': C++ copies a QOpcUaContentFilterElement whole."""
    return QOpcUaContentFilterElement(self)

  @overload(FilterOperator)
  def __lshift__(
      self,
      op: FilterOperator,
  ) -> Optional[QOpcUaContentFilterElement]:
    """
    Calls Qt's 'QOpcUaContentFilterElement
    &QOpcUaContentFilterElement::operator<<(FilterOperator op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#operator<<

    Parameters
    ----------

    op : FilterOperator
      Passed on as its number.

    Returns
    -------

    Optional[QOpcUaContentFilterElement]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(FilterOperator op)
    address = self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElementlsENS_14FilterOperatorE',
        op.value,
    )
    return QOpcUaContentFilterElement._cuteAt(address)

  @overload(QOpcUaSimpleAttributeOperand)
  def __lshift__(
      self,
      op: QOpcUaSimpleAttributeOperand,
  ) -> Optional[QOpcUaContentFilterElement]:
    """
    Calls Qt's 'QOpcUaContentFilterElement
    &QOpcUaContentFilterElement::operator<<(const
    QOpcUaSimpleAttributeOperand &op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#operator<<

    Parameters
    ----------

    op : QOpcUaSimpleAttributeOperand
      Passed on as a value: Qt reads the C++ QOpcUaSimpleAttributeOperand,
      which stays Python's own.

    Returns
    -------

    Optional[QOpcUaContentFilterElement]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const
    #      QOpcUaSimpleAttributeOperand &op)
    address = self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElementlsERK28QOpcUaSimpleAttributeO'
        'perand',
        self._valueOf(op),
    )
    return QOpcUaContentFilterElement._cuteAt(address)

  @overload(QOpcUaAttributeOperand)
  def __lshift__(
      self,
      op: QOpcUaAttributeOperand,
  ) -> Optional[QOpcUaContentFilterElement]:
    """
    Calls Qt's 'QOpcUaContentFilterElement
    &QOpcUaContentFilterElement::operator<<(const QOpcUaAttributeOperand
    &op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#operator<<

    Parameters
    ----------

    op : QOpcUaAttributeOperand
      Passed on as a value: Qt reads the C++ QOpcUaAttributeOperand, which
      stays Python's own.

    Returns
    -------

    Optional[QOpcUaContentFilterElement]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const
    #      QOpcUaAttributeOperand &op)
    address = self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElementlsERK22QOpcUaAttributeOperand',
        self._valueOf(op),
    )
    return QOpcUaContentFilterElement._cuteAt(address)

  @overload(QOpcUaLiteralOperand)
  def __lshift__(
      self,
      op: QOpcUaLiteralOperand,
  ) -> Optional[QOpcUaContentFilterElement]:
    """
    Calls Qt's 'QOpcUaContentFilterElement
    &QOpcUaContentFilterElement::operator<<(const QOpcUaLiteralOperand &op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#operator<<

    Parameters
    ----------

    op : QOpcUaLiteralOperand
      Passed on as a value: Qt reads the C++ QOpcUaLiteralOperand, which
      stays Python's own.

    Returns
    -------

    Optional[QOpcUaContentFilterElement]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const QOpcUaLiteralOperand
    #      &op)
    address = self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElementlsERK20QOpcUaLiteralOperand',
        self._valueOf(op),
    )
    return QOpcUaContentFilterElement._cuteAt(address)

  @overload(QOpcUaElementOperand)
  def __lshift__(
      self,
      op: QOpcUaElementOperand,
  ) -> Optional[QOpcUaContentFilterElement]:
    """
    Calls Qt's 'QOpcUaContentFilterElement
    &QOpcUaContentFilterElement::operator<<(const QOpcUaElementOperand &op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#operator<<

    Parameters
    ----------

    op : QOpcUaElementOperand
      Passed on as a value: Qt reads the C++ QOpcUaElementOperand, which
      stays Python's own.

    Returns
    -------

    Optional[QOpcUaContentFilterElement]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const QOpcUaElementOperand
    #      &op)
    address = self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElementlsERK20QOpcUaElementOperand',
        self._valueOf(op),
    )
    return QOpcUaContentFilterElement._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QOpcUaContentFilterElement) -> bool:
    """
    Calls Qt's 'bool operator==(const QOpcUaContentFilterElement &lhs, const
    QOpcUaContentFilterElement &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#operator==

    Parameters
    ----------

    rhs : QOpcUaContentFilterElement
      Passed on as a value: Qt reads the C++ QOpcUaContentFilterElement,
      which stays Python's own.
    """
    #  bool operator==(const QOpcUaContentFilterElement &lhs, const
    #      QOpcUaContentFilterElement &rhs)
    return Rituals.callFrom(
        'QtOpcUa', 'ritual_ZeqRK26QOpcUaContentFilterElementS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QOpcUaContentFilterElement) -> bool:
    """
    Calls Qt's 'bool operator!=(const QOpcUaContentFilterElement &lhs, const
    QOpcUaContentFilterElement &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#operator!=

    Parameters
    ----------

    rhs : QOpcUaContentFilterElement
      Passed on as a value: Qt reads the C++ QOpcUaContentFilterElement,
      which stays Python's own.
    """
    #  bool operator!=(const QOpcUaContentFilterElement &lhs, const
    #      QOpcUaContentFilterElement &rhs)
    return Rituals.callFrom(
        'QtOpcUa', 'ritual_ZneRK26QOpcUaContentFilterElementS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    'QOpcUaContentFilterElement::QOpcUaContentFilterElement()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html
    """
    #  QOpcUaContentFilterElement::QOpcUaContentFilterElement()
    self._noteCreation(QOpcUaContentFilterElement, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN26QOpcUaContentFilterElementC1Ev',
    ))

  @overload(THIS)
  def __init__(self, rhs: QOpcUaContentFilterElement) -> None:
    """
    Calls Qt's 'QOpcUaContentFilterElement::QOpcUaContentFilterElement(const
    QOpcUaContentFilterElement &a0)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html

    Parameters
    ----------

    rhs : QOpcUaContentFilterElement
      Passed on as a value: Qt reads the C++ QOpcUaContentFilterElement,
      which stays Python's own.
    """
    #  QOpcUaContentFilterElement::QOpcUaContentFilterElement(const
    #      QOpcUaContentFilterElement &a0)
    self._noteCreation(QOpcUaContentFilterElement, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN26QOpcUaContentFilterElementC1ERKS_',
        self._valueOf(rhs),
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

  def filterOperandsRef(self) -> QList[QVariant]:
    """
    Calls Qt's 'QList<QVariant>
    &QOpcUaContentFilterElement::filterOperandsRef()'. Written by hand on
    2026-12-07: Qt gives the list this object holds, not a copy, and so
    does this function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelement.html#filterOperandsRef

    Returns
    -------

    QList[QVariant]
      The cute list standing for the list this QOpcUaContentFilterElement
      holds itself: a change made through it, as 'append', changes this
      QOpcUaContentFilterElement, as in C++. It keeps this object alive
      while it is held, and Python never removes the C++ list.
    """
    #  QList<QVariant> &QOpcUaContentFilterElement::filterOperandsRef()
    address = self.uglySide.call(
        'ritual_ZN26QOpcUaContentFilterElement17filterOperandsRefEv',
    )
    return QList[QVariant]._cuteInside(address, self)


#  Qt's 'QList<QOpcUaContentFilterElement>': the list of
#  QOpcUaContentFilterElement, which 'QList[QOpcUaContentFilterElement]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QOpcUaContentFilterElement.
QList.createSpecialization(
    QOpcUaContentFilterElement, 'value',
    make='ritual_list_make_QOpcUaContentFilterElement',
    add='ritual_list_add_QOpcUaContentFilterElement',
    size='ritual_list_size_QOpcUaContentFilterElement',
    at='ritual_list_at_QOpcUaContentFilterElement',
    drop='ritual_list_drop_QOpcUaContentFilterElement',
)
