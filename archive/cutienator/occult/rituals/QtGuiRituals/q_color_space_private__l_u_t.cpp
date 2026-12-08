//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolorspace_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolorspace_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QColorSpacePrivate::LUT::LUT()
extern "C" Q_DECL_EXPORT
QColorSpacePrivate::LUT *ritual_ZN18QColorSpacePrivate3LUTC1Ev() {
  return new QColorSpacePrivate::LUT();
}

//  QColorSpacePrivate::LUT::~LUT()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QColorSpacePrivate3LUTD1Ev(QColorSpacePrivate::LUT *self) {
  delete self;
}

//  QColorSpacePrivate::LUT::LUT(const LUT &other)
extern "C" Q_DECL_EXPORT
QColorSpacePrivate::LUT *ritual_ZN18QColorSpacePrivate3LUTC1ERKS0_(
    const QColorSpacePrivate::LUT *other) {
  return new QColorSpacePrivate::LUT(*other);
}

//  std::shared_ptr<QColorTrcLut> &QColorSpacePrivate::LUT::operator[](int i)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QColorTrcLut> *ritual_ZN18QColorSpacePrivate3LUTixEi(
    QColorSpacePrivate::LUT *self,
    int i) {
  return &(self->operator[](i));
}

//  const std::shared_ptr<QColorTrcLut>
//      &QColorSpacePrivate::LUT::operator[](int i) const
extern "C" Q_DECL_EXPORT
const std::shared_ptr<QColorTrcLut> *ritual_ZNK18QColorSpacePrivate3LUTixEi(
    const QColorSpacePrivate::LUT *self,
    int i) {
  return &(self->operator[](i));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QColorSpacePrivate::LUT::generated
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_18QColorSpacePrivate3LUT9generated(
    QColorSpacePrivate::LUT *self) {
  return &self->generated;
}

//  writes the data member QAtomicInt QColorSpacePrivate::LUT::generated
extern "C" Q_DECL_EXPORT
void ritual_set_18QColorSpacePrivate3LUT9generated(
    QColorSpacePrivate::LUT *self,
    const QAtomicInt *value) {
  self->generated = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/private/qcolortrclut_p.h>

//  a std::shared_ptr<QColorTrcLut> Python holds (get)
extern "C" Q_DECL_EXPORT
QColorTrcLut *ritual_get_QColorSpacePrivate_LUT__ssp_QColorTrcLut(
    std::shared_ptr<QColorTrcLut> *self) {
  return self->get();
}

//  a std::shared_ptr<QColorTrcLut> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QColorTrcLut> *ritual_share_QColorSpacePrivate_LUT__ssp_QColorTrcLut(
    QColorTrcLut *self) {
  return new std::shared_ptr<QColorTrcLut>(self);
}

//  a std::shared_ptr<QColorTrcLut> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QColorSpacePrivate_LUT__ssp_QColorTrcLut(
    std::shared_ptr<QColorTrcLut> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorSpacePrivate::LUT, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorSpacePrivate_LUT() {
  return new QMetaType(QMetaType::fromType<QColorSpacePrivate::LUT>());
}
