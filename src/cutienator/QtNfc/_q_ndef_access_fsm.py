"""
QNdefAccessFsm binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/6.12.0/QtNfc/private/qndefaccessfsm_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QNdefAccessFsm to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray
  from . import QNdefMessage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QNdefMessage = WAIT['QNdefMessage']


class QNdefAccessFsm(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNdefAccessFsm: a plain Python object standing in
  front of one C++ QNdefAccessFsm.

  What exists
  -----------

  Every function of Qt's QNdefAccessFsm that has a ritual and that Python can
  call so far, 4 names in all: 'provideResponse', 'detectNdefSupport',
  'readMessages', 'writeMessages'. None can be made from Python: one comes
  out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNdefAccessFsm::~QNdefAccessFsm()': the destructor: Python never
    removes a C++ QNdefAccessFsm.
  - Qt's 'QByteArray QNdefAccessFsm::getCommand(Action &nextAction)': names
    'QNdefAccessFsm::Action', which has no cute class yet.
  - Qt's 'QNdefMessage QNdefAccessFsm::getMessage(Action &nextAction)': names
    'QNdefAccessFsm::Action', which has no cute class yet.

  What has no ritual
  ------------------

  5 of the 12 functions Qt declares: 4 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the C++ class of ours does not fill in every
  function it leaves open.

  What to expect
  --------------

  - The C++ QNdefAccessFsm is created at the first use, not by
    'QNdefAccessFsm(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNdefAccessFsm.
  - Each name of Qt's QNdefAccessFsm that has no cute function yet,
    '__init__', 'getCommand', 'getMessage', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QNdefAccessFsm, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Action(CuteNum):
    """
    The enum 'QNdefAccessFsm::Action' of Qt, with the 6 names Qt gives in it.
    """

    Done = Kee[int](0)
    Failed = Kee[int](1)
    GetMessage = Kee[int](2)
    Unexpected = Kee[int](3)
    SendCommand = Kee[int](4)
    ProvideResponse = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNdefAccessFsm'

  #  A C++ QNdefAccessFsm Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNdefAccessFsm'

  #  The functions Qt calls itself that QNdefAccessFsm is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'getCommand': (
          'QByteArray QNdefAccessFsm::getCommand(Action &)',
      ),
      'getMessage': (
          'QNdefMessage QNdefAccessFsm::getMessage(Action &)',
      ),
      'writeMessages': (
          'Action QNdefAccessFsm::writeMessages(const QList<QNdefMessage> '
          '&)',
      ),
  }

  #  The functions Qt calls itself that QNdefAccessFsm is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'provideResponse': (
          ('_ZN14QNdefAccessFsm15provideResponseERK10QByteArray',
           ('int', 'enum', 'QtNfc:QNdefAccessFsm.Action'),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'detectNdefSupport': (
          ('_ZN14QNdefAccessFsm17detectNdefSupportEv',
           ('int', 'enum', 'QtNfc:QNdefAccessFsm.Action'),
           ()),
      ),
      'readMessages': (
          ('_ZN14QNdefAccessFsm12readMessagesEv',
           ('int', 'enum', 'QtNfc:QNdefAccessFsm.Action'),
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
    Qt's 'QNdefAccessFsm::QNdefAccessFsm()': the class is abstract, so C++
    cannot make one, and the C++ class of ours does not fill in every
    function it leaves open.
    """
    raise NotImplementedError(
        "'QNdefAccessFsm.__init__' has no cute function yet. Qt's "
        "'QNdefAccessFsm::QNdefAccessFsm()': the class is abstract, so C++ "
        "cannot make one, and the C++ class of ours does not fill in every "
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

  @overload(QByteArray)
  def provideResponse(self, response: QByteArray) -> Action:
    """
    Calls Qt's 'Action QNdefAccessFsm::provideResponse(const QByteArray
    &response)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefaccessfsm.html#provideResponse

    Parameters
    ----------

    response : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Action(number)' gives.
    """
    #  Action QNdefAccessFsm::provideResponse(const QByteArray &response)
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN14QNdefAccessFsm15provideResponseERK10QByteArray',
        self._valueOf(response),
    ))

  def detectNdefSupport(self) -> Action:
    """
    Calls Qt's 'Action QNdefAccessFsm::detectNdefSupport()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qndefaccessfsm.html#detectNdefSupport

    Returns
    -------

    Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Action(number)' gives.
    """
    #  Action QNdefAccessFsm::detectNdefSupport()
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN14QNdefAccessFsm17detectNdefSupportEv',
    ))

  def readMessages(self) -> Action:
    """
    Calls Qt's 'Action QNdefAccessFsm::readMessages()'.

    Qt's own words: https://doc.qt.io/qt-6/qndefaccessfsm.html#readMessages

    Returns
    -------

    Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Action(number)' gives.
    """
    #  Action QNdefAccessFsm::readMessages()
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN14QNdefAccessFsm12readMessagesEv',
    ))

  @overload(QList[QNdefMessage])
  def writeMessages(self, messages: QList[QNdefMessage]) -> Action:
    """
    Calls Qt's 'Action QNdefAccessFsm::writeMessages(const
    QList<QNdefMessage> &messages)'.

    Qt's own words: https://doc.qt.io/qt-6/qndefaccessfsm.html#writeMessages

    Parameters
    ----------

    messages : QList[QNdefMessage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Action
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Action(number)' gives.
    """
    #  Action QNdefAccessFsm::writeMessages(const QList<QNdefMessage>
    #      &messages)
    return QNdefAccessFsm.Action(self.uglySide.call(
        'ritual_ZN14QNdefAccessFsm13writeMessagesERK5QListI12QNdefMessageE',
        self._valueOf(messages),
    ))

  @staticmethod
  def getCommand(*__, **_) -> Never:
    """
    Qt's 'QByteArray QNdefAccessFsm::getCommand(Action &nextAction)': names
    'QNdefAccessFsm::Action', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QNdefAccessFsm.getCommand' has no cute function yet. Qt's "
        "'QByteArray QNdefAccessFsm::getCommand(Action &nextAction)': names "
        "'QNdefAccessFsm::Action', which has no cute class yet.")

  @staticmethod
  def getMessage(*__, **_) -> Never:
    """
    Qt's 'QNdefMessage QNdefAccessFsm::getMessage(Action &nextAction)': names
    'QNdefAccessFsm::Action', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QNdefAccessFsm.getMessage' has no cute function yet. Qt's "
        "'QNdefMessage QNdefAccessFsm::getMessage(Action &nextAction)': "
        "names 'QNdefAccessFsm::Action', which has no cute class yet.")
