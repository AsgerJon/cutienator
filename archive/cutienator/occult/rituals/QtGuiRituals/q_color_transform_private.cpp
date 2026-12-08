//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolortransform_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolortransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolortransform.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolorspace.h>
#include <QtGui/private/qcolorspace_p.h>
#include <QtGui/qcolortransform.h>
#include <QtGui/private/qcolorclut_p.h>
#include <QtGui/private/qcolormatrix_p.h>
#include <QtGui/private/qcolortransferfunction_p.h>
#include <QtGui/private/qcolortransform_p.h>
#include <QtGui/private/qicc_p.h>
#include <QtCore/qatomic.h>
#include <QtCore/qmath.h>
#include <QtGui/qtransform.h>
#include <QtCore/qdebug.h>
#include <QtGui/qcolortransform.h>
#include <QtGui/private/qcolortransform_p.h>
#include <QtGui/private/qcmyk_p.h>
#include <QtGui/private/qcolorclut_p.h>
#include <QtGui/private/qcolormatrix_p.h>
#include <QtGui/private/qcolorspace_p.h>
#include <QtGui/private/qcolortrc_p.h>
#include <QtGui/private/qcolortrclut_p.h>
#include <QtCore/qatomic.h>
#include <QtCore/qmath.h>
#include <QtGui/qcolor.h>
#include <QtGui/qimage.h>
#include <QtGui/qtransform.h>
#include <QtCore/private/qsimd_p.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qcolorspace.cpp, line 1324, as local:qcolorspace.cpp:compareElements
template<typename T>
static bool compareElements(const T &element, const QColorSpacePrivate::Element &other)
{
    return compareElement(element, std::get<T>(other));
}

//  from src/gui/painting/qcolortransform.cpp, line 1689, as local:qcolortransform.cpp:visitElement
static void visitElement(const QColorSpacePrivate::TransferElement &element, QColorVector *buffer, const qsizetype len)
{
    const bool doW = element.trc[3].isValid();
    for (qsizetype i = 0; i < len; ++i) {
        buffer[i].x = element.trc[0].apply(buffer[i].x);
        buffer[i].y = element.trc[1].apply(buffer[i].y);
        buffer[i].z = element.trc[2].apply(buffer[i].z);
        if (doW)
            buffer[i].w = element.trc[3].apply(buffer[i].w);
    }
}

//  from src/gui/painting/qcolorspace.cpp, line 514, as _ZNK18QColorSpacePrivate22isThreeComponentMatrixEv
inline bool QColorSpacePrivate::isThreeComponentMatrix() const
{
    return transformModel == QColorSpace::TransformModel::ThreeComponentMatrix;
}

//  from src/gui/painting/qcolortransform.cpp, line 1950, as _ZNK22QColorTransformPrivate8pcsAdaptEP12QColorVectorx
inline void QColorTransformPrivate::pcsAdapt(QColorVector *buffer, qsizetype count) const
{
    // Match Profile Connection Spaces (PCS):
    if (colorSpaceOut->isPcsLab && !colorSpaceIn->isPcsLab) {
        for (qsizetype j = 0; j < count; ++j)
            buffer[j] = buffer[j].xyzToLab();
    } else if (colorSpaceIn->isPcsLab && !colorSpaceOut->isPcsLab) {
        for (qsizetype j = 0; j < count; ++j)
            buffer[j] = buffer[j].labToXyz();
    }
}

//  from src/gui/painting/qcolorspace.cpp, line 1283, as local:qcolorspace.cpp:compareElement
static bool compareElement(const QColorSpacePrivate::TransferElement &element,
                           const QColorSpacePrivate::TransferElement &other)
{
    return element.trc[0] == other.trc[0]
        && element.trc[1] == other.trc[1]
        && element.trc[2] == other.trc[2]
        && element.trc[3] == other.trc[3];
}

//  from src/gui/painting/qcolorspace.cpp, line 1292, as local:qcolorspace.cpp:compareElement@1292
static bool compareElement(const QColorMatrix &element,
                           const QColorMatrix &other)
{
    return element == other;
}

//  from src/gui/painting/qcolorspace.cpp, line 1298, as local:qcolorspace.cpp:compareElement@1298
static bool compareElement(const QColorVector &element,
                           const QColorVector &other)
{
    return element == other;
}

