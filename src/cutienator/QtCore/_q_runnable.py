"""
QRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrunnable.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QRunnable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRunnable: a plain Python object standing in front of
  one C++ QRunnable.

  What exists
  -----------

  Every function of Qt's QRunnable that has a ritual and that Python can call
  so far, 4 names in all: 'run', 'autoDelete', 'setAutoDelete',
  'warnNullCallable'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QRunnable that Python can read are attributes, 1
  in all: 'm_autoDelete'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRunnable::~QRunnable()': the destructor: Python never removes a
    C++ QRunnable.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 3 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ QRunnable is created at the first use, not by 'QRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRunnable.
  - Each name of Qt's QRunnable that has no cute function yet, 'create',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def warnNullCallable() -> Optional[QRunnable]:
    """
    Calls Qt's 'QRunnable *QRunnable::warnNullCallable()'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#warnNullCallable

    Returns
    -------

    Optional[QRunnable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRunnable *QRunnable::warnNullCallable()
    address = Rituals.call('ritual_ZN9QRunnable16warnNullCallableEv')
    return QRunnable._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRunnable'

  #  A C++ QRunnable Python makes is of a C++ class of ours, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRunnable'

  #  The functions Qt calls itself that QRunnable is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'run': (
          ('_ZN9QRunnable3runEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRunnable, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_autoDelete = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_autoDelete.GET
  def _getM_autoDelete(self) -> bool:
    """
    Reads Qt's data member 'bool QRunnable::m_autoDelete'.
    """
    #  reads the data member bool QRunnable::m_autoDelete
    return self._callAs('QRunnable', 'ritual_get_9QRunnable12m_autoDelete')

  def autoDelete(self) -> bool:
    """
    Calls Qt's 'bool QRunnable::autoDelete() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#autoDelete
    """
    #  bool QRunnable::autoDelete() const
    return self._callAs('QRunnable', 'ritual_ZNK9QRunnable10autoDeleteEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_autoDelete.SET
  def _setM_autoDelete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRunnable::m_autoDelete'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoDelete', value, bool)
    #  writes the data member bool QRunnable::m_autoDelete
    self._callAs('QRunnable', 'ritual_set_9QRunnable12m_autoDelete', value)

  @overload(bool)
  def setAutoDelete(self, autoDelete: bool) -> None:
    """
    Calls Qt's 'void QRunnable::setAutoDelete(bool autoDelete)'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#setAutoDelete

    Parameters
    ----------

    autoDelete : bool
      Passed on as it is.
    """
    #  void QRunnable::setAutoDelete(bool autoDelete)
    self._callAs(
        'QRunnable', 'ritual_ZN9QRunnable13setAutoDeleteEb', autoDelete,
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
    Notes what was given, for Qt's 'QRunnable::QRunnable()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#QRunnable
    """
    #  QRunnable::QRunnable()
    self._noteCreation(QRunnable, lambda: Rituals.call(
        'ritual_ZN9QRunnableC1Ev',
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

  def run(self) -> None:
    """
    Calls Qt's 'void QRunnable::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#run
    """
    #  void QRunnable::run()
    self._callAs('QRunnable', 'ritual_ZN9QRunnable3runEv')

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'QRunnable::create': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QRunnable.create' has no cute function yet. Qt's "
        "'QRunnable::create': a template: a pattern and no single function.")


#  Qt's 'QList<QRunnable *>': the list of QRunnable, which 'QList[QRunnable]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QRunnable.
QList.createKind(
    QRunnable, 'address',
    make='ritual_list_make_QRunnable_ptr',
    add='ritual_list_add_QRunnable_ptr',
    size='ritual_list_size_QRunnable_ptr',
    at='ritual_list_at_QRunnable_ptr',
    drop='ritual_list_drop_QRunnable_ptr',
)
