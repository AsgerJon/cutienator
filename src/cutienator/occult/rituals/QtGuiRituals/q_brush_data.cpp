//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qbrush.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qbrush.h>

//  QBrushData::QBrushData()
extern "C" Q_DECL_EXPORT
QBrushData *ritual_ZN10QBrushDataC1Ev() {
  return new QBrushData();
}

//  QBrushData::~QBrushData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QBrushDataD1Ev(QBrushData *self) {
  delete self;
}

//  QBrushData::QBrushData(const QBrushData &a0)
extern "C" Q_DECL_EXPORT
QBrushData *ritual_ZN10QBrushDataC1ERKS_(const QBrushData *a0) {
  return new QBrushData(*a0);
}

//  QBrushData::QBrushData(QBrushData &&a0)
extern "C" Q_DECL_EXPORT
QBrushData *ritual_ZN10QBrushDataC1EOS_(QBrushData *a0) {
  return new QBrushData(std::move(*a0));
}

//  QBrushData &QBrushData::operator=(const QBrushData &a0)
extern "C" Q_DECL_EXPORT
QBrushData *ritual_ZN10QBrushDataaSERKS_(
    QBrushData *self,
    const QBrushData *a0) {
  return &(self->operator=(*a0));
}

//  QBrushData &QBrushData::operator=(QBrushData &&a0)
extern "C" Q_DECL_EXPORT
QBrushData *ritual_ZN10QBrushDataaSEOS_(QBrushData *self, QBrushData *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtGui/qcolor.h>
#include <QtGui/qtransform.h>

//  reads the data member QAtomicInt QBrushData::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_10QBrushData3ref(QBrushData *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QBrushData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_10QBrushData3ref(QBrushData *self, const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member Qt::BrushStyle QBrushData::style
extern "C" Q_DECL_EXPORT
Qt::BrushStyle ritual_get_10QBrushData5style(QBrushData *self) {
  return self->style;
}

//  writes the data member Qt::BrushStyle QBrushData::style
extern "C" Q_DECL_EXPORT
void ritual_set_10QBrushData5style(QBrushData *self, Qt::BrushStyle value) {
  self->style = value;
}

//  reads the data member QColor QBrushData::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_10QBrushData5color(QBrushData *self) {
  return &self->color;
}

//  writes the data member QColor QBrushData::color
extern "C" Q_DECL_EXPORT
void ritual_set_10QBrushData5color(QBrushData *self, const QColor *value) {
  self->color = *value;
}

//  reads the data member QTransform QBrushData::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_10QBrushData9transform(QBrushData *self) {
  return &self->transform;
}

//  writes the data member QTransform QBrushData::transform
extern "C" Q_DECL_EXPORT
void ritual_set_10QBrushData9transform(
    QBrushData *self,
    const QTransform *value) {
  self->transform = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBrushData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBrushData() {
  return new QMetaType(QMetaType::fromType<QBrushData>());
}
