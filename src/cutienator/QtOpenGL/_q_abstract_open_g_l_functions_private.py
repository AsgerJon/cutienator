"""
QAbstractOpenGLFunctionsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
#  lost, save 'functionsBackend', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QOpenGLContext
  from . import QAbstractOpenGLFunctions
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractOpenGLFunctions = WAIT['QAbstractOpenGLFunctions']
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractOpenGLFunctionsPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractOpenGLFunctionsPrivate: a plain Python
  object standing in front of one C++ QAbstractOpenGLFunctionsPrivate.

  C++ hands a QAbstractOpenGLFunctionsPrivate around as a copy, so every C++
  QAbstractOpenGLFunctionsPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QAbstractOpenGLFunctionsPrivate that has a ritual
  and that Python can call so far, 4 names in all: 'insertExternalFunctions',
  'removeExternalFunctions', 'get', 'functionsBackend'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QAbstractOpenGLFunctionsPrivate that Python can read are attributes, 2 in
  all: 'owningContext', 'initialized'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QAbstractOpenGLFunctionsPrivate::~QAbstractOpenGLFunctionsPrivate()':
    the destructor: Python removes its C++ QAbstractOpenGLFunctionsPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAbstractOpenGLFunctionsPrivate is created at the first use, not
    by 'QAbstractOpenGLFunctionsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstractOpenGLFunctionsPrivate back gives a copy the
    ritual made for Python, in a new cute QAbstractOpenGLFunctionsPrivate.
  - Qt's 'functionsBackend', which Qt's library has no name for, is
    written by hand, on a hand ritual with Qt's code copied from Qt's
    source (the function, and the 'init()' of each backend it makes):
    'QAbstractOpenGLFunctionsPrivate.functionsBackend(context,
    QOpenGLVersionFunctionsBackend.Version.OpenGL_3_3_Core)' gives the
    cute QOpenGLFunctions_3_3_CoreBackend the context keeps, which holds
    the context. A context that is no QOpenGLContext and a version that
    is no member are refused with 'TypeException',
    'OpenGLVersionBackendCount' with 'ValueError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGLContext, QAbstractOpenGLFunctions)
  @overload(QOpenGLContext, NoneType)
  @overload(NoneType, QAbstractOpenGLFunctions)
  @overload(NoneType, NoneType)
  def insertExternalFunctions(
      context: Optional[QOpenGLContext],
      f: Optional[QAbstractOpenGLFunctions],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOpenGLFunctionsPrivate::insertExternalFunctions(QOpenGLContext
    *context, QAbstractOpenGLFunctions *f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctionsprivate.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QAbstractOpenGLFunctions]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOpenGLFunctionsPrivate::insertExternalFunctions(
    #      QOpenGLContext *context, QAbstractOpenGLFunctions *f)
    Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN31QAbstractOpenGLFunctionsPrivate23insertExternalFunction'
        'sEP14QOpenGLContextP24QAbstractOpenGLFunctions',
        CuteMixin._addressOf(context), CuteMixin._addressOf(f),
    )

  @staticmethod
  @overload(QOpenGLContext, QAbstractOpenGLFunctions)
  @overload(QOpenGLContext, NoneType)
  @overload(NoneType, QAbstractOpenGLFunctions)
  @overload(NoneType, NoneType)
  def removeExternalFunctions(
      context: Optional[QOpenGLContext],
      f: Optional[QAbstractOpenGLFunctions],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOpenGLFunctionsPrivate::removeExternalFunctions(QOpenGLContext
    *context, QAbstractOpenGLFunctions *f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctionsprivate.html

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QAbstractOpenGLFunctions]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOpenGLFunctionsPrivate::removeExternalFunctions(
    #      QOpenGLContext *context, QAbstractOpenGLFunctions *f)
    Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN31QAbstractOpenGLFunctionsPrivate23removeExternalFunction'
        'sEP14QOpenGLContextP24QAbstractOpenGLFunctions',
        CuteMixin._addressOf(context), CuteMixin._addressOf(f),
    )

  @staticmethod
  @overload(QAbstractOpenGLFunctions)
  @overload(NoneType)
  def get(
      q: Optional[QAbstractOpenGLFunctions],
  ) -> Optional[QAbstractOpenGLFunctionsPrivate]:
    """
    Calls Qt's 'QAbstractOpenGLFunctionsPrivate
    *QAbstractOpenGLFunctionsPrivate::get(QAbstractOpenGLFunctions *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctionsprivate.html#get

    Parameters
    ----------

    q : Optional[QAbstractOpenGLFunctions]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAbstractOpenGLFunctionsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractOpenGLFunctionsPrivate
    #      *QAbstractOpenGLFunctionsPrivate::get(QAbstractOpenGLFunctions *q)
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN31QAbstractOpenGLFunctionsPrivate3getEP24QAbstractOpenGLF'
        'unctions',
        CuteMixin._addressOf(q),
    )
    return QAbstractOpenGLFunctionsPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractOpenGLFunctionsPrivate'

  #  Qt's '~QAbstractOpenGLFunctionsPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QAbstractOpenGLFunctionsPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QAbstractOpenGLFunctionsPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractOpenGLFunctionsPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  owningContext = Field()
  initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @owningContext.GET
  def _getOwningContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QAbstractOpenGLFunctionsPrivate::owningContext'.
    """
    #  reads the data member QOpenGLContext *
    #      QAbstractOpenGLFunctionsPrivate::owningContext
    address = self.uglySide.call(
        'ritual_get_31QAbstractOpenGLFunctionsPrivate13owningContext',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @initialized.GET
  def _getInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractOpenGLFunctionsPrivate::initialized'.
    """
    #  reads the data member bool
    #      QAbstractOpenGLFunctionsPrivate::initialized
    return self.uglySide.call(
        'ritual_get_31QAbstractOpenGLFunctionsPrivate11initialized',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @owningContext.SET
  def _setOwningContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QAbstractOpenGLFunctionsPrivate::owningContext'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('owningContext', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QAbstractOpenGLFunctionsPrivate::owningContext
    self.uglySide.call(
        'ritual_set_31QAbstractOpenGLFunctionsPrivate13owningContext',
        self._addressOf(value),
    )

  @initialized.SET
  def _setInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractOpenGLFunctionsPrivate::initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initialized', value, bool)
    #  writes the data member bool
    #      QAbstractOpenGLFunctionsPrivate::initialized
    self.uglySide.call(
        'ritual_set_31QAbstractOpenGLFunctionsPrivate11initialized', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstractOpenGLFunctionsPrivate:
    """
    Gives a new QAbstractOpenGLFunctionsPrivate made by Qt's copy
    constructor: a C++ QAbstractOpenGLFunctionsPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QAbstractOpenGLFunctionsPrivate(self)

  def __deepcopy__(self, memo: dict) -> QAbstractOpenGLFunctionsPrivate:
    """As '__copy__': C++ copies a QAbstractOpenGLFunctionsPrivate whole."""
    return QAbstractOpenGLFunctionsPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractOpenGLFunctionsPrivate::QAbstractOpenGLFunctionsPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctionsprivate.html
    """
    #  QAbstractOpenGLFunctionsPrivate::QAbstractOpenGLFunctionsPrivate()
    self._noteCreation(
        QAbstractOpenGLFunctionsPrivate, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN31QAbstractOpenGLFunctionsPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAbstractOpenGLFunctionsPrivate) -> None:
    """
    Calls Qt's
    'QAbstractOpenGLFunctionsPrivate::QAbstractOpenGLFunctionsPrivate(const
    QAbstractOpenGLFunctionsPrivate &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctionsprivate.html

    Parameters
    ----------

    other : QAbstractOpenGLFunctionsPrivate
      Passed on as a value: Qt reads the C++ QAbstractOpenGLFunctionsPrivate,
      which stays Python's own.
    """
    #  QAbstractOpenGLFunctionsPrivate::QAbstractOpenGLFunctionsPrivate(const
    #      QAbstractOpenGLFunctionsPrivate &other)
    self._noteCreation(
        QAbstractOpenGLFunctionsPrivate, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN31QAbstractOpenGLFunctionsPrivateC1ERKS_',
            self._valueOf(other),
        ))
    self._getUglySide()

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

  @staticmethod
  def functionsBackend(
      context: QOpenGLContext,
      v: QOpenGLVersionFunctionsBackend.Version,
  ) -> Optional[QOpenGLVersionFunctionsBackend]:
    """
    Calls Qt's 'QOpenGLVersionFunctionsBackend
    *QAbstractOpenGLFunctionsPrivate::functionsBackend(QOpenGLContext
    *context, QOpenGLVersionFunctionsBackend::Version v)': gives the
    backend of the version 'v' that 'context' keeps, made at the first ask
    and given again after, the one Qt's own QOpenGLFunctions_* classes
    take for that context. Written by hand on 2026-12-07, on a hand ritual
    with Qt's code of the function, and of the 'init()' of each backend,
    copied from Qt's source: Qt's library has no name for either.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractopenglfunctionsprivate.html

    Parameters
    ----------

    context : QOpenGLContext
      Passed on as the address of its C++ object, which keeps the backend.
      A new backend asks it for the address of each function of OpenGL of
      its version, which a context Qt has not created gives as None. Qt
      keeps the context nowhere else, so Python owns it as before: it
      goes when neither it nor a backend of it is held.

    v : QOpenGLVersionFunctionsBackend.Version
      Passed on as its number.

    Returns
    -------

    Optional[QOpenGLVersionFunctionsBackend]
      The backend, as the cute class of the version, as
      'QOpenGLFunctions_4_5_CoreBackend' for 'OpenGL_4_5_Core'. It is the
      context's, which Qt removes with the context: the cute backend holds
      the cute context. None where Qt is built for OpenGL ES 2, which has
      no backends.

    Raises
    ------

    TypeException
      'context' is no QOpenGLContext (None among them: Qt asserts there is
      one), or 'v' is no member of QOpenGLVersionFunctionsBackend.Version.

    ValueError
      'v' is 'OpenGLVersionBackendCount', the count of the versions,
      which Qt marks as never reached.
    """
    from . import QOpenGLVersionFunctionsStorage
    QOpenGLVersionFunctionsStorage._refuseBackendArguments(context, v)
    #  QOpenGLVersionFunctionsBackend
    #      *QAbstractOpenGLFunctionsPrivate::functionsBackend(
    #      QOpenGLContext *context, QOpenGLVersionFunctionsBackend::Version
    #      v)
    #  The address without '_addressOf', which would disown the context:
    #  the backend lives inside the context and keeps no other hold of
    #  it, so a context Python made is removed as before, once the cute
    #  backend, which holds it, is gone too.
    address = Rituals.callFrom(
        'QtOpenGL', 'ritual_cute_functions_private_functions_backend',
        context.uglySide.getAddress(), v.value,
    )
    return QOpenGLVersionFunctionsStorage._cuteBackendAt(
        address, v, context)
