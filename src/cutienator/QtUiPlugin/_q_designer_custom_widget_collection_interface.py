"""
QDesignerCustomWidgetCollectionInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtUiPlugin/customwidget.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QDesignerCustomWidgetInterface


class QDesignerCustomWidgetCollectionInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerCustomWidgetCollectionInterface: a plain
  Python object standing in front of one C++
  QDesignerCustomWidgetCollectionInterface.

  What exists
  -----------

  Every function of Qt's QDesignerCustomWidgetCollectionInterface that has a
  ritual and that Python can call so far, 1 name in all: 'customWidgets'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerCustomWidgetCollectionInterface::
    ~QDesignerCustomWidgetCollectionInterface()': the destructor: Python
    never removes a C++ QDesignerCustomWidgetCollectionInterface.

  What to expect
  --------------

  - The C++ QDesignerCustomWidgetCollectionInterface is created at the first
    use, not by 'QDesignerCustomWidgetCollectionInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerCustomWidgetCollectionInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerCustomWidgetCollectionInterface'

  #  A C++ QDesignerCustomWidgetCollectionInterface Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerCustomWidgetCollectionInterface'

  #  The functions Qt calls itself that
  #  QDesignerCustomWidgetCollectionInterface is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'customWidgets': (
          ('_ZNK40QDesignerCustomWidgetCollectionInterface13customWidgetsEv',
           ('address', 'list',
            'QList|QtUiPlugin:QDesignerCustomWidgetInterface'),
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

  @AbstractCute
  def customWidgets(self) -> QList[QDesignerCustomWidgetInterface]:
    """
    Qt's 'QList<QDesignerCustomWidgetInterface *>
    QDesignerCustomWidgetCollectionInterface::customWidgets() const', an
    abstract method: a class built on
    QDesignerCustomWidgetCollectionInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercustomwidgetcollectioninterface.html

    Returns
    -------

    QList[QDesignerCustomWidgetInterface]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerCustomWidgetCollectionInterface, as 'super().customWidgets()':
      Qt has no 'customWidgets' of its own to run.
    """
    #  QList<QDesignerCustomWidgetInterface *>
    #      QDesignerCustomWidgetCollectionInterface::customWidgets() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerCustomWidgetCollectionInterface has no
      'customWidgets' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK40QDesignerCustomWidgetCollectionInterface13customWidget'
        'sEv',
    )
    from . import QDesignerCustomWidgetInterface
    return QList[QDesignerCustomWidgetInterface]._cuteOwning(address)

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
    'QDesignerCustomWidgetCollectionInterface::
    QDesignerCustomWidgetCollectionInterface()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignercustomwidgetcollectioninterface.html
    """
    #  QDesignerCustomWidgetCollectionInterface::
    #      QDesignerCustomWidgetCollectionInterface()
    self._noteCreation(
        QDesignerCustomWidgetCollectionInterface, lambda: Rituals.callFrom(
            'QtUiPlugin',
            'ritual_ZN40QDesignerCustomWidgetCollectionInterfaceC1Ev',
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