//  from src/gui/painting/qcolorspace.cpp, line 1304, as local:qcolorspace.cpp:compareElement@1304
static bool compareElement(const QColorCLUT &element,
                           const QColorCLUT &other)
{
    if (element.gridPointsX != other.gridPointsX)
        return false;
    if (element.gridPointsY != other.gridPointsY)
        return false;
    if (element.gridPointsZ != other.gridPointsZ)
        return false;
    if (element.gridPointsW != other.gridPointsW)
        return false;
    if (element.table.size() != other.table.size())
        return false;
    for (qsizetype i = 0; i < element.table.size(); ++i) {
        if (element.table[i] != other.table[i])
            return false;
    }
    return true;
}

//  from src/gui/painting/qcolortransform.cpp, line 1701, as local:qcolortransform.cpp:visitElement@1701
static void visitElement(const QColorMatrix &element, QColorVector *buffer, const qsizetype len)
{
    for (qsizetype i = 0; i < len; ++i)
        buffer[i] = element.map(buffer[i]);
}

//  from src/gui/painting/qcolortransform.cpp, line 1707, as local:qcolortransform.cpp:visitElement@1707
static void visitElement(const QColorVector &offset, QColorVector *buffer, const qsizetype len)
{
    for (qsizetype i = 0; i < len; ++i)
        buffer[i] += offset;
}

//  from src/gui/painting/qcolortransform.cpp, line 1713, as local:qcolortransform.cpp:visitElement@1713
static void visitElement(const QColorCLUT &element, QColorVector *buffer, const qsizetype len)
{
    if (element.isEmpty())
        return;
    for (qsizetype i = 0; i < len; ++i)
        buffer[i] = element.apply(buffer[i]);
}

//  from src/gui/painting/qcolorspace.cpp, line 1345, as _ZNK18QColorSpacePrivate6equalsEPKS_
inline bool QColorSpacePrivate::equals(const QColorSpacePrivate *other) const
{
    if (!other)
        return false;

    if (namedColorSpace && other->namedColorSpace)
        return namedColorSpace == other->namedColorSpace;

    const bool valid1 = isValid();
    const bool valid2 = other->isValid();
    if (valid1 != valid2)
        return false;
    if (!valid1 && !valid2) {
        if (!iccProfile.isEmpty() || !other->iccProfile.isEmpty())
            return iccProfile == other->iccProfile;
        return false;
    }

    // At this point one or both color spaces are unknown, and must be compared in detail instead

    if (transformModel != other->transformModel)
        return false;

    if (!isThreeComponentMatrix()) {
        if (isPcsLab != other->isPcsLab)
            return false;
        if (colorModel != other->colorModel)
            return false;
        if (mAB.count() != other->mAB.count())
            return false;
        if (mBA.count() != other->mBA.count())
            return false;

        // Compare element types
        for (qsizetype i = 0; i < mAB.count(); ++i) {
            if (mAB[i].index() != other->mAB[i].index())
                return false;
        }
        for (qsizetype i = 0; i < mBA.count(); ++i) {
            if (mBA[i].index() != other->mBA[i].index())
                return false;
        }

        // Compare element contents
        for (qsizetype i = 0; i < mAB.count(); ++i) {
            if (!std::visit([&](auto &&elm) { return compareElements(elm, other->mAB[i]); }, mAB[i]))
                return false;
        }
        for (qsizetype i = 0; i < mBA.count(); ++i) {
            if (!std::visit([&](auto &&elm) { return compareElements(elm, other->mBA[i]); }, mBA[i]))
                return false;
        }

        return true;
    }

    if (primaries != QColorSpace::Primaries::Custom && other->primaries != QColorSpace::Primaries::Custom) {
        if (primaries != other->primaries)
            return false;
    } else {
        if (toXyz != other->toXyz)
            return false;
    }

    if (transferFunction != QColorSpace::TransferFunction::Custom && other->transferFunction != QColorSpace::TransferFunction::Custom) {
        if (transferFunction != other->transferFunction)
            return false;
        if (transferFunction == QColorSpace::TransferFunction::Gamma)
            return (qAbs(gamma - other->gamma) <= (1.0f / 512.0f));
        return true;
    }

    if (trc[0] != other->trc[0] ||
        trc[1] != other->trc[1] ||
        trc[2] != other->trc[2])
        return false;

    return true;
}

//  from src/gui/painting/qcolorspace.cpp, line 1251, as _ZNK18QColorSpacePrivate7isValidEv
inline bool QColorSpacePrivate::isValid() const noexcept
{
    if (!isThreeComponentMatrix())
        return !mAB.isEmpty();
    if (!toXyz.isValid())
        return false;
    if (colorModel == QColorSpace::ColorModel::Gray) {
        if (!trc[0].isValid())
            return false;
    } else if (colorModel == QColorSpace::ColorModel::Rgb){
        if (!trc[0].isValid() || !trc[1].isValid() || !trc[2].isValid())
            return false;
    } else {
        return false;
    }
    return true;
}

