"""
Qt3DCore::QAbstractNodeFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qabstractnodefactory_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::QAbstractNodeFactory to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractNodeFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QAbstractNodeFactory: a plain Python object
  standing in front of one C++ Qt3DCore::QAbstractNodeFactory.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAbstractNodeFactory that has a ritual and
  that Python can call so far, 3 names in all: 'createNode',
  'registerNodeFactory', 'nodeFactories'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QAbstractNodeFactory::~QAbstractNodeFactory()': the
    destructor: Python never removes a C++ Qt3DCore::QAbstractNodeFactory.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ Qt3DCore::QAbstractNodeFactory is created at the first use, not
    by 'Qt3DCore::QAbstractNodeFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAbstractNodeFactory.
  - A class of a program built on Qt3DCore::QAbstractNodeFactory writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def registerNodeFactory(factory: Optional[QAbstractNodeFactory]) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAbstractNodeFactory::registerNodeFactory(QAbstractNodeFactory
    *factory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractnodefactory.html

    Parameters
    ----------

    factory : Optional[QAbstractNodeFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAbstractNodeFactory::registerNodeFactory(
    #      QAbstractNodeFactory *factory)
    Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore20QAbstractNodeFactory19registerNodeFactoryEPS0_',
        CuteMixin._addressOf(factory),
    )

  @staticmethod
  def nodeFactories() -> QList[QAbstractNodeFactory]:
    """
    Calls Qt's 'QList<QAbstractNodeFactory *>
    Qt3DCore::QAbstractNodeFactory::nodeFactories()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractnodefactory.html#nodeFactories

    Returns
    -------

    QList[QAbstractNodeFactory]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstractNodeFactory *>
    #      Qt3DCore::QAbstractNodeFactory::nodeFactories()
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore20QAbstractNodeFactory13nodeFactoriesEv',
    )
    return QList[QAbstractNodeFactory]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAbstractNodeFactory'

  #  A C++ Qt3DCore::QAbstractNodeFactory Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAbstractNodeFactory'

  #  The functions Qt calls itself that Qt3DCore::QAbstractNodeFactory is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'createNode': (
          ('_ZN8Qt3DCore20QAbstractNodeFactory10createNodeEPKc',
           ('address', 'address', 'Qt3DCore:Qt3DCore.QNode'),
           (
               ('address', 'chars', ''),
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
    'Qt3DCore::QAbstractNodeFactory::QAbstractNodeFactory()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractnodefactory.html
    """
    #  Qt3DCore::QAbstractNodeFactory::QAbstractNodeFactory()
    self._noteCreation(QAbstractNodeFactory, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore20QAbstractNodeFactoryC1Ev',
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

  @overload(str)
  @overload(NoneType)
  @abstract
  def createNode(self, type: Optional[str]) -> Optional[Qt3DCore.QNode]:
    """
    Qt's 'QNode *Qt3DCore::QAbstractNodeFactory::createNode(const char
    *type)', an abstract method: a class built on QAbstractNodeFactory writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractnodefactory.html#createNode

    Parameters
    ----------

    type : Optional[str]
      The text Qt hands as C has it, up to its zero byte, read as UTF-8. None
      where Qt hands no text.

    Returns
    -------

    Optional[Qt3DCore.QNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """


#  Qt's 'QList<Qt3DCore::QAbstractNodeFactory *>': the list of
#  Qt3DCore::QAbstractNodeFactory, which 'QList[QAbstractNodeFactory]' gives.
#  It is made here, so that there is one as soon as there can be a
#  Qt3DCore::QAbstractNodeFactory.
QList.createSpecialization(
    QAbstractNodeFactory, 'address',
    make='ritual_list_make_Qt3DCore__QAbstractNodeFactory_ptr',
    add='ritual_list_add_Qt3DCore__QAbstractNodeFactory_ptr',
    size='ritual_list_size_Qt3DCore__QAbstractNodeFactory_ptr',
    at='ritual_list_at_Qt3DCore__QAbstractNodeFactory_ptr',
    drop='ritual_list_drop_Qt3DCore__QAbstractNodeFactory_ptr',
)
