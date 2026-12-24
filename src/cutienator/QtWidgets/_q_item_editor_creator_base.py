"""
QItemEditorCreatorBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qitemeditorfactory.h, Qt 6.12.0. Changes made here are lost,
#  save '__held_by_factory__', written by hand on 2026-12-24, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QItemEditorCreatorBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QItemEditorCreatorBase: a plain Python object
  standing in front of one C++ QItemEditorCreatorBase.

  What exists
  -----------

  Every function of Qt's QItemEditorCreatorBase that has a ritual and that
  Python can call so far, 2 names in all: 'createWidget',
  'valuePropertyName'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QItemEditorCreatorBase::~QItemEditorCreatorBase()': the destructor:
    Python never removes a C++ QItemEditorCreatorBase.

  What to expect
  --------------

  - The C++ QItemEditorCreatorBase is created at the first use, not by
    'QItemEditorCreatorBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QItemEditorCreatorBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QItemEditorCreatorBase'
  #  The Ugly of the QItemEditorFactory that has it, by a weak reference, and
  #  removes it; see 'QItemEditorFactory.registerEditor'.
  __held_by_factory__ = None  # type: Optional[weakref.ref]

  #  A C++ QItemEditorCreatorBase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QItemEditorCreatorBase'

  #  The functions Qt calls itself that QItemEditorCreatorBase is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createWidget': (
          ('_ZNK22QItemEditorCreatorBase12createWidgetEP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'valuePropertyName': (
          ('_ZNK22QItemEditorCreatorBase17valuePropertyNameEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def createWidget(self, parent: Optional[QWidget]) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QItemEditorCreatorBase::createWidget(QWidget *parent)
    const', an abstract method: a class built on QItemEditorCreatorBase
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorcreatorbase.html#createWidget

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QItemEditorCreatorBase, as 'super().createWidget(parent)': Qt has no
      'createWidget' of its own to run.
    """
    #  QWidget *QItemEditorCreatorBase::createWidget(QWidget *parent) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QItemEditorCreatorBase has no 'createWidget' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK22QItemEditorCreatorBase12createWidgetEP7QWidget',
        self._addressOf(parent),
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @AbstractCute
  def valuePropertyName(self) -> QByteArray:
    """
    Qt's 'QByteArray QItemEditorCreatorBase::valuePropertyName() const', an
    abstract method: a class built on QItemEditorCreatorBase writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorcreatorbase.html#valuePropertyName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QItemEditorCreatorBase, as 'super().valuePropertyName()': Qt has no
      'valuePropertyName' of its own to run.
    """
    #  QByteArray QItemEditorCreatorBase::valuePropertyName() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QItemEditorCreatorBase has no 'valuePropertyName'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK22QItemEditorCreatorBase17valuePropertyNameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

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
    'QItemEditorCreatorBase::QItemEditorCreatorBase()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorcreatorbase.html#QItemEditorCreatorBase
    """
    #  QItemEditorCreatorBase::QItemEditorCreatorBase()
    self._noteCreation(QItemEditorCreatorBase, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QItemEditorCreatorBaseC1Ev',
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


#  Qt's 'QHash<int, QItemEditorCreatorBase *>', which 'QHash[int,
#  QItemEditorCreatorBase]' gives. It is completed here, in the file of the
#  class whose rituals it has.
QHash.createSpecialization(
    int, QItemEditorCreatorBase, 'address',
    make='ritual_map_make_QHash_int_QItemEditorCreatorBase_ptr',
    put='ritual_map_put_QHash_int_QItemEditorCreatorBase_ptr',
    size='ritual_map_size_QHash_int_QItemEditorCreatorBase_ptr',
    key='ritual_map_key_QHash_int_QItemEditorCreatorBase_ptr',
    value='ritual_map_value_QHash_int_QItemEditorCreatorBase_ptr',
    has='ritual_map_has_QHash_int_QItemEditorCreatorBase_ptr',
    get='ritual_map_get_QHash_int_QItemEditorCreatorBase_ptr',
    drop='ritual_map_drop_QHash_int_QItemEditorCreatorBase_ptr',
)