//  from src/gui/painting/qcolortransform.cpp, line 2051, as _ZNK22QColorTransformPrivate10isIdentityEv
inline bool QColorTransformPrivate::isIdentity() const
{
    if (colorSpaceIn == colorSpaceOut)
        return true;
    if (!colorMatrix.isIdentity())
        return false;
    if (colorSpaceIn && colorSpaceOut) {
        if (colorSpaceIn->equals(colorSpaceOut.constData()))
            return true;
        if (!colorSpaceIn->isThreeComponentMatrix() || !colorSpaceOut->isThreeComponentMatrix())
            return false;
        if (colorSpaceIn->transferFunction != colorSpaceOut->transferFunction)
            return false;
        if (colorSpaceIn->transferFunction == QColorSpace::TransferFunction::Custom) {
            return colorSpaceIn->trc[0] == colorSpaceOut->trc[0]
                && colorSpaceIn->trc[1] == colorSpaceOut->trc[1]
                && colorSpaceIn->trc[2] == colorSpaceOut->trc[2];
        }
    } else {
        if (colorSpaceIn && !colorSpaceIn->isThreeComponentMatrix())
            return false;
        if (colorSpaceOut && !colorSpaceOut->isThreeComponentMatrix())
            return false;
        if (colorSpaceIn && colorSpaceIn->transferFunction != QColorSpace::TransferFunction::Linear)
            return false;
        if (colorSpaceOut && colorSpaceOut->transferFunction != QColorSpace::TransferFunction::Linear)
            return false;
    }
    return true;
}

//  from src/gui/painting/qcolortransform.cpp, line 1724, as _ZNK22QColorTransformPrivate3mapE12QColorVector
inline QColorVector QColorTransformPrivate::map(QColorVector c) const
{
    if (colorSpaceIn->isThreeComponentMatrix()) {
        if (colorSpaceIn->lut.generated.loadAcquire()) {
            c.x = colorSpaceIn->lut[0]->toLinear(c.x);
            c.y = colorSpaceIn->lut[1]->toLinear(c.y);
            c.z = colorSpaceIn->lut[2]->toLinear(c.z);
        } else {
            c.x = colorSpaceIn->trc[0].apply(c.x);
            c.y = colorSpaceIn->trc[1].apply(c.y);
            c.z = colorSpaceIn->trc[2].apply(c.z);
        }
        c = colorMatrix.map(c);
    } else {
        // Do element based conversion
        for (auto &&element : colorSpaceIn->mAB)
            std::visit([&c](auto &&elm) { visitElement(elm, &c, 1); }, element);
    }
    c.x = std::clamp(c.x, 0.0f, 1.0f);
    c.y = std::clamp(c.y, 0.0f, 1.0f);
    c.z = std::clamp(c.z, 0.0f, 1.0f);

    // Match Profile Connection Spaces (PCS):
    if (colorSpaceOut->isPcsLab && !colorSpaceIn->isPcsLab)
        c = c.xyzToLab();
    else if (colorSpaceIn->isPcsLab && !colorSpaceOut->isPcsLab)
        c = c.labToXyz();

    if (colorSpaceOut->isThreeComponentMatrix()) {
        if (!colorSpaceIn->isThreeComponentMatrix()) {
            c = colorMatrix.map(c);
            c.x = std::clamp(c.x, 0.0f, 1.0f);
            c.y = std::clamp(c.y, 0.0f, 1.0f);
            c.z = std::clamp(c.z, 0.0f, 1.0f);
        }
        if (colorSpaceOut->lut.generated.loadAcquire()) {
            c.x = colorSpaceOut->lut[0]->fromLinear(c.x);
            c.y = colorSpaceOut->lut[1]->fromLinear(c.y);
            c.z = colorSpaceOut->lut[2]->fromLinear(c.z);
        } else {
            c.x = colorSpaceOut->trc[0].applyInverse(c.x);
            c.y = colorSpaceOut->trc[1].applyInverse(c.y);
            c.z = colorSpaceOut->trc[2].applyInverse(c.z);
        }
    } else {
        // Do element based conversion
        for (auto &&element : colorSpaceOut->mBA)
            std::visit([&c](auto &&elm) { visitElement(elm, &c, 1); }, element);
        c.x = std::clamp(c.x, 0.0f, 1.0f);
        c.y = std::clamp(c.y, 0.0f, 1.0f);
        c.z = std::clamp(c.z, 0.0f, 1.0f);
    }
    return c;
}

