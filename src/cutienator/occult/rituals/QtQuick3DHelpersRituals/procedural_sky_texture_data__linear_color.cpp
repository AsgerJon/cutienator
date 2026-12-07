//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DHelpe
//  rs/6.12.0/QtQuick3DHelpers/private/proceduralskytexturedata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/proceduralskytexturedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/proceduralskytexturedata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendertexturedata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderimage_p.h>
#include <QtGui/qquaternion.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/helpers/proceduralskytexturedata.cpp, line 510, as _ZN24ProceduralSkyTextureData11LinearColorC1ERK6QColor
inline ProceduralSkyTextureData::LinearColor::LinearColor(const QColor &color)
{
    const float red = color.redF();
    const float green = color.greenF();
    const float blue = color.blueF();
    const float alpha = color.alphaF();

    r = red < 0.04045 ? red * (1.0 / 12.92) : qPow((red + 0.055) * (1.0 / (1 + 0.055)), 2.4),
    g = green < 0.04045 ? green * (1.0 / 12.92) : qPow((green + 0.055) * (1.0 / (1 + 0.055)), 2.4),
    b = blue < 0.04045 ? blue * (1.0 / 12.92) : qPow((blue + 0.055) * (1.0 / (1 + 0.055)), 2.4),
    a = alpha;
}

//  from ../qtquick3d/src/helpers/proceduralskytexturedata.cpp, line 523, as _ZNK24ProceduralSkyTextureData11LinearColor11interpolateERKS0_f
inline ProceduralSkyTextureData::LinearColor ProceduralSkyTextureData::LinearColor::interpolate(const ProceduralSkyTextureData::LinearColor &color, float value) const
{
    LinearColor copy = *this;

    copy.r += (value * (color.r - r));
    copy.g += (value * (color.g - g));
    copy.b += (value * (color.b - b));
    copy.a += (value * (color.a - a));

    return copy;
}

//  from ../qtquick3d/src/helpers/proceduralskytexturedata.cpp, line 535, as _ZNK24ProceduralSkyTextureData11LinearColor5blendERKS0_
inline ProceduralSkyTextureData::LinearColor ProceduralSkyTextureData::LinearColor::blend(const ProceduralSkyTextureData::LinearColor &color) const
{
    LinearColor copy;
    float sa = 1.0 - color.a;
    copy.a = a * sa + color.a;
    if (copy.a == 0) {
        return LinearColor();
    } else {
        copy.r = (r * a * sa + color.r * color.a) / copy.a;
        copy.g = (g * a * sa + color.g * color.a) / copy.a;
        copy.b = (b * a * sa + color.b * color.a) / copy.a;
    }
    return copy;
}

//  from ../qtquick3d/src/helpers/proceduralskytexturedata.cpp, line 579, as _ZNK24ProceduralSkyTextureData11LinearColor10toRGBE9995Ev
inline quint32 ProceduralSkyTextureData::LinearColor::toRGBE9995() const
{
    const float pow2to9 = 512.0f;
    const float B = 15.0f;
    const float N = 9.0f;

    float sharedExp = 65408.000f;

    float cRed = qMax(0.0f, qMin(sharedExp, r));
    float cGreen = qMax(0.0f, qMin(sharedExp, g));
    float cBlue = qMax(0.0f, qMin(sharedExp, b));

    float cMax = qMax(cRed, qMax(cGreen, cBlue));

    float expp = qMax(-B - 1.0f, floor(std::log(cMax) / M_LN2)) + 1.0f + B;

    float sMax = (float)floor((cMax / qPow(2.0f, expp - B - N)) + 0.5f);

    float exps = expp + 1.0f;

    if (0.0 <= sMax && sMax < pow2to9) {
        exps = expp;
    }

    float sRed = qFloor((cRed / pow(2.0f, exps - B - N)) + 0.5f);
    float sGreen = qFloor((cGreen / pow(2.0f, exps - B - N)) + 0.5f);
    float sBlue = qFloor((cBlue / pow(2.0f, exps - B - N)) + 0.5f);

    return (quint32(lrintf(sRed)) & 0x1FF) |
           ((quint32(lrintf(sGreen)) & 0x1FF) << 9) |
           ((quint32(lrintf(sBlue)) & 0x1FF) << 18) |
           ((quint32(lrintf(exps)) & 0x1F) << 27);
}

//  from ../qtquick3d/src/helpers/proceduralskytexturedata.cpp, line 550, as _ZNK24ProceduralSkyTextureData11LinearColor7toRGBA8Ev
inline quint32 ProceduralSkyTextureData::LinearColor::toRGBA8() const
{
    return (quint32(lrintf(r)) & 0xFF) |
           ((quint32(lrintf(g)) & 0xFF) << 8) |
           ((quint32(lrintf(b)) & 0xFF) << 16) |
            ((quint32(lrintf(a)) & 0xFF) << 24);
}

//  from ../qtquick3d/src/helpers/proceduralskytexturedata.cpp, line 558, as _ZNK24ProceduralSkyTextureData11LinearColor7toRGBE8Ev
inline quint32 ProceduralSkyTextureData::LinearColor::toRGBE8() const
{
    float v = 0.0f;
    int exp = 0;

    v = r;
    if (g > v)
        v = g;
    if (b > v)
        v = b;

    v = frexp(v, &exp) * 256.0f / v;
    quint32 result = 0;
    quint8 *components = reinterpret_cast<quint8*>(&result);
    components[0] = quint8(r * v);
    components[1] = quint8(g * v);
    components[2] = quint8(b * v);
    components[3] = quint8(exp + 128);
    return result;
}
//  -----------------------------------------------------------------------

