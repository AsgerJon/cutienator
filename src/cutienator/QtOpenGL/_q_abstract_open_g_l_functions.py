"""
QAbstractOpenGLFunctions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext
  from . import QAbstractOpenGLFunctionsPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractOpenGLFunctions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractOpenGLFunctions: a plain Python object
  standing in front of one C++ QAbstractOpenGLFunctions.

  What exists
  -----------

  Every function of Qt's QAbstractOpenGLFunctions that has a ritual and that
  Python can call so far, 5 names in all: 'initializeOpenGLFunctions',
  'd_func', 'isInitialized', 'setOwningContext', 'owningContext'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractOpenGLFunctions that Python can read are attributes, 1 in all:
  'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractOpenGLFunctions::~QAbstractOpenGLFunctions()': the
    destructor: Python never removes a C++ QAbstractOpenGLFunctions.
  - Qt's 'const QAbstractOpenGLFunctionsPrivate
    *QAbstractOpenGLFunctions::d_func() const': takes in Python what
    'QAbstractOpenGLFunctionsPrivate *QAbstractOpenGLFunctions::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractOpenGLFunctions is created at the first use, not by
    'QAbstractOpenGLFunctions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractOpenGLFunctions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractOpenGLFunctions'

  #  A C++ QAbstractOpenGLFunctions Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractOpenGLFunctions'

  #  The functions Qt calls itself that QAbstractOpenGLFunctions is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initializeOpenGLFunctions': (
          ('_ZN24QAbstractOpenGLFunctions25initializeOpenGLFunctionsEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractOpenGLFunctions, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QAbstractOpenGLFunctionsPrivate]:
    """
    Reads Qt's data member 'QAbstractOpenGLFunctionsPrivate *
    QAbstractOpenGLFunctions::d_ptr'.
    """
    #  reads the data member QAbstractOpenGLFunctionsPrivate *
    #      QAbstractOpenGLFunctions::d_ptr
    address = self.uglySide.call(
        'ritual_get_24QAbstractOpenGLFunctions5d_ptr',
    )
    from . import QAbstractOpenGLFunctionsPrivate
    return QAbstractOpenGLFunctionsPrivate._cuteAt(address)

  def isInitialized(self) -> bool:
    """
    Calls Qt's 'bool QAbstractOpenGLFunctions::isInitialized() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctions.html#isInitialized
    """
    #  bool QAbstractOpenGLFunctions::isInitialized() const
    return self.uglySide.call(
        'ritual_ZNK24QAbstractOpenGLFunctions13isInitializedEv',
    )

  def owningContext(self) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext *QAbstractOpenGLFunctions::owningContext()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctions.html#owningContext

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QAbstractOpenGLFunctions::owningContext() const
    address = self.uglySide.call(
        'ritual_ZNK24QAbstractOpenGLFunctions13owningContextEv',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QAbstractOpenGLFunctionsPrivate) -> None:
    """
    Writes Qt's data member 'QAbstractOpenGLFunctionsPrivate *
    QAbstractOpenGLFunctions::d_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractOpenGLFunctionsPrivate
    if not isinstance(value, (QAbstractOpenGLFunctionsPrivate, NoneType)):
      raise TypeException(
          'd_ptr', value, QAbstractOpenGLFunctionsPrivate, NoneType)
    #  writes the data member QAbstractOpenGLFunctionsPrivate *
    #      QAbstractOpenGLFunctions::d_ptr
    self.uglySide.call(
        'ritual_set_24QAbstractOpenGLFunctions5d_ptr',
        self._addressOf(value),
    )

  @overload(QOpenGLContext)
  @overload(NoneType)
  def setOwningContext(self, context: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void QAbstractOpenGLFunctions::setOwningContext(const
    QOpenGLContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctions.html#setOwningContext

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOpenGLFunctions::setOwningContext(const QOpenGLContext
    #      *context)
    self.uglySide.call(
        'ritual_ZN24QAbstractOpenGLFunctions16setOwningContextEPK14QOpenGLC'
        'ontext',
        self._addressOf(context),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractOpenGLFunctions::QAbstractOpenGLFunctions()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctions.html
    """
    #  QAbstractOpenGLFunctions::QAbstractOpenGLFunctions()
    self._noteCreation(QAbstractOpenGLFunctions, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN24QAbstractOpenGLFunctionsC1Ev',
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

  def initializeOpenGLFunctions(self) -> bool:
    """
    Calls Qt's 'bool QAbstractOpenGLFunctions::initializeOpenGLFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctions.html
    """
    #  bool QAbstractOpenGLFunctions::initializeOpenGLFunctions()
    ritual = (
        'ritual_ZN24QAbstractOpenGLFunctions25initializeOpenGLFunctionsEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractOpenGLFunctions25initializeOpenGLFunctio'
          'nsEv')
    return self.uglySide.call(ritual)

  def d_func(self) -> Optional[QAbstractOpenGLFunctionsPrivate]:
    """
    Calls Qt's 'QAbstractOpenGLFunctionsPrivate
    *QAbstractOpenGLFunctions::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctions.html#d_func

    Returns
    -------

    Optional[QAbstractOpenGLFunctionsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractOpenGLFunctionsPrivate *QAbstractOpenGLFunctions::d_func()
    address = self.uglySide.call(
        'ritual_ZN24QAbstractOpenGLFunctions6d_funcEv',
    )
    from . import QAbstractOpenGLFunctionsPrivate
    return QAbstractOpenGLFunctionsPrivate._cuteAt(address)


#  Qt's 'QSet<QAbstractOpenGLFunctions *>': the set of
#  QAbstractOpenGLFunctions, which 'QSet[QAbstractOpenGLFunctions]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QAbstractOpenGLFunctions.
QSet.createSpecialization(
    QAbstractOpenGLFunctions, 'address',
    make='ritual_qset_make_QAbstractOpenGLFunctions_ptr',
    add='ritual_qset_add_QAbstractOpenGLFunctions_ptr',
    size='ritual_qset_size_QAbstractOpenGLFunctions_ptr',
    at='ritual_qset_at_QAbstractOpenGLFunctions_ptr',
    drop='ritual_qset_drop_QAbstractOpenGLFunctions_ptr',
)


#  Qt's 'QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>', which
#  'QHash[QOpenGLVersionProfile, QAbstractOpenGLFunctions]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from . import QOpenGLVersionProfile
QHash.createSpecialization(
    QOpenGLVersionProfile, QAbstractOpenGLFunctions, 'address',
    keyCrossing='value',
    make='ritual_map_make_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
    put='ritual_map_put_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
    size='ritual_map_size_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
    key='ritual_map_key_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
    value='ritual_map_value_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
    has='ritual_map_has_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
    get='ritual_map_get_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
    drop='ritual_map_drop_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr',
)
