"""
Qt's function 'qFuzzyCompare', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..Qt3DCore import QTransform
from . import QMatrix4x4, QQuaternion, QVector2D, QVector3D, QVector4D


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QMatrix4x4, QMatrix4x4)
  def qFuzzyCompare(a: QMatrix4x4, b: QMatrix4x4) -> bool:
    """
    Calls Qt's 'bool qFuzzyCompare(const QMatrix4x4 &a, const QMatrix4x4
    &b)': whether two of them are the same but for what calculating loses.

    'qFuzzyCompare' of QtCore compares two numbers.

    Qt's own words:
    https://doc.qt.io/qt-6/qquaternion.html#qFuzzyCompare

    Parameters
    ----------

    a : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    b : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyCompare(const QMatrix4x4 &a, const QMatrix4x4 &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_fuzzy_compare_1', CuteMixin._valueOf(a),
        CuteMixin._valueOf(b),
    )

  @staticmethod
  @overload(QQuaternion, QQuaternion)
  def qFuzzyCompare(a: QQuaternion, b: QQuaternion) -> bool:
    """
    Calls Qt's 'bool qFuzzyCompare(const QQuaternion &a, const QQuaternion
    &b)': whether two of them are the same but for what calculating loses.

    'qFuzzyCompare' of QtCore compares two numbers.

    Qt's own words:
    https://doc.qt.io/qt-6/qquaternion.html#qFuzzyCompare

    Parameters
    ----------

    a : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    b : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyCompare(const QQuaternion &a, const QQuaternion &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_fuzzy_compare_2', CuteMixin._valueOf(a),
        CuteMixin._valueOf(b),
    )

  @staticmethod
  @overload(QTransform, QTransform)
  def qFuzzyCompare(a: QTransform, b: QTransform) -> bool:
    """
    Calls Qt's 'bool qFuzzyCompare(const QTransform &a, const QTransform
    &b)': whether two of them are the same but for what calculating loses.

    'qFuzzyCompare' of QtCore compares two numbers.

    Qt's own words:
    https://doc.qt.io/qt-6/qquaternion.html#qFuzzyCompare

    Parameters
    ----------

    a : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    b : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyCompare(const QTransform &a, const QTransform &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_fuzzy_compare_3', CuteMixin._valueOf(a),
        CuteMixin._valueOf(b),
    )

  @staticmethod
  @overload(QVector2D, QVector2D)
  def qFuzzyCompare(a: QVector2D, b: QVector2D) -> bool:
    """
    Calls Qt's 'bool qFuzzyCompare(const QVector2D &a, const QVector2D &b)':
    whether two of them are the same but for what calculating loses.

    'qFuzzyCompare' of QtCore compares two numbers.

    Qt's own words:
    https://doc.qt.io/qt-6/qquaternion.html#qFuzzyCompare

    Parameters
    ----------

    a : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    b : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyCompare(const QVector2D &a, const QVector2D &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_fuzzy_compare_4', CuteMixin._valueOf(a),
        CuteMixin._valueOf(b),
    )

  @staticmethod
  @overload(QVector3D, QVector3D)
  def qFuzzyCompare(a: QVector3D, b: QVector3D) -> bool:
    """
    Calls Qt's 'bool qFuzzyCompare(const QVector3D &a, const QVector3D &b)':
    whether two of them are the same but for what calculating loses.

    'qFuzzyCompare' of QtCore compares two numbers.

    Qt's own words:
    https://doc.qt.io/qt-6/qquaternion.html#qFuzzyCompare

    Parameters
    ----------

    a : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    b : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyCompare(const QVector3D &a, const QVector3D &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_fuzzy_compare_5', CuteMixin._valueOf(a),
        CuteMixin._valueOf(b),
    )

  @staticmethod
  @overload(QVector4D, QVector4D)
  def qFuzzyCompare(a: QVector4D, b: QVector4D) -> bool:
    """
    Calls Qt's 'bool qFuzzyCompare(const QVector4D &a, const QVector4D &b)':
    whether two of them are the same but for what calculating loses.

    'qFuzzyCompare' of QtCore compares two numbers.

    Qt's own words:
    https://doc.qt.io/qt-6/qquaternion.html#qFuzzyCompare

    Parameters
    ----------

    a : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    b : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    Returns
    -------

    bool
      True or False.
    """
    #  bool qFuzzyCompare(const QVector4D &a, const QVector4D &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_q_fuzzy_compare_6', CuteMixin._valueOf(a),
        CuteMixin._valueOf(b),
    )


qFuzzyCompare = _Function.qFuzzyCompare
