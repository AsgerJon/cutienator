"""
QDesignerTaskMenuExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/taskmenu.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QAction


class QDesignerTaskMenuExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerTaskMenuExtension: a plain Python object
  standing in front of one C++ QDesignerTaskMenuExtension.

  What exists
  -----------

  Every function of Qt's QDesignerTaskMenuExtension that has a ritual and
  that Python can call so far, 2 names in all: 'preferredEditAction',
  'taskActions'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerTaskMenuExtension::~QDesignerTaskMenuExtension()': the
    destructor: Python never removes a C++ QDesignerTaskMenuExtension.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerTaskMenuExtension is created at the first use, not by
    'QDesignerTaskMenuExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerTaskMenuExtension.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerTaskMenuExtension'

  #  A C++ QDesignerTaskMenuExtension Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerTaskMenuExtension'

  #  The functions Qt calls itself that QDesignerTaskMenuExtension is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'preferredEditAction': (
          ('_ZNK26QDesignerTaskMenuExtension19preferredEditActionEv',
           ('address', 'address', 'QtGui:QAction'),
           ()),
      ),
      'taskActions': (
          ('_ZNK26QDesignerTaskMenuExtension11taskActionsEv',
           ('address', 'list', 'QList|QtGui:QAction'),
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

  def preferredEditAction(self) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QDesignerTaskMenuExtension::preferredEditAction()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignertaskmenuextension.html

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QDesignerTaskMenuExtension::preferredEditAction() const
    ritual = 'ritual_ZNK26QDesignerTaskMenuExtension19preferredEditActionEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QDesignerTaskMenuExtension19preferredEditActionE'
          'v')
    address = self.uglySide.call(ritual)
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @AbstractCute
  def taskActions(self) -> QList[QAction]:
    """
    Qt's 'QList<QAction *> QDesignerTaskMenuExtension::taskActions() const',
    an abstract method: a class built on QDesignerTaskMenuExtension writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignertaskmenuextension.html#taskActions

    Returns
    -------

    QList[QAction]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerTaskMenuExtension, as 'super().taskActions()': Qt has no
      'taskActions' of its own to run.
    """
    #  QList<QAction *> QDesignerTaskMenuExtension::taskActions() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerTaskMenuExtension has no 'taskActions'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK26QDesignerTaskMenuExtension11taskActionsEv',
    )
    from ..QtGui import QAction
    return QList[QAction]._cuteOwning(address)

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
    'QDesignerTaskMenuExtension::QDesignerTaskMenuExtension()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignertaskmenuextension.html
    """
    #  QDesignerTaskMenuExtension::QDesignerTaskMenuExtension()
    self._noteCreation(QDesignerTaskMenuExtension, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN26QDesignerTaskMenuExtensionC1Ev',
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
