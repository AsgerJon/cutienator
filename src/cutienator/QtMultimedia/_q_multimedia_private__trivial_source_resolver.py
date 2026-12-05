"""
QMultimediaPrivate::TrivialSourceResolver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_source_resolver_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QMultimediaPrivate::TrivialSourceResolver to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QMultimediaPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']


class TrivialSourceResolver(QMultimediaPrivate.AbstractSourceResolver):
  """
  The cute side of Qt's QMultimediaPrivate::TrivialSourceResolver: a plain
  Python object standing in front of one C++
  QMultimediaPrivate::TrivialSourceResolver.

  It is built on the cute 'QMultimediaPrivate::AbstractSourceResolver', as
  Qt's QMultimediaPrivate::TrivialSourceResolver is built on Qt's
  QMultimediaPrivate::AbstractSourceResolver, and has everything that class
  has.

  C++ hands a QMultimediaPrivate::TrivialSourceResolver around as a copy, so
  every C++ QMultimediaPrivate::TrivialSourceResolver behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMultimediaPrivate::TrivialSourceResolver that has a
  ritual and that Python can call so far, 1 name in all: 'resolve'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QMultimediaPrivate::TrivialSourceResolver::~TrivialSourceResolver()':
    the destructor: Python removes its C++
    QMultimediaPrivate::TrivialSourceResolver by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QMultimediaPrivate::TrivialSourceResolver is created at the first
    use, not by 'QMultimediaPrivate::TrivialSourceResolver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMultimediaPrivate::TrivialSourceResolver back gives
    a copy the ritual made for Python, in a new cute
    QMultimediaPrivate::TrivialSourceResolver.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMultimediaPrivate::TrivialSourceResolver'

  #  Qt's '~QMultimediaPrivate::TrivialSourceResolver()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QMultimediaPrivate::TrivialSourceResolver behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN18QMultimediaPrivate21TrivialSourceResolverD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl)
  def resolve(self, source: QUrl) -> QUrl:
    """
    Calls Qt's 'QUrl QMultimediaPrivate::TrivialSourceResolver::resolve(QUrl
    a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmultimediaprivate-trivialsourceresolver.html

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QMultimediaPrivate::TrivialSourceResolver::resolve(QUrl a0) const
    address = self.uglySide.call(
        'ritual_ZNK18QMultimediaPrivate21TrivialSourceResolver7resolveE4QUr'
        'l',
        self._valueOf(source),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TrivialSourceResolver:
    """
    Gives a new QMultimediaPrivate::TrivialSourceResolver made by Qt's copy
    constructor: a C++ QMultimediaPrivate::TrivialSourceResolver of its own,
    which Python owns, holding what this one holds.
    """
    return TrivialSourceResolver(self)

  def __deepcopy__(self, memo: dict) -> TrivialSourceResolver:
    """As '__copy__': C++ copies a QMultimediaPrivate::TrivialSourceResolver whole."""
    return TrivialSourceResolver(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMultimediaPrivate::TrivialSourceResolver::TrivialSourceResolver()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmultimediaprivate-trivialsourceresolver.html
    """
    #  QMultimediaPrivate::TrivialSourceResolver::TrivialSourceResolver()
    self._noteCreation(TrivialSourceResolver, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN18QMultimediaPrivate21TrivialSourceResolverC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TrivialSourceResolver) -> None:
    """
    Notes what was given, for Qt's
    'QMultimediaPrivate::TrivialSourceResolver::TrivialSourceResolver(const
    QMultimediaPrivate::TrivialSourceResolver &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmultimediaprivate-trivialsourceresolver.html

    Parameters
    ----------

    other : TrivialSourceResolver
      Passed on as a value: Qt reads the C++
      QMultimediaPrivate::TrivialSourceResolver, which stays Python's own.
    """
    #  QMultimediaPrivate::TrivialSourceResolver::TrivialSourceResolver(const
    #      QMultimediaPrivate::TrivialSourceResolver &other)
    self._noteCreation(TrivialSourceResolver, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN18QMultimediaPrivate21TrivialSourceResolverC1ERKS0_',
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
