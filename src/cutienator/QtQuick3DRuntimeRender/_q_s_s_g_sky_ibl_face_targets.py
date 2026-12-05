"""
QSSGSkyIblFaceTargets binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSkyIblFaceTargets to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGSkyIblFaceTargets(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSkyIblFaceTargets: a plain Python object standing
  in front of one C++ QSSGSkyIblFaceTargets.

  C++ hands a QSSGSkyIblFaceTargets around as a copy, so every C++
  QSSGSkyIblFaceTargets behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSkyIblFaceTargets yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGSkyIblFaceTargets
  that Python can read are attributes, 1 in all: 'renderPassDesc'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSkyIblFaceTargets::~QSSGSkyIblFaceTargets()': the destructor:
    Python removes its C++ QSSGSkyIblFaceTargets by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGSkyIblFaceTargets is created at the first use, not by
    'QSSGSkyIblFaceTargets(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSkyIblFaceTargets back gives a copy the ritual
    made for Python, in a new cute QSSGSkyIblFaceTargets.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSkyIblFaceTargets'

  #  Qt's '~QSSGSkyIblFaceTargets()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSkyIblFaceTargets behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSSGSkyIblFaceTargetsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSkyIblFaceTargets, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  renderPassDesc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderPassDesc.GET
  def _getRenderPassDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGSkyIblFaceTargets::renderPassDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGSkyIblFaceTargets::renderPassDesc
    address = self.uglySide.call(
        'ritual_get_21QSSGSkyIblFaceTargets14renderPassDesc',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderPassDesc.SET
  def _setRenderPassDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGSkyIblFaceTargets::renderPassDesc'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'renderPassDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGSkyIblFaceTargets::renderPassDesc
    self.uglySide.call(
        'ritual_set_21QSSGSkyIblFaceTargets14renderPassDesc',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGSkyIblFaceTargets:
    """
    Gives a new QSSGSkyIblFaceTargets made by Qt's copy constructor: a C++
    QSSGSkyIblFaceTargets of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGSkyIblFaceTargets(self)

  def __deepcopy__(self, memo: dict) -> QSSGSkyIblFaceTargets:
    """As '__copy__': C++ copies a QSSGSkyIblFaceTargets whole."""
    return QSSGSkyIblFaceTargets(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgskyiblfacetargets.html#QSSGSkyIblFaceTargets
    """
    #  QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets()
    self._noteCreation(QSSGSkyIblFaceTargets, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGSkyIblFaceTargetsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGSkyIblFaceTargets) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets(const QSSGSkyIblFaceTargets
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgskyiblfacetargets.html#QSSGSkyIblFaceTargets

    Parameters
    ----------

    other : QSSGSkyIblFaceTargets
      Passed on as a value: Qt reads the C++ QSSGSkyIblFaceTargets, which
      stays Python's own.
    """
    #  QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets(const
    #      QSSGSkyIblFaceTargets &other)
    self._noteCreation(QSSGSkyIblFaceTargets, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGSkyIblFaceTargetsC1ERKS_',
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


#  Qt's 'QList<QSSGSkyIblFaceTargets>': the list of QSSGSkyIblFaceTargets,
#  which 'QList[QSSGSkyIblFaceTargets]' gives. It is made here, so that there
#  is one as soon as there can be a QSSGSkyIblFaceTargets.
QList.createSpecialization(
    QSSGSkyIblFaceTargets, 'value',
    make='ritual_list_make_QSSGSkyIblFaceTargets',
    add='ritual_list_add_QSSGSkyIblFaceTargets',
    size='ritual_list_size_QSSGSkyIblFaceTargets',
    at='ritual_list_at_QSSGSkyIblFaceTargets',
    drop='ritual_list_drop_QSSGSkyIblFaceTargets',
)
