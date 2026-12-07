"""
QOpenGLVersionFunctionsStorage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', '_cuteBackendAt', '_refuseBackendArguments',
#  '_unsharedValueOf', 'backend', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QOpenGLVersionFunctionsStorage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLVersionFunctionsStorage: a plain Python object
  standing in front of one C++ QOpenGLVersionFunctionsStorage.

  C++ hands a QOpenGLVersionFunctionsStorage around as a copy, so every C++
  QOpenGLVersionFunctionsStorage behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLVersionFunctionsStorage that has a ritual
  and that Python can call so far, 1 name in all: 'backend'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLVersionFunctionsStorage that Python can read are attributes, 1 in
  all: 'backends'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLVersionFunctionsStorage::~QOpenGLVersionFunctionsStorage()':
    the destructor: Python removes its C++ QOpenGLVersionFunctionsStorage by
    it, and has no other use for it.
  - Qt's 'writes the data member QOpenGLVersionFunctionsBackend **
    QOpenGLVersionFunctionsStorage::backends': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QOpenGLVersionFunctionsStorage is created at the first use, not
    by 'QOpenGLVersionFunctionsStorage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLVersionFunctionsStorage back gives a copy the
    ritual made for Python, in a new cute QOpenGLVersionFunctionsStorage.
  - Qt's 'backend', which Qt's library has no name for, is written by
    hand, on a hand ritual with Qt's code copied from Qt's source (the
    function, and the 'init()' of each backend it makes):
    'storage.backend(context, QOpenGLVersionFunctionsBackend.Version
    .OpenGL_3_3_Core)' gives the cute QOpenGLFunctions_3_3_CoreBackend the
    storage keeps, which holds the storage. A context that is no
    QOpenGLContext and a version that is no member are refused with
    'TypeException', 'OpenGLVersionBackendCount' with 'ValueError'.
  - A QOpenGLVersionFunctionsStorage holding backends is not copied
    ('ValueError'): the copy C++ makes would share Qt's array of
    backends, and both would remove it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLVersionFunctionsStorage'

  #  Qt's '~QOpenGLVersionFunctionsStorage()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLVersionFunctionsStorage behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QOpenGLVersionFunctionsStorageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLVersionFunctionsStorage, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  backends = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @backends.GET
  def _getBackends(self) -> Optional[int]:
    """
    Reads Qt's data member 'QOpenGLVersionFunctionsBackend **
    QOpenGLVersionFunctionsStorage::backends'.
    """
    #  reads the data member QOpenGLVersionFunctionsBackend **
    #      QOpenGLVersionFunctionsStorage::backends
    return self.uglySide.call(
        'ritual_get_30QOpenGLVersionFunctionsStorage8backends',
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

  def __copy__(self) -> QOpenGLVersionFunctionsStorage:
    """
    Gives a new QOpenGLVersionFunctionsStorage made by Qt's copy constructor:
    a C++ QOpenGLVersionFunctionsStorage of its own, which Python owns,
    holding what this one holds.
    """
    return QOpenGLVersionFunctionsStorage(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLVersionFunctionsStorage:
    """As '__copy__': C++ copies a QOpenGLVersionFunctionsStorage whole."""
    return QOpenGLVersionFunctionsStorage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLVersionFunctionsStorage::QOpenGLVersionFunctionsStorage()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsstorage.html
    """
    #  QOpenGLVersionFunctionsStorage::QOpenGLVersionFunctionsStorage()
    self._noteCreation(
        QOpenGLVersionFunctionsStorage, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN30QOpenGLVersionFunctionsStorageC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QOpenGLVersionFunctionsStorage) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLVersionFunctionsStorage::QOpenGLVersionFunctionsStorage(const
    QOpenGLVersionFunctionsStorage &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsstorage.html

    Parameters
    ----------

    other : QOpenGLVersionFunctionsStorage
      Passed on as a value: Qt reads the C++ QOpenGLVersionFunctionsStorage,
      which stays Python's own.

    Raises
    ------

    ValueError
      'other' holds backends already (its 'backend' was called): the
      copy C++ makes would share Qt's array of them, and each storage
      would remove it, the second a second time. Checked here and again
      when the copy is made, at its first use. Written by hand on
      2026-12-07.
    """
    #  QOpenGLVersionFunctionsStorage::QOpenGLVersionFunctionsStorage(const
    #      QOpenGLVersionFunctionsStorage &other)
    QOpenGLVersionFunctionsStorage._unsharedValueOf(other)
    self._noteCreation(
        QOpenGLVersionFunctionsStorage, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN30QOpenGLVersionFunctionsStorageC1ERKS_',
            QOpenGLVersionFunctionsStorage._unsharedValueOf(other),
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

  def backend(
      self,
      context: QOpenGLContext,
      v: QOpenGLVersionFunctionsBackend.Version,
  ) -> Optional[QOpenGLVersionFunctionsBackend]:
    """
    Calls Qt's 'QOpenGLVersionFunctionsBackend
    *QOpenGLVersionFunctionsStorage::backend(QOpenGLContext *context,
    QOpenGLVersionFunctionsBackend::Version v)': gives the backend of the
    version 'v' this storage keeps, made for 'context' at the first ask
    and given again after. Written by hand on 2026-12-07, on a hand ritual
    with Qt's code of the function, and of the 'init()' of each backend,
    copied from Qt's source: Qt's library has no name for either.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsstorage.html

    Parameters
    ----------

    context : QOpenGLContext
      Passed on as the address of its C++ object. A new backend asks it
      for the address of each function of OpenGL of its version, which a
      context Qt has not created gives as None, and keeps it: Python
      removes the context no more (see 'Ugly.disown').

    v : QOpenGLVersionFunctionsBackend.Version
      Passed on as its number.

    Returns
    -------

    Optional[QOpenGLVersionFunctionsBackend]
      The backend, as the cute class of the version, as
      'QOpenGLFunctions_4_5_CoreBackend' for 'OpenGL_4_5_Core'. It is the
      storage's, which removes it with itself: the cute backend holds this
      storage, so it lives as long as the backend is held. None where Qt
      is built for OpenGL ES 2, which has no backends.

    Raises
    ------

    TypeException
      'context' is no QOpenGLContext (None among them: the backend would
      ask it at once), or 'v' is no member of
      QOpenGLVersionFunctionsBackend.Version.

    ValueError
      'v' is 'OpenGLVersionBackendCount', the count of the versions,
      which Qt marks as never reached.
    """
    QOpenGLVersionFunctionsStorage._refuseBackendArguments(context, v)
    #  QOpenGLVersionFunctionsBackend
    #      *QOpenGLVersionFunctionsStorage::backend(QOpenGLContext
    #      *context, QOpenGLVersionFunctionsBackend::Version v)
    address = self.uglySide.call(
        'ritual_cute_version_functions_storage_backend',
        self._addressOf(context), v.value,
    )
    return QOpenGLVersionFunctionsStorage._cuteBackendAt(address, v, self)

  @staticmethod
  def _refuseBackendArguments(context: object, v: object) -> None:
    """
    Refuses, before C++, what Qt's 'backend' and 'functionsBackend' cannot
    take: a context that is no QOpenGLContext, and a version that is no
    member of QOpenGLVersionFunctionsBackend.Version, with TypeException;
    'OpenGLVersionBackendCount' with ValueError. Written by hand, for
    QOpenGLVersionFunctionsStorage.backend and
    QAbstractOpenGLFunctionsPrivate.functionsBackend.
    """
    from worktoy.waitaminute import TypeException
    from ..QtGui import QOpenGLContext
    from . import QOpenGLVersionFunctionsBackend
    version = QOpenGLVersionFunctionsBackend.Version
    if not isinstance(context, QOpenGLContext):
      raise TypeException('context', context, QOpenGLContext)
    if not isinstance(v, version):
      raise TypeException('v', v, version)
    if v is version.OpenGLVersionBackendCount:
      infoSpec = """Qt's 'QOpenGLVersionFunctionsBackend::Version'
      'OpenGLVersionBackendCount' is the count of the versions, for which
      there is no backend: Qt marks it as never reached."""
      raise ValueError(' '.join(infoSpec.split()))

  @staticmethod
  def _cuteBackendAt(
      address: Optional[int],
      v: QOpenGLVersionFunctionsBackend.Version,
      holder: object,
  ) -> Optional[QOpenGLVersionFunctionsBackend]:
    """
    Gives the cute backend standing for the backend of the version 'v' at
    'address', of the cute class of that version, which Python does not
    own and which holds 'holder', the object that keeps the C++ backend;
    None for no address. Written by hand, for
    QOpenGLVersionFunctionsStorage.backend and
    QAbstractOpenGLFunctionsPrivate.functionsBackend.
    """
    if address is None:
      return None
    from .. import QtOpenGL
    #  'OpenGL_4_5_Core' is 'QOpenGLFunctions_4_5_CoreBackend', as Qt's
    #  macro QT_OPENGL_VERSIONS names the classes.
    name = 'QOpenGLFunctions_%sBackend' % v.name[len('OpenGL_'):]
    return getattr(QtOpenGL, name)._cuteInside(address, holder)

  @staticmethod
  def _unsharedValueOf(other: QOpenGLVersionFunctionsStorage) -> int:
    """
    Gives what the copy constructor's ritual takes for 'other', after
    refusing, with ValueError, a storage that holds backends already:
    the copy C++ makes shares the array of backends, which both would
    remove. Written by hand on 2026-12-07, for '__init__'.
    """
    if other.backends is not None:
      infoSpec = """A QOpenGLVersionFunctionsStorage holding backends
      (its 'backend' was called) is not copied: the copy C++ makes
      would share Qt's array of backends, and each storage would remove
      it."""
      raise ValueError(' '.join(infoSpec.split()))
    return CuteMixin._valueOf(other)
