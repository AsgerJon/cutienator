"""
QOpenGLTimeMonitor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopengltimerquery.h, Qt 6.12.0. Changes made here are lost, save
#  'waitForIntervals', 'waitForSamples', written by hand on 2026-12-06, and
#  '__ugly_class__', '__doc__', written by hand on 2026-12-22, and 'create',
#  'recordSample', 'isResultAvailable', written by hand on 2026-12-22, and
#  'waitForIntervals', 'waitForSamples', written by hand on 2026-12-22, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import GlUgly, Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLTimeMonitor(QObject):
  """
  The cute side of Qt's QOpenGLTimeMonitor: a plain Python object standing in
  front of one C++ QOpenGLTimeMonitor.

  It is built on the cute 'QObject', as Qt's QOpenGLTimeMonitor is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLTimeMonitor that has a ritual and that Python
  can call so far, 13 names in all: 'metaObject', 'tr', 'setSampleCount',
  'sampleCount', 'create', 'destroy', 'isCreated', 'objectIds',
  'recordSample', 'isResultAvailable', 'reset', 'waitForIntervals',
  'waitForSamples'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QOpenGLTimeMonitor::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QOpenGLTimeMonitor::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QOpenGLTimeMonitor::~QOpenGLTimeMonitor()': the destructor: Python
    never removes a C++ QOpenGLTimeMonitor.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QOpenGLTimeMonitor is created at the first use, not by
    'QOpenGLTimeMonitor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - What calls OpenGL raises 'RuntimeError' where 'create' has not given True
    yet, or no QOpenGLContext is current on this thread: Qt does not look at
    either.
  - 'recordSample' raises 'RuntimeError' where each of the timers has its
    sample, and 'isResultAvailable' where none has.
  - The timers go with the QOpenGLContext they were made in, and 'isCreated'
    gives False then; in another thread than the main one only where that
    context is current as it goes. Qt can remove the C++ QOpenGLTimeMonitor
    whether or not a context is current.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLTimeMonitor.
  - Qt tells when it has removed the C++ QOpenGLTimeMonitor. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's functions giving a QList<GLuint64>, 'waitForIntervals',
    'waitForSamples', are written by hand, on hand rituals copying the
    numbers into the QList<quint64> of the cute QList['quint64']: GLuint64
    is on Linux another type of C++ than quint64. Called on a time monitor
    that is not created, they raise 'RuntimeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QOpenGLTimeMonitor::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltimemonitor.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOpenGLTimeMonitor::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN18QOpenGLTimeMonitor2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLTimeMonitor'

  #  What stands for its C++ object looks whether OpenGL can be called
  #  before a function of Qt that does not; see 'GlUgly'.
  __ugly_class__ = GlUgly

  #  A C++ QOpenGLTimeMonitor Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLTimeMonitor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QOpenGLTimeMonitor::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltimemonitor.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QOpenGLTimeMonitor::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QOpenGLTimeMonitor10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sampleCount(self) -> int:
    """
    Calls Qt's 'int QOpenGLTimeMonitor::sampleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltimemonitor.html#sampleCount
    """
    #  int QOpenGLTimeMonitor::sampleCount() const
    return self.uglySide.call(
        'ritual_ZNK18QOpenGLTimeMonitor11sampleCountEv',
    )

  def isCreated(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLTimeMonitor::isCreated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltimemonitor.html#isCreated
    """
    #  bool QOpenGLTimeMonitor::isCreated() const
    return self.uglySide.call('ritual_ZNK18QOpenGLTimeMonitor9isCreatedEv')

  def objectIds(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<GLuint> QOpenGLTimeMonitor::objectIds() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltimemonitor.html#objectIds

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<GLuint> QOpenGLTimeMonitor::objectIds() const
    address = self.uglySide.call(
        'ritual_ZNK18QOpenGLTimeMonitor9objectIdsEv',
    )
    return QList['quint32']._cuteOwning(address)

  def isResultAvailable(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLTimeMonitor::isResultAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltimemonitor.html#isResultAvailable

    Raises
    ------

    RuntimeError
      No sample was recorded since 'create' or 'reset', and Qt would read
      before its timers. Or OpenGL cannot be called; see 'What to expect'.
    """
    #  bool QOpenGLTimeMonitor::isResultAvailable() const
    return self.uglySide.call(
        'ritual_ZNK18QOpenGLTimeMonitor17isResultAvailableEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setSampleCount(self, sampleCount: int) -> None:
    """
    Calls Qt's 'void QOpenGLTimeMonitor::setSampleCount(int sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltimemonitor.html#setSampleCount

    Parameters
    ----------

    sampleCount : int
      Passed on as it is.
    """
    #  void QOpenGLTimeMonitor::setSampleCount(int sampleCount)
    self.uglySide.call(
        'ritual_ZN18QOpenGLTimeMonitor14setSampleCountEi', sampleCount,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QOpenGLTimeMonitor::QOpenGLTimeMonitor(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltimemonitor.html#QOpenGLTimeMonitor

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QOpenGLTimeMonitor::QOpenGLTimeMonitor(QObject *parent)
    self._noteCreation(QOpenGLTimeMonitor, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN18QOpenGLTimeMonitorC1EP7QObject',
        self._addressOf(parent),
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

  def create(self) -> bool:
    """
    Calls Qt's 'bool QOpenGLTimeMonitor::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltimemonitor.html#create

    New timers have no samples: 'recordSample' begins with the first.

    Raises
    ------

    MemoryError
      The system has no room for the list of 'sampleCount' timers and that of
      their samples, and C++ would end the program.
    """
    #  bool QOpenGLTimeMonitor::create()
    self._roomFor(QOpenGLTimeMonitor.sampleCount(self), 8,
                  'QOpenGLTimeMonitor::create')
    return self.uglySide.call('ritual_ZN18QOpenGLTimeMonitor6createEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QOpenGLTimeMonitor::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltimemonitor.html#destroy
    """
    #  void QOpenGLTimeMonitor::destroy()
    self.uglySide.call('ritual_ZN18QOpenGLTimeMonitor7destroyEv')

  def recordSample(self) -> int:
    """
    Calls Qt's 'int QOpenGLTimeMonitor::recordSample()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltimemonitor.html#recordSample

    Returns
    -------

    int
      The place of the sample, 0 for the first since 'create' or 'reset'.

    Raises
    ------

    RuntimeError
      Every timer has its sample, and Qt would read past them; an OpenGL that
      has 'GL_EXT_timer_query' alone ends the last measurement there and
      gives the last place again. Or OpenGL cannot be called; see 'What to
      expect'.
    """
    #  int QOpenGLTimeMonitor::recordSample()
    return self.uglySide.call(
        'ritual_ZN18QOpenGLTimeMonitor12recordSampleEv',
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QOpenGLTimeMonitor::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qopengltimemonitor.html#reset
    """
    #  void QOpenGLTimeMonitor::reset()
    self.uglySide.call('ritual_ZN18QOpenGLTimeMonitor5resetEv')

  def waitForIntervals(self) -> QList['quint64']:
    """
    Calls Qt's 'QList<GLuint64> QOpenGLTimeMonitor::waitForIntervals()
    const': the time between each two samples, in nanoseconds, one fewer
    than the samples. Written by hand, on the hand ritual
    'ritual_cute_time_monitor_intervals', which copies the numbers into a
    QList<quint64>: Qt's GLuint64 is on Linux another type of C++ than
    quint64, though both are whole numbers of 64 bits.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltimemonitor.html#waitForIntervals

    Blocks, as in Qt, until OpenGL has the results; 'isResultAvailable'
    tells whether it has.

    Returns
    -------

    QList['quint64']
      A new cute list of the numbers Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      The time monitor is not created ('isCreated' gives False): Qt would
      read timers 'create' makes, and a list of minus one element. Or no
      QOpenGLContext is current on this thread.
    """
    #  QList<GLuint64> QOpenGLTimeMonitor::waitForIntervals() const
    if not QOpenGLTimeMonitor.isCreated(self):
      infoSpec = """QOpenGLTimeMonitor.waitForIntervals reads the timers
      'create' makes, in a current OpenGL context; this time monitor is not
      created."""
      raise RuntimeError(' '.join(infoSpec.split()))
    GlUgly.needContext('QOpenGLTimeMonitor.waitForIntervals')
    address = self.uglySide.call('ritual_cute_time_monitor_intervals')
    return QList['quint64']._cuteOwning(address)

  def waitForSamples(self) -> QList['quint64']:
    """
    Calls Qt's 'QList<GLuint64> QOpenGLTimeMonitor::waitForSamples()
    const': the time stamp of each sample recorded, in nanoseconds.
    Written by hand, on the hand ritual 'ritual_cute_time_monitor_samples',
    which copies the numbers into a QList<quint64>: Qt's GLuint64 is on
    Linux another type of C++ than quint64, though both are whole numbers
    of 64 bits.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengltimemonitor.html#waitForSamples

    Blocks, as in Qt, until OpenGL has the results; 'isResultAvailable'
    tells whether it has.

    Returns
    -------

    QList['quint64']
      A new cute list of the numbers Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      The time monitor is not created ('isCreated' gives False): Qt would
      ask OpenGL through functions 'create' resolves. Or no QOpenGLContext
      is current on this thread.
    """
    #  QList<GLuint64> QOpenGLTimeMonitor::waitForSamples() const
    if not QOpenGLTimeMonitor.isCreated(self):
      infoSpec = """QOpenGLTimeMonitor.waitForSamples reads the timers
      'create' makes, in a current OpenGL context; this time monitor is not
      created."""
      raise RuntimeError(' '.join(infoSpec.split()))
    GlUgly.needContext('QOpenGLTimeMonitor.waitForSamples')
    address = self.uglySide.call('ritual_cute_time_monitor_samples')
    return QList['quint64']._cuteOwning(address)
