"""
QOpenGLVersionFunctionsFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctionsfactory.h, Qt 6.12.0. Changes made here
#  are lost, save 'get', written by hand on 2026-12-16 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext
  from . import QAbstractOpenGLFunctions, QOpenGLVersionProfile
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QOpenGLVersionProfile = WAIT['QOpenGLVersionProfile']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLVersionFunctionsFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLVersionFunctionsFactory: a plain Python object
  standing in front of one C++ QOpenGLVersionFunctionsFactory.

  C++ hands a QOpenGLVersionFunctionsFactory around as a copy, so every C++
  QOpenGLVersionFunctionsFactory behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLVersionFunctionsFactory that has a ritual and
  that Python can call so far, 1 name in all: 'get'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLVersionFunctionsFactory::~QOpenGLVersionFunctionsFactory()':
    the destructor: Python removes its C++ QOpenGLVersionFunctionsFactory by
    it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QOpenGLVersionFunctionsFactory is created by
    'QOpenGLVersionFunctionsFactory(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLVersionFunctionsFactory back gives a copy the
    ritual made for Python, in a new cute QOpenGLVersionFunctionsFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload()
  @overload(QOpenGLVersionProfile)
  @overload(QOpenGLVersionProfile, QOpenGLContext)
  @overload(QOpenGLVersionProfile, NoneType)
  def get(
      versionProfile: Optional[QOpenGLVersionProfile] = None,
      context: Optional[QOpenGLContext] = None,
  ) -> Optional[QAbstractOpenGLFunctions]:
    """
    Calls Qt's 'QAbstractOpenGLFunctions
    *QOpenGLVersionFunctionsFactory::get(const QOpenGLVersionProfile
    &versionProfile, QOpenGLContext *context)'. What comes back is of the
    class of the version and the profile, as a QOpenGLFunctions_3_3_Core, as
    of Qt's template 'get<QOpenGLFunctions_3_3_Core>(context)', and has the
    functions that version of OpenGL has.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsfactory.html#get

    Parameters
    ----------

    versionProfile : Optional[QOpenGLVersionProfile]
      Passed on as a value: Qt reads the C++ QOpenGLVersionProfile, which
      stays Python's own. May be left out, as in Qt: a new
      'QOpenGLVersionProfile()' is then passed on.

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QAbstractOpenGLFunctions]
      The cute object standing for what Qt gave back, which belongs to the
      context and goes with it. None when Qt gave back no object: there is
      no context, or it has not the version and the profile.
    """
    #  QAbstractOpenGLFunctions *QOpenGLVersionFunctionsFactory::get(const
    #      QOpenGLVersionProfile &versionProfile, QOpenGLContext *context)
    if versionProfile is None:
      from . import QOpenGLVersionProfile
      versionProfile = QOpenGLVersionProfile()
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN30QOpenGLVersionFunctionsFactory3getERK21QOpenGLVersionPr'
        'ofileP14QOpenGLContext',
        CuteMixin._valueOf(versionProfile),
        CuteMixin._lentAddressOf(context),
    )
    if address is None:
      return None
    if context is None:
      from ..QtGui import QOpenGLContext
      context = QOpenGLContext.currentContext()
    from . import QAbstractOpenGLFunctions
    cuteClass = QAbstractOpenGLFunctions._findVersionClass(address)
    return cuteClass._cuteOfContext(address, context)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLVersionFunctionsFactory'

  #  Qt's '~QOpenGLVersionFunctionsFactory()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLVersionFunctionsFactory behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QOpenGLVersionFunctionsFactoryD1Ev'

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

  def __copy__(self) -> QOpenGLVersionFunctionsFactory:
    """
    Gives a new QOpenGLVersionFunctionsFactory made by Qt's copy constructor:
    a C++ QOpenGLVersionFunctionsFactory of its own, which Python owns,
    holding what this one holds.
    """
    return QOpenGLVersionFunctionsFactory(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLVersionFunctionsFactory:
    """As '__copy__': C++ copies a QOpenGLVersionFunctionsFactory whole."""
    return QOpenGLVersionFunctionsFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLVersionFunctionsFactory::QOpenGLVersionFunctionsFactory()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsfactory.html
    """
    #  QOpenGLVersionFunctionsFactory::QOpenGLVersionFunctionsFactory()
    self._noteCreation(
        QOpenGLVersionFunctionsFactory, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN30QOpenGLVersionFunctionsFactoryC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QOpenGLVersionFunctionsFactory) -> None:
    """
    Calls Qt's
    'QOpenGLVersionFunctionsFactory::QOpenGLVersionFunctionsFactory(const
    QOpenGLVersionFunctionsFactory &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsfactory.html

    Parameters
    ----------

    other : QOpenGLVersionFunctionsFactory
      Passed on as a value: Qt reads the C++ QOpenGLVersionFunctionsFactory,
      which stays Python's own.
    """
    #  QOpenGLVersionFunctionsFactory::QOpenGLVersionFunctionsFactory(const
    #      QOpenGLVersionFunctionsFactory &other)
    self._noteCreation(
        QOpenGLVersionFunctionsFactory, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN30QOpenGLVersionFunctionsFactoryC1ERKS_',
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
