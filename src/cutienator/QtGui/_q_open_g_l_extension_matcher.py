"""
QOpenGLExtensionMatcher binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopengl_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QOpenGLExtensionMatcher to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QOpenGLExtensionMatcher(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLExtensionMatcher: a plain Python object
  standing in front of one C++ QOpenGLExtensionMatcher.

  C++ hands a QOpenGLExtensionMatcher around as a copy, so every C++
  QOpenGLExtensionMatcher behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLExtensionMatcher that has a ritual and that
  Python can call so far, 2 names in all: 'match', 'extensions'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLExtensionMatcher that Python can read are attributes, 1 in all:
  'm_extensions'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLExtensionMatcher::~QOpenGLExtensionMatcher()': the
    destructor: Python removes its C++ QOpenGLExtensionMatcher by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLExtensionMatcher is created at the first use, not by
    'QOpenGLExtensionMatcher(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLExtensionMatcher back gives a copy the ritual
    made for Python, in a new cute QOpenGLExtensionMatcher.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLExtensionMatcher'

  #  Qt's '~QOpenGLExtensionMatcher()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLExtensionMatcher behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QOpenGLExtensionMatcherD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLExtensionMatcher, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_extensions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_extensions.GET
  def _getM_extensions(self) -> QSet[QByteArray]:
    """
    Reads Qt's data member 'QSet<QByteArray>
    QOpenGLExtensionMatcher::m_extensions' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpenGLExtensionMatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QByteArray>
    #      QOpenGLExtensionMatcher::m_extensions
    address = self.uglySide.call(
        'ritual_get_23QOpenGLExtensionMatcher12m_extensions',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteInside(address, self)

  @overload(QByteArray)
  def match(self, extension: QByteArray) -> bool:
    """
    Calls Qt's 'bool QOpenGLExtensionMatcher::match(const QByteArray
    &extension) const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglextensionmatcher.html#match

    Parameters
    ----------

    extension : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QOpenGLExtensionMatcher::match(const QByteArray &extension) const
    return self.uglySide.call(
        'ritual_ZNK23QOpenGLExtensionMatcher5matchERK10QByteArray',
        self._valueOf(extension),
    )

  def extensions(self) -> QSet[QByteArray]:
    """
    Calls Qt's 'QSet<QByteArray> QOpenGLExtensionMatcher::extensions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextensionmatcher.html#extensions

    Returns
    -------

    QSet[QByteArray]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QByteArray> QOpenGLExtensionMatcher::extensions() const
    address = self.uglySide.call(
        'ritual_ZNK23QOpenGLExtensionMatcher10extensionsEv',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_extensions.SET
  def _setM_extensions(self, value: QSet[QByteArray]) -> None:
    """
    Writes Qt's data member 'QSet<QByteArray>
    QOpenGLExtensionMatcher::m_extensions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QSet[QByteArray](value)
    if not isinstance(value, QSet[QByteArray]):
      raise TypeException('m_extensions', value, QSet[QByteArray])
    #  writes the data member QSet<QByteArray>
    #      QOpenGLExtensionMatcher::m_extensions
    self.uglySide.call(
        'ritual_set_23QOpenGLExtensionMatcher12m_extensions',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLExtensionMatcher:
    """
    Gives a new QOpenGLExtensionMatcher made by Qt's copy constructor: a C++
    QOpenGLExtensionMatcher of its own, which Python owns, holding what this
    one holds.
    """
    return QOpenGLExtensionMatcher(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLExtensionMatcher:
    """As '__copy__': C++ copies a QOpenGLExtensionMatcher whole."""
    return QOpenGLExtensionMatcher(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLExtensionMatcher::QOpenGLExtensionMatcher()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextensionmatcher.html
    """
    #  QOpenGLExtensionMatcher::QOpenGLExtensionMatcher()
    self._noteCreation(QOpenGLExtensionMatcher, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QOpenGLExtensionMatcherC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLExtensionMatcher) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLExtensionMatcher::QOpenGLExtensionMatcher(const
    QOpenGLExtensionMatcher &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextensionmatcher.html

    Parameters
    ----------

    other : QOpenGLExtensionMatcher
      Passed on as a value: Qt reads the C++ QOpenGLExtensionMatcher, which
      stays Python's own.
    """
    #  QOpenGLExtensionMatcher::QOpenGLExtensionMatcher(const
    #      QOpenGLExtensionMatcher &other)
    self._noteCreation(QOpenGLExtensionMatcher, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QOpenGLExtensionMatcherC1ERKS_',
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
