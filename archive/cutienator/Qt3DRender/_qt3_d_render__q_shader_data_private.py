"""
Qt3DRender::QShaderDataPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshaderdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QShaderDataPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShaderDataPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DRender::QShaderDataPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QShaderDataPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DRender::QShaderDataPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderDataPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QShaderDataPrivate that Python can read are attributes, 1 in
  all: 'm_propertyReader'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QShaderData *Qt3DRender::QShaderDataPrivate::q_func() const':
    takes in Python what 'QShaderData
    *Qt3DRender::QShaderDataPrivate::q_func()' takes.
  - Qt's 'writes the data member PropertyReaderInterfacePtr
    Qt3DRender::QShaderDataPrivate::m_propertyReader': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderDataPrivate is created at the first use, not
    by 'Qt3DRender::QShaderDataPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QShaderDataPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderDataPrivate'

  #  A C++ Qt3DRender::QShaderDataPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QShaderDataPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderDataPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_propertyReader = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_propertyReader.GET
  def _getM_propertyReader(
      self,
  ) -> Optional[Qt3DRender.PropertyReaderInterface]:
    """
    Reads Qt's data member 'Qt3DRender::PropertyReaderInterfacePtr
    Qt3DRender::QShaderDataPrivate::m_propertyReader'.
    """
    #  reads the data member PropertyReaderInterfacePtr
    #      Qt3DRender::QShaderDataPrivate::m_propertyReader
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QShaderDataPrivate16m_propertyReader',
    )
    return Qt3DRender.PropertyReaderInterface._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QShaderDataPrivate__qsp_Qt3DRender_PropertyReaderI'
            'nterface'))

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
    'Qt3DRender::QShaderDataPrivate::QShaderDataPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderdataprivate.html
    """
    #  Qt3DRender::QShaderDataPrivate::QShaderDataPrivate()
    self._noteCreation(QShaderDataPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QShaderDataPrivateC1Ev',
    ))

  @overload(WAIT['Qt3DRender.PropertyReaderInterface'])
  @overload(NoneType)
  def __init__(
      self,
      reader: Optional[Qt3DRender.PropertyReaderInterface],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderDataPrivate::QShaderDataPrivate(
    PropertyReaderInterfacePtr reader)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderdataprivate.html

    Parameters
    ----------

    reader : Optional[Qt3DRender.PropertyReaderInterface]
      Passed on as a QSharedPointer<Qt3DRender::PropertyReaderInterface> Qt
      shares the object by: the one the object holds, or, for an object
      Python owned alone, a first one, which takes the object over. None is
      passed on as no object.
    """
    #  Qt3DRender::QShaderDataPrivate::QShaderDataPrivate(
    #      PropertyReaderInterfacePtr reader)
    self._noteCreation(QShaderDataPrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender18QShaderDataPrivateC1E14QSharedPointerINS_23'
        'PropertyReaderInterfaceEE',
        self._sharedOf(reader, 'Qt3DRender',
        'Qt3DRender_QShaderDataPrivate__qsp_Qt3DRender_PropertyReaderInterface'),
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

  def q_func(self) -> Optional[Qt3DRender.QShaderData]:
    """
    Calls Qt's 'QShaderData *Qt3DRender::QShaderDataPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderdataprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QShaderData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QShaderData *Qt3DRender::QShaderDataPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender18QShaderDataPrivate6q_funcEv',
    )
    return Qt3DRender.QShaderData._cuteAt(address)
