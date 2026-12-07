//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qregion.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleHintReturnMask, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleHintReturnMask() {
  return new QMetaType(QMetaType::fromType<QStyleHintReturnMask>());
}
