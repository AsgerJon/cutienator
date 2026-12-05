"""
QSSGComputePipelineStateKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGComputePipelineStateKey to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiShaderResourceBindings, QShader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QShader = WAIT['QShader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGComputePipelineStateKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGComputePipelineStateKey: a plain Python object
  standing in front of one C++ QSSGComputePipelineStateKey.

  C++ hands a QSSGComputePipelineStateKey around as a copy, so every C++
  QSSGComputePipelineStateKey behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGComputePipelineStateKey that has a ritual and
  that Python can call so far, 1 name in all: 'create'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGComputePipelineStateKey that Python can read are attributes, 2 in all:
  'shader', 'srbLayoutDescription'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGComputePipelineStateKey::~QSSGComputePipelineStateKey()': the
    destructor: Python removes its C++ QSSGComputePipelineStateKey by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGComputePipelineStateKey is created at the first use, not by
    'QSSGComputePipelineStateKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGComputePipelineStateKey back gives a copy the
    ritual made for Python, in a new cute QSSGComputePipelineStateKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QShader, QRhiShaderResourceBindings)
  @overload(QShader, NoneType)
  def create(
      shader: QShader,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> QSSGComputePipelineStateKey:
    """
    Calls Qt's 'QSSGComputePipelineStateKey
    QSSGComputePipelineStateKey::create(const QShader &shader, const
    QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcomputepipelinestatekey.html#create

    Parameters
    ----------

    shader : QShader
      Passed on as a value: Qt reads the C++ QShader, which stays Python's
      own.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGComputePipelineStateKey
      A new cute QSSGComputePipelineStateKey around the copy Qt gave back.
      Python owns it.
    """
    #  QSSGComputePipelineStateKey QSSGComputePipelineStateKey::create(const
    #      QShader &shader, const QRhiShaderResourceBindings *srb)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN27QSSGComputePipelineStateKey6createERK7QShaderPK26QRhiSh'
        'aderResourceBindings',
        CuteMixin._valueOf(shader), CuteMixin._addressOf(srb),
    )
    return QSSGComputePipelineStateKey._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGComputePipelineStateKey'

  #  Qt's '~QSSGComputePipelineStateKey()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGComputePipelineStateKey behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QSSGComputePipelineStateKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGComputePipelineStateKey, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  shader = Field()
  srbLayoutDescription = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shader.GET
  def _getShader(self) -> QShader:
    """
    Reads Qt's data member 'QShader QSSGComputePipelineStateKey::shader' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGComputePipelineStateKey. It keeps this object
    alive while it is held.
    """
    #  reads the data member QShader QSSGComputePipelineStateKey::shader
    address = self.uglySide.call(
        'ritual_get_27QSSGComputePipelineStateKey6shader',
    )
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @srbLayoutDescription.GET
  def _getSrbLayoutDescription(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QVector<quint32>
    QSSGComputePipelineStateKey::srbLayoutDescription' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGComputePipelineStateKey. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<quint32>
    #      QSSGComputePipelineStateKey::srbLayoutDescription
    address = self.uglySide.call(
        'ritual_get_27QSSGComputePipelineStateKey20srbLayoutDescription',
    )
    return QList['quint32']._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shader.SET
  def _setShader(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader QSSGComputePipelineStateKey::shader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('shader', value, QShader)
    #  writes the data member QShader QSSGComputePipelineStateKey::shader
    self.uglySide.call(
        'ritual_set_27QSSGComputePipelineStateKey6shader',
        self._valueOf(value),
    )

  @srbLayoutDescription.SET
  def _setSrbLayoutDescription(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QVector<quint32>
    QSSGComputePipelineStateKey::srbLayoutDescription'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('srbLayoutDescription', value, QList['quint32'])
    #  writes the data member QVector<quint32>
    #      QSSGComputePipelineStateKey::srbLayoutDescription
    self.uglySide.call(
        'ritual_set_27QSSGComputePipelineStateKey20srbLayoutDescription',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGComputePipelineStateKey:
    """
    Gives a new QSSGComputePipelineStateKey made by Qt's copy constructor: a
    C++ QSSGComputePipelineStateKey of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGComputePipelineStateKey(self)

  def __deepcopy__(self, memo: dict) -> QSSGComputePipelineStateKey:
    """As '__copy__': C++ copies a QSSGComputePipelineStateKey whole."""
    return QSSGComputePipelineStateKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGComputePipelineStateKey::QSSGComputePipelineStateKey()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcomputepipelinestatekey.html
    """
    #  QSSGComputePipelineStateKey::QSSGComputePipelineStateKey()
    self._noteCreation(QSSGComputePipelineStateKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN27QSSGComputePipelineStateKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGComputePipelineStateKey) -> None:
    """
    Notes what was given, for Qt's
    'QSSGComputePipelineStateKey::QSSGComputePipelineStateKey(const
    QSSGComputePipelineStateKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcomputepipelinestatekey.html

    Parameters
    ----------

    other : QSSGComputePipelineStateKey
      Passed on as a value: Qt reads the C++ QSSGComputePipelineStateKey,
      which stays Python's own.
    """
    #  QSSGComputePipelineStateKey::QSSGComputePipelineStateKey(const
    #      QSSGComputePipelineStateKey &other)
    self._noteCreation(QSSGComputePipelineStateKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN27QSSGComputePipelineStateKeyC1ERKS_',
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


#  Qt's 'QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>', which
#  'QHash[QSSGComputePipelineStateKey, QRhiComputePipeline]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from ..QtGui import QRhiComputePipeline
QHash.createSpecialization(
    QSSGComputePipelineStateKey, QRhiComputePipeline, 'address',
    keyCrossing='value',
    make='ritual_map_make_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
    put='ritual_map_put_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
    size='ritual_map_size_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
    key='ritual_map_key_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
    value='ritual_map_value_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
    has='ritual_map_has_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
    get='ritual_map_get_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
    drop='ritual_map_drop_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr',
)
