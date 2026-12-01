"""
QNativeInterface::Private::QEGLIntegration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformopenglcontext.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEGLIntegration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::Private::QEGLIntegration: a plain
  Python object standing in front of one C++
  QNativeInterface::Private::QEGLIntegration.

  What exists
  -----------

  Every function of Qt's QNativeInterface::Private::QEGLIntegration that has
  a ritual and that Python can call so far, 1 name in all:
  'createOpenGLContext'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::Private::QEGLIntegration::~QEGLIntegration()':
    the destructor: Python never removes a C++
    QNativeInterface::Private::QEGLIntegration.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::Private::QEGLIntegration is created at the
    first use, not by 'QNativeInterface::Private::QEGLIntegration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::Private::QEGLIntegration.
  """

  #  The classes Qt writes inside QNativeInterface::Private::QEGLIntegration,
  #  each a class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QNativeInterface::Private::QEGLIntegration::TypeInfo: a plain Python
    object standing in front of one C++
    QNativeInterface::Private::QEGLIntegration::TypeInfo.

    C++ hands a QNativeInterface::Private::QEGLIntegration::TypeInfo around
    as a copy, so every C++
    QNativeInterface::Private::QEGLIntegration::TypeInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::Private::QEGLIntegration::TypeInfo
    yet. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QNativeInterface::Private::QEGLIntegration::TypeInfo::~TypeInfo()':
      the destructor: Python removes its C++
      QNativeInterface::Private::QEGLIntegration::TypeInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QNativeInterface::Private::QEGLIntegration::TypeInfo is created
      at the first use, not by
      'QNativeInterface::Private::QEGLIntegration::TypeInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QNativeInterface::Private::QEGLIntegration::TypeInfo back gives a copy
      the ritual made for Python, in a new cute
      QNativeInterface::Private::QEGLIntegration::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::Private::QEGLIntegration::TypeInfo'

    #  Qt's '~QNativeInterface::Private::QEGLIntegration::TypeInfo()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QNativeInterface::Private::QEGLIntegration::TypeInfo behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface7Private15QEGLIntegration8TypeInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::Private::QEGLIntegration::TypeInfo made
      by Qt's copy constructor: a C++
      QNativeInterface::Private::QEGLIntegration::TypeInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QEGLIntegration.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::Private::QEGLIntegration::TypeInfo whole."""
      return QEGLIntegration.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::Private::QEGLIntegration::TypeInfo::TypeInfo()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-private-qeglintegration-typeinfo.html
      """
      #  QNativeInterface::Private::QEGLIntegration::TypeInfo::TypeInfo()
      self._noteCreation(QEGLIntegration.TypeInfo, lambda: Rituals.call(
          'ritual_ZN16QNativeInterface7Private15QEGLIntegration8TypeInfoC1E'
          'v',
      ))

    @overload(THIS)
    def __init__(self, other: QEGLIntegration.TypeInfo) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::Private::QEGLIntegration::TypeInfo::TypeInfo(const
      QNativeInterface::Private::QEGLIntegration::TypeInfo &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-private-qeglintegration-typeinfo.html

      Parameters
      ----------

      other : QEGLIntegration.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::Private::QEGLIntegration::TypeInfo, which stays
        Python's own.
      """
      #  QNativeInterface::Private::QEGLIntegration::TypeInfo::TypeInfo(const
      #      QNativeInterface::Private::QEGLIntegration::TypeInfo &other)
      self._noteCreation(QEGLIntegration.TypeInfo, lambda: Rituals.call(
          'ritual_ZN16QNativeInterface7Private15QEGLIntegration8TypeInfoC1E'
          'RKS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::Private::QEGLIntegration'

  #  A C++ QNativeInterface::Private::QEGLIntegration Python makes is of a
  #  C++ class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_Private_QEGLIntegration'

  #  The functions Qt calls itself that
  #  QNativeInterface::Private::QEGLIntegration is the first to declare and
  #  that cannot be handed to Python yet, each as Qt declares it. A class of
  #  a program that writes one of them anew is refused, since Qt would never
  #  call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'createOpenGLContext': (
          'QOpenGLContext '
          '*QNativeInterface::Private::QEGLIntegration::createOpenGLContext'
          '(EGLContext, EGLDisplay, QOpenGLContext *) const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(object, object, QOpenGLContext)
  @overload(object, object, NoneType)
  def createOpenGLContext(
      self,
      context: object,
      display: object,
      shareContext: Optional[QOpenGLContext],
  ) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext
    *QNativeInterface::Private::QEGLIntegration::createOpenGLContext(
    EGLContext context, EGLDisplay display, QOpenGLContext *shareContext)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qeglintegration.html

    Parameters
    ----------

    context : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    display : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    shareContext : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext
    #      *QNativeInterface::Private::QEGLIntegration::createOpenGLContext(
    #      EGLContext context, EGLDisplay display, QOpenGLContext
    #      *shareContext) const
    context = self._memoryOf(context, None, True)
    display = self._memoryOf(display, None, True)
    address = self.uglySide.call(
        'ritual_ZNK16QNativeInterface7Private15QEGLIntegration19createOpenG'
        'LContextEPvS2_P14QOpenGLContext',
        context[0], display[0], self._addressOf(shareContext),
    )
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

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
    'QNativeInterface::Private::QEGLIntegration::QEGLIntegration()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-private-qeglintegration.html
    """
    #  QNativeInterface::Private::QEGLIntegration::QEGLIntegration()
    self._noteCreation(QEGLIntegration, lambda: Rituals.call(
        'ritual_ZN16QNativeInterface7Private15QEGLIntegrationC1Ev',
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