//  from src/gui/painting/qcolortransform.cpp, line 1782, as _ZNK22QColorTransformPrivate11mapExtendedE12QColorVector
inline QColorVector QColorTransformPrivate::mapExtended(QColorVector c) const
{
    if (colorSpaceIn->isThreeComponentMatrix()) {
        c.x = colorSpaceIn->trc[0].applyExtended(c.x);
        c.y = colorSpaceIn->trc[1].applyExtended(c.y);
        c.z = colorSpaceIn->trc[2].applyExtended(c.z);
        c = colorMatrix.map(c);
    } else {
        // Do element based conversion
        for (auto &&element : colorSpaceIn->mAB)
            std::visit([&c](auto &&elm) { visitElement(elm, &c, 1); }, element);
    }

    // Match Profile Connection Spaces (PCS):
    if (colorSpaceOut->isPcsLab && !colorSpaceIn->isPcsLab)
        c = c.xyzToLab();
    else if (colorSpaceIn->isPcsLab && !colorSpaceOut->isPcsLab)
        c = c.labToXyz();

    if (colorSpaceOut->isThreeComponentMatrix()) {
        if (!colorSpaceIn->isThreeComponentMatrix())
            c = colorMatrix.map(c);
        c.x = colorSpaceOut->trc[0].applyInverseExtended(c.x);
        c.y = colorSpaceOut->trc[1].applyInverseExtended(c.y);
        c.z = colorSpaceOut->trc[2].applyInverseExtended(c.z);
    } else {
        // Do element based conversion
        for (auto &&element : colorSpaceOut->mBA)
            std::visit([&c](auto &&elm) { visitElement(elm, &c, 1); }, element);
    }
    return c;
}
//  -----------------------------------------------------------------------

//  QColorTransformPrivate *QColorTransformPrivate::get(const QColorTransform
//      &q)
extern "C" Q_DECL_EXPORT
QColorTransformPrivate *ritual_ZN22QColorTransformPrivate3getERK15QColorTransform(
    const QColorTransform *q) {
  return QColorTransformPrivate::get(*q);
}

//  void QColorTransformPrivate::prepare()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QColorTransformPrivate7prepareEv(
    QColorTransformPrivate *self) {
  self->prepare();
}

//  void QColorTransformPrivate::pcsAdapt(QColorVector *buffer, qsizetype
//      len) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QColorTransformPrivate8pcsAdaptEP12QColorVectorx(
    const QColorTransformPrivate *self,
    QColorVector *buffer,
    qsizetype len) {
  self->pcsAdapt(buffer, len);
}

//  QColorTransformPrivate::~QColorTransformPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QColorTransformPrivateD1Ev(QColorTransformPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/private/qcolormatrix_p.h>

//  QColorTransformPrivate::QColorTransformPrivate()
extern "C" Q_DECL_EXPORT
QColorTransformPrivate *ritual_ZN22QColorTransformPrivateC1Ev() {
  return new QColorTransformPrivate();
}

//  QColorTransformPrivate::QColorTransformPrivate(const
//      QColorTransformPrivate &other)
extern "C" Q_DECL_EXPORT
QColorTransformPrivate *ritual_ZN22QColorTransformPrivateC1ERKS_(
    const QColorTransformPrivate *other) {
  return new QColorTransformPrivate(*other);
}

//  reads the data member QColorMatrix QColorTransformPrivate::colorMatrix
extern "C" Q_DECL_EXPORT
QColorMatrix *ritual_get_22QColorTransformPrivate11colorMatrix(
    QColorTransformPrivate *self) {
  return &self->colorMatrix;
}

//  writes the data member QColorMatrix QColorTransformPrivate::colorMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransformPrivate11colorMatrix(
    QColorTransformPrivate *self,
    const QColorMatrix *value) {
  self->colorMatrix = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QColorTransformPrivate::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QColorTransformPrivate10isIdentityEv(
    const QColorTransformPrivate *self) {
  return self->isIdentity();
}

//  QColorVector QColorTransformPrivate::map(QColorVector color) const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK22QColorTransformPrivate3mapE12QColorVector(
    const QColorTransformPrivate *self,
    const QColorVector *color) {
  return new QColorVector(self->map(*color));
}

//  QColorVector QColorTransformPrivate::mapExtended(QColorVector color)
//      const
extern "C" Q_DECL_EXPORT
QColorVector *ritual_ZNK22QColorTransformPrivate11mapExtendedE12QColorVector(
    const QColorTransformPrivate *self,
    const QColorVector *color) {
  return new QColorVector(self->mapExtended(*color));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorTransformPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorTransformPrivate() {
  return new QMetaType(QMetaType::fromType<QColorTransformPrivate>());
}
