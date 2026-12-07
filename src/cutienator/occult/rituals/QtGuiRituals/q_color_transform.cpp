//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qcolortransform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qcolortransform.h>
#include <QtGui/qrgba64.h>
#include <QtGui/qcolor.h>

//  QColorTransform::QColorTransform()
extern "C" Q_DECL_EXPORT
QColorTransform *ritual_ZN15QColorTransformC1Ev() {
  return new QColorTransform();
}

//  QColorTransform::~QColorTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QColorTransformD1Ev(QColorTransform *self) {
  delete self;
}

//  QColorTransform::QColorTransform(const QColorTransform &colorTransform)
extern "C" Q_DECL_EXPORT
QColorTransform *ritual_ZN15QColorTransformC1ERKS_(
    const QColorTransform *colorTransform) {
  return new QColorTransform(*colorTransform);
}

//  QColorTransform::QColorTransform(QColorTransform &&colorTransform)
extern "C" Q_DECL_EXPORT
QColorTransform *ritual_ZN15QColorTransformC1EOS_(
    QColorTransform *colorTransform) {
  return new QColorTransform(std::move(*colorTransform));
}

//  QColorTransform &QColorTransform::operator=(const QColorTransform &other)
extern "C" Q_DECL_EXPORT
QColorTransform *ritual_ZN15QColorTransformaSERKS_(
    QColorTransform *self,
    const QColorTransform *other) {
  return &(self->operator=(*other));
}

//  QColorTransform &QColorTransform::operator=(QColorTransform &&other)
extern "C" Q_DECL_EXPORT
QColorTransform *ritual_ZN15QColorTransformaSEOS_(
    QColorTransform *self,
    QColorTransform *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QColorTransform::swap(QColorTransform &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QColorTransform4swapERS_(
    QColorTransform *self,
    QColorTransform *other) {
  self->swap(*other);
}

//  bool QColorTransform::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QColorTransform10isIdentityEv(const QColorTransform *self) {
  return self->isIdentity();
}

//  QRgb QColorTransform::map(QRgb argb) const
extern "C" Q_DECL_EXPORT
QRgb ritual_ZNK15QColorTransform3mapEj(
    const QColorTransform *self,
    QRgb argb) {
  return self->map(argb);
}

//  QRgba64 QColorTransform::map(QRgba64 rgba64) const
extern "C" Q_DECL_EXPORT
QRgba64 *ritual_ZNK15QColorTransform3mapE7QRgba64(
    const QColorTransform *self,
    const QRgba64 *rgba64) {
  return new QRgba64(self->map(*rgba64));
}

//  QColor QColorTransform::map(const QColor &color) const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK15QColorTransform3mapERK6QColor(
    const QColorTransform *self,
    const QColor *color) {
  return new QColor(self->map(*color));
}

//  bool operator==(const QColorTransform &ct1, const QColorTransform &ct2)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK15QColorTransformS1_(
    const QColorTransform *ct1,
    const QColorTransform *ct2) {
  return operator==(*ct1, *ct2);
}

//  bool operator!=(const QColorTransform &ct1, const QColorTransform &ct2)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK15QColorTransformS1_(
    const QColorTransform *ct1,
    const QColorTransform *ct2) {
  return operator!=(*ct1, *ct2);
}

//  bool QColorTransform::compare(const QColorTransform &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QColorTransform7compareERKS_(
    const QColorTransform *self,
    const QColorTransform *other) {
  return self->compare(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRgbaFloat16 QColorTransform::map(QRgbaFloat16 rgbafp16) const
extern "C" Q_DECL_EXPORT
QRgbaFloat16 *ritual_ZNK15QColorTransform3mapE10QRgbaFloatI8qfloat16E(
    const QColorTransform *self,
    const QRgbaFloat16 *rgbafp16) {
  return new QRgbaFloat16(self->map(*rgbafp16));
}

//  QRgbaFloat32 QColorTransform::map(QRgbaFloat32 rgbafp32) const
extern "C" Q_DECL_EXPORT
QRgbaFloat32 *ritual_ZNK15QColorTransform3mapE10QRgbaFloatIfE(
    const QColorTransform *self,
    const QRgbaFloat32 *rgbafp32) {
  return new QRgbaFloat32(self->map(*rgbafp32));
}

//  a QRgbaFloat16 a ritual of QColorTransform gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QColorTransform__QRgbaFloat16(QRgbaFloat16 *self) {
  delete self;
}

//  a QRgbaFloat32 a ritual of QColorTransform gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QColorTransform__QRgbaFloat32(QRgbaFloat32 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorTransform, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorTransform() {
  return new QMetaType(QMetaType::fromType<QColorTransform>());
}
