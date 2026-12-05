"""
QMdi::Rearranger binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmdiarea_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMdi::Rearranger to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QRect
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QWidget = WAIT['QWidget']


class Rearranger(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMdi::Rearranger: a plain Python object standing in
  front of one C++ QMdi::Rearranger.

  What exists
  -----------

  Every function of Qt's QMdi::Rearranger that has a ritual and that Python
  can call so far, 2 names in all: 'rearrange', 'type'. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMdi::Rearranger::~Rearranger()': the destructor: Python never
    removes a C++ QMdi::Rearranger.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++ QMdi::Rearranger is created at the first use, not by
    'QMdi::Rearranger(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMdi::Rearranger.
  - Each name of Qt's QMdi::Rearranger that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QMdi::Rearranger, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QMdi::Rearranger::Type' of Qt, with the 3 names Qt gives in it.
    """

    RegularTiler = Kee[int](0)
    SimpleCascader = Kee[int](1)
    IconTiler = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMdi::Rearranger'

  #  A C++ QMdi::Rearranger Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMdi_Rearranger'

  #  The functions Qt calls itself that QMdi::Rearranger is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'rearrange': (
          'void QMdi::Rearranger::rearrange(QList<QWidget *> &, const '
          'QRect &) const',
      ),
  }

  #  The functions Qt calls itself that QMdi::Rearranger is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'type': (
          ('_ZNK4QMdi10Rearranger4typeEv',
           ('int', 'enum', 'QtWidgets:QMdi.Rearranger.Type'),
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

  @abstract
  def type(self) -> Type:
    """
    Qt's 'Type QMdi::Rearranger::type() const', an abstract method: a class
    built on Rearranger writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qmdi-rearranger.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QMdi::Rearranger::Rearranger()': the class is abstract, so C++
    cannot make one, and the Cute++ class does not fill in every function it
    leaves open.
    """
    raise NotImplementedError(
        "'QMdi.Rearranger.__init__' has no cute function yet. Qt's "
        "'QMdi::Rearranger::Rearranger()': the class is abstract, so C++ "
        "cannot make one, and the Cute++ class does not fill in every "
        "function it leaves open.")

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

  @overload(QList[QWidget], QRect)
  def rearrange(
      self,
      widgets: QList[QWidget],
      domain: QRect,
  ) -> QList[QWidget]:
    """
    Calls Qt's 'void QMdi::Rearranger::rearrange(QList<QWidget *> &widgets,
    const QRect &domain) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmdi-rearranger.html#rearrange

    Parameters
    ----------

    widgets : QList[QWidget]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    domain : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QList[QWidget]
      What Qt left in 'widgets', in that order.
    """
    #  void QMdi::Rearranger::rearrange(QList<QWidget *> &widgets, const
    #      QRect &domain) const
    self.uglySide.call(
        'ritual_ZNK4QMdi10Rearranger9rearrangeER5QListIP7QWidgetERK5QRect',
        self._valueOf(widgets), self._valueOf(domain),
    )
    return widgets


#  Qt's 'QList<QMdi::Rearranger *>': the list of QMdi::Rearranger, which
#  'QList[Rearranger]' gives. It is made here, so that there is one as soon
#  as there can be a QMdi::Rearranger.
QList.createSpecialization(
    Rearranger, 'address',
    make='ritual_list_make_QMdi__Rearranger_ptr',
    add='ritual_list_add_QMdi__Rearranger_ptr',
    size='ritual_list_size_QMdi__Rearranger_ptr',
    at='ritual_list_at_QMdi__Rearranger_ptr',
    drop='ritual_list_drop_QMdi__Rearranger_ptr',
)
