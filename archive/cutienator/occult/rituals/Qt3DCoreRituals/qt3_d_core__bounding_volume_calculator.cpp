//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qgeometryview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qgeometryview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qgeometryview.h>
#include <Qt3DCore/private/qgeometryview_p.h>
#include <Qt3DCore/private/qgeometry_p.h>
#include <Qt3DCore/private/buffervisitor_p.h>
#include <Qt3DCore/QAttribute>
#include <Qt3DCore/QBuffer>
#include <Qt3DCore/private/vector3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/core/geometry/qgeometryview.cpp, line 19, as local:qgeometryview.cpp:FindExtremePoints
namespace Qt3DCore {
namespace {
class FindExtremePoints : public Buffer3fVisitor
{
public:
    FindExtremePoints()
        : Buffer3fVisitor()
          , xMin(0.0f), xMax(0.0f), yMin(0.0f), yMax(0.0f), zMin(0.0f), zMax(0.0f)
    { }

    float xMin, xMax, yMin, yMax, zMin, zMax;
    Vector3D xMinPt, xMaxPt, yMinPt, yMaxPt, zMinPt, zMaxPt;

    void visit(uint ndx, float x, float y, float z) override
    {
        if (ndx) {
            if (x < xMin) {
                xMin = x;
                xMinPt = Vector3D(x, y, z);
            }
            if (x > xMax) {
                xMax = x;
                xMaxPt = Vector3D(x, y, z);
            }
            if (y < yMin) {
                yMin = y;
                yMinPt = Vector3D(x, y, z);
            }
            if (y > yMax) {
                yMax = y;
                yMaxPt = Vector3D(x, y, z);
            }
            if (z < zMin) {
                zMin = z;
                zMinPt = Vector3D(x, y, z);
            }
            if (z > zMax) {
                zMax = z;
                zMaxPt = Vector3D(x, y, z);
            }
        } else {
            xMin = xMax = x;
            yMin = yMax = y;
            zMin = zMax = z;
            xMinPt = xMaxPt = yMinPt = yMaxPt = zMinPt = zMaxPt = Vector3D(x, y, z);
        }
    }
};
}  // namespace
}  // namespace Qt3DCore

//  from ../qt3d/src/core/geometry/qgeometryview.cpp, line 66, as local:qgeometryview.cpp:FindMaxDistantPoint
namespace Qt3DCore {
namespace {
class FindMaxDistantPoint : public Buffer3fVisitor
{
public:
    FindMaxDistantPoint()
        : Buffer3fVisitor()
    { }

    float maxLengthSquared = 0.0f;
    bool setReferencePoint = false;
    bool hasNoPoints = true;
    Vector3D maxDistPt;
    Vector3D referencePt;

    void visit(uint ndx, float x, float y, float z) override
    {
        Q_UNUSED(ndx);
        const Vector3D p = Vector3D(x, y, z);

        if (hasNoPoints && setReferencePoint) {
            maxLengthSquared = 0.0f;
            referencePt = p;
        }
        const float lengthSquared = (p - referencePt).lengthSquared();
        if ( lengthSquared >= maxLengthSquared ) {
            maxDistPt = p;
            maxLengthSquared = lengthSquared;
        }
        hasNoPoints = false;
    }
};
}  // namespace
}  // namespace Qt3DCore

//  from ../qt3d/src/core/geometry/qgeometryview.cpp, line 99, as _ZN8Qt3DCore24BoundingVolumeCalculator5applyEPNS_10QAttributeES2_ibi
namespace Qt3DCore {
inline bool BoundingVolumeCalculator::apply(QAttribute *positionAttribute,
                                     QAttribute *indexAttribute,
                                     int drawVertexCount,
                                     bool primitiveRestartEnabled,
                                     int primitiveRestartIndex)
{
    m_radius = -1.f;

    FindExtremePoints findExtremePoints;
    if (!findExtremePoints.apply(positionAttribute, indexAttribute, drawVertexCount,
                                 primitiveRestartEnabled, primitiveRestartIndex)) {
        return false;
    }

    m_min = QVector3D(findExtremePoints.xMin, findExtremePoints.yMin, findExtremePoints.zMin);
    m_max = QVector3D(findExtremePoints.xMax, findExtremePoints.yMax, findExtremePoints.zMax);

    FindMaxDistantPoint maxDistantPointY;
    maxDistantPointY.setReferencePoint = true;
    if (!maxDistantPointY.apply(positionAttribute, indexAttribute, drawVertexCount,
                                primitiveRestartEnabled, primitiveRestartIndex)) {
        return false;
    }
    if (maxDistantPointY.hasNoPoints)
        return false;

    //const Vector3D x = maxDistantPointY.referencePt;
    const Vector3D y = maxDistantPointY.maxDistPt;

    FindMaxDistantPoint maxDistantPointZ;
    maxDistantPointZ.setReferencePoint = false;
    maxDistantPointZ.referencePt = y;
    if (!maxDistantPointZ.apply(positionAttribute, indexAttribute, drawVertexCount,
                                primitiveRestartEnabled, primitiveRestartIndex))
        return false;
    const Vector3D z = maxDistantPointZ.maxDistPt;
    const Vector3D center = (y + z) * .5f;

    FindMaxDistantPoint maxDistantPointCenter;
    maxDistantPointCenter.setReferencePoint = false;
    maxDistantPointCenter.referencePt = center;
    if (!maxDistantPointCenter.apply(positionAttribute, indexAttribute, drawVertexCount,
                                     primitiveRestartEnabled, primitiveRestartIndex))
        return false;

    const float radius = (center - maxDistantPointCenter.maxDistPt).length();

    if (center == Vector3D{} && radius < 0.f)
        return false;

    m_radius = radius;
    m_center = QVector3D{ center.x(), center.y(), center.z() };

    return true;
}
}  // namespace Qt3DCore
//  -----------------------------------------------------------------------

