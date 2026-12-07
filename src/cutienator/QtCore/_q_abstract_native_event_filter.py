"""
QAbstractNativeEventFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractnativeeventfilter.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', 'nativeEventFilter', '__take_ritual__',
#  '__virtual_functions__', written by hand on 2026-12-07 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QAbstractNativeEventFilter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractNativeEventFilter: a plain Python object
  standing in front of one C++ QAbstractNativeEventFilter.

  What exists
  -----------

  Every function of Qt's QAbstractNativeEventFilter that has a ritual and
  that Python can call so far, 1 name in all: 'nativeEventFilter'. It can be
  made from Python; see '__init__'. The data members of Qt's
  QAbstractNativeEventFilter that Python can read are attributes, 1 in all:
  'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractNativeEventFilter::~QAbstractNativeEventFilter()': the
    destructor: Python never removes a C++ QAbstractNativeEventFilter.
  - Qt's 'writes the data member QAbstractNativeEventFilterPrivate *
    QAbstractNativeEventFilter::d': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractNativeEventFilter is created at the first use, not by
    'QAbstractNativeEventFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractNativeEventFilter.
  - A class of a program built on QAbstractNativeEventFilter writes
    'nativeEventFilter', worktoy's abstract method, and Qt calls what it
    wrote: an event dispatcher, or the application, it is installed in
    hands it each native event. Keep the object for as long as it is
    installed.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractNativeEventFilter'

  #  A C++ QAbstractNativeEventFilter Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'. Written by hand on 2026-12-07.
  __take_ritual__ = 'ritual_take_QAbstractNativeEventFilter'

  #  The functions Qt calls itself that QAbstractNativeEventFilter is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes. Written by hand on 2026-12-07:
  #  the message is raw memory, 'memory', and the result a number Qt takes
  #  back through its address, 'number given back', of the type of C 'long
  #  long' that 'qintptr' is: no argument, given back after the answer, in
  #  the shape of QWidget.nativeEvent.
  __virtual_functions__ = {
      'nativeEventFilter': (
          ('_ZN26QAbstractNativeEventFilter17nativeEventFilterERK10QByteArr'
           'ayPvPx',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'memory', ''),
               ('address', 'number given back', 'long long'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractNativeEventFilter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QAbstractNativeEventFilterPrivate *
    QAbstractNativeEventFilter::d'.
    """
    #  reads the data member QAbstractNativeEventFilterPrivate *
    #      QAbstractNativeEventFilter::d
    return self.uglySide.call('ritual_get_26QAbstractNativeEventFilter1d')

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
    'QAbstractNativeEventFilter::QAbstractNativeEventFilter()', which is
    called at the first use. Written by hand on 2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnativeeventfilter.html

    QAbstractNativeEventFilter has an abstract method, 'nativeEventFilter',
    so worktoy refuses 'QAbstractNativeEventFilter()' itself with
    'MissingImplementation': only an object of a class built on it that
    writes 'nativeEventFilter' is made, and the C++ object of a Cute++
    class calls that 'nativeEventFilter'.
    """
    #  QAbstractNativeEventFilter::QAbstractNativeEventFilter()
    self._noteCreation(QAbstractNativeEventFilter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QAbstractNativeEventFilterC1Ev'))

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

  #  Written with 'object' alone: a signature naming the waiting
  #  QByteArray would hide the declaration from worktoy's 'ABCMeta' as
  #  the class is made, and no object would be refused.
  @overload(object, object)
  @abstract
  def nativeEventFilter(
      self,
      eventType: QByteArray,
      message: Optional[int],
  ) -> Tuple[bool, int]:
    """
    Qt's 'bool QAbstractNativeEventFilter::nativeEventFilter(const
    QByteArray &eventType, void *message, qintptr *result)', an abstract
    method: every class built on QAbstractNativeEventFilter writes it, and
    only an object of such a class is made, as worktoy's '@abstract' and
    'ABCMeta' hold it. Written by hand on 2026-12-07.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnativeeventfilter.html#nativeEventFilter

    Qt calls it with each native event of the system it is installed for,
    and gives the event to no one else when it gives True. It gives back
    whether to stop the event, and then the result Qt hands on where the
    system asks for one, as '(True, 0)', in the shape of
    'QWidget.nativeEvent': Qt's 'qintptr *result' is no argument.

    Parameters
    ----------

    eventType : QByteArray
      The kind of the event, as b'xcb_generic_event_t': Qt's own, for the
      call alone. Keep a copy, 'QByteArray(eventType)', in its place.

    message : Optional[int]
      The address of the event, a whole number, as the system made it, as
      'ctypes.c_void_p' holds it. None where Qt hands no address.

    Returns
    -------

    Tuple[bool, int]
      Whether to stop the event, and the result, written where Qt keeps
      its result, and nowhere where Qt hands no place for it. A result C++
      cannot hold in a 'qintptr' is refused with 'OverflowError'.
    """


#  Qt's 'QList<QAbstractNativeEventFilter *>': the list of
#  QAbstractNativeEventFilter, which 'QList[QAbstractNativeEventFilter]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QAbstractNativeEventFilter.
QList.createSpecialization(
    QAbstractNativeEventFilter, 'address',
    make='ritual_list_make_QAbstractNativeEventFilter_ptr',
    add='ritual_list_add_QAbstractNativeEventFilter_ptr',
    size='ritual_list_size_QAbstractNativeEventFilter_ptr',
    at='ritual_list_at_QAbstractNativeEventFilter_ptr',
    drop='ritual_list_drop_QAbstractNativeEventFilter_ptr',
)
