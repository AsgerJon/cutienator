"""
QCtfTraceMetadata binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qctf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QCtfTraceMetadata to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QCtfTracePointProvider
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCtfTracePointProvider = WAIT['QCtfTracePointProvider']


class QCtfTraceMetadata(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCtfTraceMetadata: a plain Python object standing in
  front of one C++ QCtfTraceMetadata.

  C++ hands a QCtfTraceMetadata around as a copy, so every C++
  QCtfTraceMetadata behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCtfTraceMetadata yet. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCtfTraceMetadata::~QCtfTraceMetadata()': the destructor: Python
    removes its C++ QCtfTraceMetadata by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCtfTraceMetadata is created at the first use, not by
    'QCtfTraceMetadata(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCtfTraceMetadata back gives a copy the ritual made
    for Python, in a new cute QCtfTraceMetadata.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCtfTraceMetadata'

  #  Qt's '~QCtfTraceMetadata()'. Naming it makes this a value class: Python
  #  owns every C++ QCtfTraceMetadata behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QCtfTraceMetadataD1Ev'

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

  @overload(QCtfTracePointProvider, str, str)
  def __init__(
      self,
      provider: QCtfTracePointProvider,
      name: str,
      metadata: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCtfTraceMetadata::QCtfTraceMetadata(QCtfTracePointProvider &provider,
    const QString &name, const QString &metadata)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qctftracemetadata.html#QCtfTraceMetadata

    Parameters
    ----------

    provider : QCtfTracePointProvider
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    metadata : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QCtfTraceMetadata::QCtfTraceMetadata(QCtfTracePointProvider &provider,
    #      const QString &name, const QString &metadata)
    self._noteCreation(QCtfTraceMetadata, lambda: Rituals.call(
        'ritual_ZN17QCtfTraceMetadataC1ER22QCtfTracePointProviderRK7QString'
        'S4_',
        self._addressOf(provider), name, metadata,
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