//  Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator()
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeCalculator *ritual_ZN8Qt3DCore24BoundingVolumeCalculatorC1Ev() {
  return new Qt3DCore::BoundingVolumeCalculator();
}

//  const QVector3D Qt3DCore::BoundingVolumeCalculator::min() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore24BoundingVolumeCalculator3minEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return new QVector3D(self->min());
}

//  const QVector3D Qt3DCore::BoundingVolumeCalculator::max() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore24BoundingVolumeCalculator3maxEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return new QVector3D(self->max());
}

//  const QVector3D Qt3DCore::BoundingVolumeCalculator::center() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK8Qt3DCore24BoundingVolumeCalculator6centerEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return new QVector3D(self->center());
}

//  float Qt3DCore::BoundingVolumeCalculator::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK8Qt3DCore24BoundingVolumeCalculator6radiusEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return self->radius();
}

//  bool Qt3DCore::BoundingVolumeCalculator::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore24BoundingVolumeCalculator7isValidEv(
    const Qt3DCore::BoundingVolumeCalculator *self) {
  return self->isValid();
}

//  Qt3DCore::BoundingVolumeCalculator::~BoundingVolumeCalculator()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore24BoundingVolumeCalculatorD1Ev(
    Qt3DCore::BoundingVolumeCalculator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator(const
//      Qt3DCore::BoundingVolumeCalculator &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::BoundingVolumeCalculator *ritual_ZN8Qt3DCore24BoundingVolumeCalculatorC1ERKS0_(
    const Qt3DCore::BoundingVolumeCalculator *other) {
  return new Qt3DCore::BoundingVolumeCalculator(*other);
}

//  reads the data member QVector3D Qt3DCore::BoundingVolumeCalculator::m_min
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore24BoundingVolumeCalculator5m_min(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return &self->m_min;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_min
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator5m_min(
    Qt3DCore::BoundingVolumeCalculator *self,
    const QVector3D *value) {
  self->m_min = *value;
}

//  reads the data member QVector3D Qt3DCore::BoundingVolumeCalculator::m_max
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore24BoundingVolumeCalculator5m_max(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return &self->m_max;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_max
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator5m_max(
    Qt3DCore::BoundingVolumeCalculator *self,
    const QVector3D *value) {
  self->m_max = *value;
}

//  reads the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_center
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore24BoundingVolumeCalculator8m_center(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return &self->m_center;
}

//  writes the data member QVector3D
//      Qt3DCore::BoundingVolumeCalculator::m_center
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator8m_center(
    Qt3DCore::BoundingVolumeCalculator *self,
    const QVector3D *value) {
  self->m_center = *value;
}

//  reads the data member float Qt3DCore::BoundingVolumeCalculator::m_radius
extern "C" Q_DECL_EXPORT
float ritual_get_8Qt3DCore24BoundingVolumeCalculator8m_radius(
    Qt3DCore::BoundingVolumeCalculator *self) {
  return self->m_radius;
}

//  writes the data member float Qt3DCore::BoundingVolumeCalculator::m_radius
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore24BoundingVolumeCalculator8m_radius(
    Qt3DCore::BoundingVolumeCalculator *self,
    float value) {
  self->m_radius = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool Qt3DCore::BoundingVolumeCalculator::apply(QAttribute
//      *positionAttribute, QAttribute *indexAttribute, int drawVertexCount,
//      bool primitiveRestartEnabled, int primitiveRestartIndex)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8Qt3DCore24BoundingVolumeCalculator5applyEPNS_10QAttributeES2_ibi(
    Qt3DCore::BoundingVolumeCalculator *self,
    Qt3DCore::QAttribute *positionAttribute,
    Qt3DCore::QAttribute *indexAttribute,
    int drawVertexCount,
    bool primitiveRestartEnabled,
    int primitiveRestartIndex) {
  return self->apply(
      positionAttribute,
      indexAttribute,
      drawVertexCount,
      primitiveRestartEnabled,
      primitiveRestartIndex);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::BoundingVolumeCalculator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_BoundingVolumeCalculator() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::BoundingVolumeCalculator>());
}
