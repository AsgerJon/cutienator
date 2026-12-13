"""
QDesignerOptionsPageInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractoptionspage.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerOptionsPageInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerOptionsPageInterface: a plain Python object
  standing in front of one C++ QDesignerOptionsPageInterface.

  What exists
  -----------

  Every function of Qt's QDesignerOptionsPageInterface that has a ritual and
  that Python can call so far, 4 names in all: 'name', 'createPage', 'apply',
  'finish'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDesignerOptionsPageInterface::~QDesignerOptionsPageInterface()':
    the destructor: Python never removes a C++ QDesignerOptionsPageInterface.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDesignerOptionsPageInterface is created at the first use, not by
    'QDesignerOptionsPageInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerOptionsPageInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerOptionsPageInterface'

  #  A C++ QDesignerOptionsPageInterface Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerOptionsPageInterface'

  #  The functions Qt calls itself that QDesignerOptionsPageInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'name': (
          ('_ZNK29QDesignerOptionsPageInterface4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'createPage': (
          ('_ZN29QDesignerOptionsPageInterface10createPageEP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'apply': (
          ('_ZN29QDesignerOptionsPageInterface5applyEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'finish': (
          ('_ZN29QDesignerOptionsPageInterface6finishEv',
           ('nothing', 'nothing', ''),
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
  def name(self) -> str:
    """
    Qt's 'QString QDesignerOptionsPageInterface::name() const', an abstract
    method: a class built on QDesignerOptionsPageInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigneroptionspageinterface.html#name

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerOptionsPageInterface, as 'super().name()': Qt has no 'name' of
      its own to run.
    """
    #  QString QDesignerOptionsPageInterface::name() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerOptionsPageInterface has no 'name' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QDesignerOptionsPageInterface4nameEv',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDesignerOptionsPageInterface::QDesignerOptionsPageInterface()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigneroptionspageinterface.html
    """
    #  QDesignerOptionsPageInterface::QDesignerOptionsPageInterface()
    self._noteCreation(
        QDesignerOptionsPageInterface, lambda: Rituals.callFrom(
            'QtDesigner', 'ritual_ZN29QDesignerOptionsPageInterfaceC1Ev',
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

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def createPage(self, parent: Optional[QWidget]) -> Optional[QWidget]:
    """
    Qt's 'QWidget *QDesignerOptionsPageInterface::createPage(QWidget
    *parent)', an abstract method: a class built on
    QDesignerOptionsPageInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigneroptionspageinterface.html#createPage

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
      QDesignerOptionsPageInterface, as 'super().createPage(parent)': Qt has
      no 'createPage' of its own to run.
    """
    #  QWidget *QDesignerOptionsPageInterface::createPage(QWidget *parent)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerOptionsPageInterface has no 'createPage'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN29QDesignerOptionsPageInterface10createPageEP7QWidget',
        self._addressOf(parent),
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @AbstractCute
  def apply(self) -> None:
    """
    Qt's 'void QDesignerOptionsPageInterface::apply()', an abstract method: a
    class built on QDesignerOptionsPageInterface writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigneroptionspageinterface.html#apply

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerOptionsPageInterface, as 'super().apply()': Qt has no 'apply'
      of its own to run.
    """
    #  void QDesignerOptionsPageInterface::apply()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerOptionsPageInterface has no 'apply' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN29QDesignerOptionsPageInterface5applyEv')

  @AbstractCute
  def finish(self) -> None:
    """
    Qt's 'void QDesignerOptionsPageInterface::finish()', an abstract method:
    a class built on QDesignerOptionsPageInterface writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigneroptionspageinterface.html#finish

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerOptionsPageInterface, as 'super().finish()': Qt has no
      'finish' of its own to run.
    """
    #  void QDesignerOptionsPageInterface::finish()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerOptionsPageInterface has no 'finish' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN29QDesignerOptionsPageInterface6finishEv')


#  Qt's 'QList<QDesignerOptionsPageInterface *>': the list of
#  QDesignerOptionsPageInterface, which
#  'QList[QDesignerOptionsPageInterface]' gives. It is made here, so that
#  there is one as soon as there can be a QDesignerOptionsPageInterface.
QList.createSpecialization(
    QDesignerOptionsPageInterface, 'address',
    make='ritual_list_make_QDesignerOptionsPageInterface_ptr',
    add='ritual_list_add_QDesignerOptionsPageInterface_ptr',
    size='ritual_list_size_QDesignerOptionsPageInterface_ptr',
    at='ritual_list_at_QDesignerOptionsPageInterface_ptr',
    drop='ritual_list_drop_QDesignerOptionsPageInterface_ptr',
)
