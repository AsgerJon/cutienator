"""
QAccessibleAttributesInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  '__ugly_class__', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals, SoughtUgly
from ..QtCore import QList
from . import QAccessible

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant


class QAccessibleAttributesInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleAttributesInterface: a plain Python object
  standing in front of one C++ QAccessibleAttributesInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleAttributesInterface that has a ritual and
  that Python can call so far, 2 names in all: 'attributeKeys',
  'attributeValue'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleAttributesInterface::~QAccessibleAttributesInterface()':
    the destructor: Python never removes a C++
    QAccessibleAttributesInterface.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleAttributesInterface is created at the first use, not
    by 'QAccessibleAttributesInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleAttributesInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleAttributesInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleAttributesInterface Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleAttributesInterface'

  #  The functions Qt calls itself that QAccessibleAttributesInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'attributeKeys': (
          ('_ZNK30QAccessibleAttributesInterface13attributeKeysEv',
           ('address', 'list', 'QList|QtGui:QAccessible.Attribute'),
           ()),
      ),
      'attributeValue': (
          ('_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccess'
           'ible9AttributeE',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'enum', 'QtGui:QAccessible.Attribute'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def attributeKeys(self) -> QList[QAccessible.Attribute]:
    """
    Qt's 'QList<QAccessible::Attribute>
    QAccessibleAttributesInterface::attributeKeys() const', an abstract
    method: a class built on QAccessibleAttributesInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleattributesinterface.html#attributeKeys

    Returns
    -------

    QList[QAccessible.Attribute]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleAttributesInterface, as 'super().attributeKeys()': Qt has no
      'attributeKeys' of its own to run.
    """
    #  QList<QAccessible::Attribute>
    #      QAccessibleAttributesInterface::attributeKeys() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleAttributesInterface has no
      'attributeKeys' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs(
        'QAccessibleAttributesInterface',
        'ritual_ZNK30QAccessibleAttributesInterface13attributeKeysEv',
    )
    return QList[QAccessible.Attribute]._cuteOwning(address)

  @overload(QAccessible.Attribute)
  @AbstractCute
  def attributeValue(self, key: QAccessible.Attribute) -> QVariant:
    """
    Qt's 'QVariant
    QAccessibleAttributesInterface::attributeValue(QAccessible::Attribute
    key) const', an abstract method: a class built on
    QAccessibleAttributesInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleattributesinterface.html#attributeValue

    Parameters
    ----------

    key : QAccessible.Attribute
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleAttributesInterface, as 'super().attributeValue(key)': Qt
      has no 'attributeValue' of its own to run.
    """
    #  QVariant QAccessibleAttributesInterface::attributeValue(QAccessible::
    #      Attribute key) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleAttributesInterface has no
      'attributeValue' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs(
        'QAccessibleAttributesInterface',
        'ritual_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAcc'
        'essible9AttributeE',
        key.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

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
    'QAccessibleAttributesInterface::QAccessibleAttributesInterface()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibleattributesinterface.html
    """
    #  QAccessibleAttributesInterface::QAccessibleAttributesInterface()
    self._noteCreation(
        QAccessibleAttributesInterface, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN30QAccessibleAttributesInterfaceC1Ev',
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
