//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QConicalGradientData::~QConicalGradientData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QConicalGradientDataD1Ev(QConicalGradientData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QConicalGradientData::QConicalGradientData()
extern "C" Q_DECL_EXPORT
QConicalGradientData *ritual_ZN20QConicalGradientDataC1Ev() {
  return new QConicalGradientData();
}

//  QConicalGradientData::QConicalGradientData(const QConicalGradientData
//      &other)
extern "C" Q_DECL_EXPORT
QConicalGradientData *ritual_ZN20QConicalGradientDataC1ERKS_(
    const QConicalGradientData *other) {
  return new QConicalGradientData(*other);
}

//  reads the data member qreal QConicalGradientData::angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QConicalGradientData5angle(QConicalGradientData *self) {
  return self->angle;
}

//  writes the data member qreal QConicalGradientData::angle
extern "C" Q_DECL_EXPORT
void ritual_set_20QConicalGradientData5angle(
    QConicalGradientData *self,
    qreal value) {
  self->angle = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QConicalGradientData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QConicalGradientData() {
  return new QMetaType(QMetaType::fromType<QConicalGradientData>());
}
