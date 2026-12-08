//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qregion.h>
#include <QtCore/qmetatype.h>

//  QStyleHintReturnMask::QStyleHintReturnMask()
extern "C" Q_DECL_EXPORT
QStyleHintReturnMask *ritual_ZN20QStyleHintReturnMaskC1Ev() {
  return new QStyleHintReturnMask();
}

//  QStyleHintReturnMask::~QStyleHintReturnMask()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleHintReturnMaskD1Ev(QStyleHintReturnMask *self) {
  delete self;
}

//  QStyleHintReturnMask::QStyleHintReturnMask(const QStyleHintReturnMask
//      &other)
extern "C" Q_DECL_EXPORT
QStyleHintReturnMask *ritual_ZN20QStyleHintReturnMaskC1ERKS_(
    const QStyleHintReturnMask *other) {
  return new QStyleHintReturnMask(*other);
}

//  reads the data member QRegion QStyleHintReturnMask::region
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_20QStyleHintReturnMask6region(
    QStyleHintReturnMask *self) {
  return &self->region;
}

//  writes the data member QRegion QStyleHintReturnMask::region
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleHintReturnMask6region(
    QStyleHintReturnMask *self,
    const QRegion *value) {
  self->region = *value;
}

//  the QMetaType of QStyleHintReturnMask, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleHintReturnMask() {
  return new QMetaType(QMetaType::fromType<QStyleHintReturnMask>());
}
