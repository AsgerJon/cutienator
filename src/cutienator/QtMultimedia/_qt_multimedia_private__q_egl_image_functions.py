"""
QtMultimediaPrivate::QEglImageFunctions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qdmabuftextureimporter_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QEglImageFunctions to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QEglImageFunctions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QEglImageFunctions: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QEglImageFunctions.

  C++ hands a QtMultimediaPrivate::QEglImageFunctions around as a copy, so
  every C++ QtMultimediaPrivate::QEglImageFunctions behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QEglImageFunctions that has a
  ritual and that Python can call so far, 3 names in all: 'instance',
  'isValid', 'glEGLImageTargetTexture2DOES'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  QtMultimediaPrivate::QEglImageFunctions that Python can read are
  attributes, 1 in all: 'm_glEGLImageTargetTexture2DOES'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QEglImageFunctions::~QEglImageFunctions()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QEglImageFunctions by it, and has no other use for
    it.
  - Qt's 'writes the data member PFNGLEGLIMAGETARGETTEXTURE2DOESPROC
    QtMultimediaPrivate::QEglImageFunctions::m_glEGLImageTargetTexture2DOES':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QEglImageFunctions is created at the first
    use, not by 'QtMultimediaPrivate::QEglImageFunctions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QEglImageFunctions back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QEglImageFunctions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> QEglImageFunctions:
    """
    Calls Qt's 'const QEglImageFunctions
    &QtMultimediaPrivate::QEglImageFunctions::instance()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qeglimagefunctions.html

    Returns
    -------

    QEglImageFunctions
      A new cute QtMultimediaPrivate::QEglImageFunctions around the copy Qt
      gave back. Python owns it.
    """
    #  const QEglImageFunctions
    #      &QtMultimediaPrivate::QEglImageFunctions::instance()
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate18QEglImageFunctions8instanceEv',
    )
    return QEglImageFunctions._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QEglImageFunctions'

  #  Qt's '~QtMultimediaPrivate::QEglImageFunctions()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtMultimediaPrivate::QEglImageFunctions behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate18QEglImageFunctionsD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMultimediaPrivate::QEglImageFunctions, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_glEGLImageTargetTexture2DOES = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_glEGLImageTargetTexture2DOES.GET
  def _getM_glEGLImageTargetTexture2DOES(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFNGLEGLIMAGETARGETTEXTURE2DOESPROC
    QtMultimediaPrivate::QEglImageFunctions::m_glEGLImageTargetTexture2DOES'.
    """
    #  reads the data member PFNGLEGLIMAGETARGETTEXTURE2DOESPROC
    #      QtMultimediaPrivate::QEglImageFunctions::
    #      m_glEGLImageTargetTexture2DOES
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate18QEglImageFunctions30m_glEGLImage'
        'TargetTexture2DOES',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QtMultimediaPrivate::QEglImageFunctions::isValid()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qeglimagefunctions.html
    """
    #  bool QtMultimediaPrivate::QEglImageFunctions::isValid() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate18QEglImageFunctions7isValidEv',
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

  def __copy__(self) -> QEglImageFunctions:
    """
    Gives a new QtMultimediaPrivate::QEglImageFunctions made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QEglImageFunctions of its own,
    which Python owns, holding what this one holds.
    """
    return QEglImageFunctions(self)

  def __deepcopy__(self, memo: dict) -> QEglImageFunctions:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QEglImageFunctions whole."""
    return QEglImageFunctions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QEglImageFunctions::QEglImageFunctions()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qeglimagefunctions.html
    """
    #  QtMultimediaPrivate::QEglImageFunctions::QEglImageFunctions()
    self._noteCreation(QEglImageFunctions, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate18QEglImageFunctionsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QEglImageFunctions) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QEglImageFunctions::QEglImageFunctions(const
    QtMultimediaPrivate::QEglImageFunctions &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qeglimagefunctions.html

    Parameters
    ----------

    other : QEglImageFunctions
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QEglImageFunctions, which stays Python's own.
    """
    #  QtMultimediaPrivate::QEglImageFunctions::QEglImageFunctions(const
    #      QtMultimediaPrivate::QEglImageFunctions &other)
    self._noteCreation(QEglImageFunctions, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate18QEglImageFunctionsC1ERKS0_',
        self._valueOf(other),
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

  @overload(int, object)
  def glEGLImageTargetTexture2DOES(self, target: int, image: object) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QEglImageFunctions::glEGLImageTargetTexture2DOES(
    GLenum a0, GLeglImageOES a1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qeglimagefunctions.html

    Parameters
    ----------

    target : int
      Passed on as it is.

    image : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QtMultimediaPrivate::QEglImageFunctions::
    #      glEGLImageTargetTexture2DOES(GLenum a0, GLeglImageOES a1) const
    image = self._memoryOf(image, None, True)
    self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate18QEglImageFunctions28glEGLImageTar'
        'getTexture2DOESEjPv',
        target, image[0],
    )