//  ProceduralSkyTextureData::LinearColor::LinearColor(const QColor &color)
extern "C" Q_DECL_EXPORT
ProceduralSkyTextureData::LinearColor *ritual_ZN24ProceduralSkyTextureData11LinearColorC1ERK6QColor(
    const QColor *color) {
  return new ProceduralSkyTextureData::LinearColor(*color);
}

//  ProceduralSkyTextureData::LinearColor::LinearColor()
extern "C" Q_DECL_EXPORT
ProceduralSkyTextureData::LinearColor *ritual_ZN24ProceduralSkyTextureData11LinearColorC1Ev() {
  return new ProceduralSkyTextureData::LinearColor();
}

//  LinearColor ProceduralSkyTextureData::LinearColor::interpolate(const
//      LinearColor &color, float value) const
extern "C" Q_DECL_EXPORT
ProceduralSkyTextureData::LinearColor *ritual_ZNK24ProceduralSkyTextureData11LinearColor11interpolateERKS0_f(
    const ProceduralSkyTextureData::LinearColor *self,
    const ProceduralSkyTextureData::LinearColor *color,
    float value) {
  return new ProceduralSkyTextureData::LinearColor(
      self->interpolate(
          *color,
          value));
}

//  LinearColor ProceduralSkyTextureData::LinearColor::blend(const
//      LinearColor &color) const
extern "C" Q_DECL_EXPORT
ProceduralSkyTextureData::LinearColor *ritual_ZNK24ProceduralSkyTextureData11LinearColor5blendERKS0_(
    const ProceduralSkyTextureData::LinearColor *self,
    const ProceduralSkyTextureData::LinearColor *color) {
  return new ProceduralSkyTextureData::LinearColor(self->blend(*color));
}

//  quint32 ProceduralSkyTextureData::LinearColor::toRGBE9995() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK24ProceduralSkyTextureData11LinearColor10toRGBE9995Ev(
    const ProceduralSkyTextureData::LinearColor *self) {
  return self->toRGBE9995();
}

//  quint32 ProceduralSkyTextureData::LinearColor::toRGBA8() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK24ProceduralSkyTextureData11LinearColor7toRGBA8Ev(
    const ProceduralSkyTextureData::LinearColor *self) {
  return self->toRGBA8();
}

//  quint32 ProceduralSkyTextureData::LinearColor::toRGBE8() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK24ProceduralSkyTextureData11LinearColor7toRGBE8Ev(
    const ProceduralSkyTextureData::LinearColor *self) {
  return self->toRGBE8();
}

//  reads the data member float ProceduralSkyTextureData::LinearColor::r
extern "C" Q_DECL_EXPORT
float ritual_get_24ProceduralSkyTextureData11LinearColor1r(
    ProceduralSkyTextureData::LinearColor *self) {
  return self->r;
}

//  writes the data member float ProceduralSkyTextureData::LinearColor::r
extern "C" Q_DECL_EXPORT
void ritual_set_24ProceduralSkyTextureData11LinearColor1r(
    ProceduralSkyTextureData::LinearColor *self,
    float value) {
  self->r = value;
}

//  reads the data member float ProceduralSkyTextureData::LinearColor::g
extern "C" Q_DECL_EXPORT
float ritual_get_24ProceduralSkyTextureData11LinearColor1g(
    ProceduralSkyTextureData::LinearColor *self) {
  return self->g;
}

//  writes the data member float ProceduralSkyTextureData::LinearColor::g
extern "C" Q_DECL_EXPORT
void ritual_set_24ProceduralSkyTextureData11LinearColor1g(
    ProceduralSkyTextureData::LinearColor *self,
    float value) {
  self->g = value;
}

//  reads the data member float ProceduralSkyTextureData::LinearColor::b
extern "C" Q_DECL_EXPORT
float ritual_get_24ProceduralSkyTextureData11LinearColor1b(
    ProceduralSkyTextureData::LinearColor *self) {
  return self->b;
}

//  writes the data member float ProceduralSkyTextureData::LinearColor::b
extern "C" Q_DECL_EXPORT
void ritual_set_24ProceduralSkyTextureData11LinearColor1b(
    ProceduralSkyTextureData::LinearColor *self,
    float value) {
  self->b = value;
}

//  reads the data member float ProceduralSkyTextureData::LinearColor::a
extern "C" Q_DECL_EXPORT
float ritual_get_24ProceduralSkyTextureData11LinearColor1a(
    ProceduralSkyTextureData::LinearColor *self) {
  return self->a;
}

//  writes the data member float ProceduralSkyTextureData::LinearColor::a
extern "C" Q_DECL_EXPORT
void ritual_set_24ProceduralSkyTextureData11LinearColor1a(
    ProceduralSkyTextureData::LinearColor *self,
    float value) {
  self->a = value;
}

//  a ProceduralSkyTextureData::LinearColor a ritual of
//      ProceduralSkyTextureData::LinearColor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_ProceduralSkyTextureData_LinearColor__ProceduralSkyTextureData_LinearColor(
    ProceduralSkyTextureData::LinearColor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  ProceduralSkyTextureData::LinearColor::~LinearColor()
extern "C" Q_DECL_EXPORT
void ritual_ZN24ProceduralSkyTextureData11LinearColorD1Ev(
    ProceduralSkyTextureData::LinearColor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ProceduralSkyTextureData::LinearColor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ProceduralSkyTextureData_LinearColor() {
  return new QMetaType(QMetaType::fromType<ProceduralSkyTextureData::LinearColor>());
}
