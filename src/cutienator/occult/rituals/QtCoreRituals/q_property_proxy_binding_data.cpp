//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qpropertyprivate.h>

//  QPropertyProxyBindingData::~QPropertyProxyBindingData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPropertyProxyBindingDataD1Ev(
    QPropertyProxyBindingData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPropertyProxyBindingData::QPropertyProxyBindingData()
extern "C" Q_DECL_EXPORT
QPropertyProxyBindingData *ritual_ZN25QPropertyProxyBindingDataC1Ev() {
  return new QPropertyProxyBindingData();
}

//  QPropertyProxyBindingData::QPropertyProxyBindingData(const
//      QPropertyProxyBindingData &other)
extern "C" Q_DECL_EXPORT
QPropertyProxyBindingData *ritual_ZN25QPropertyProxyBindingDataC1ERKS_(
    const QPropertyProxyBindingData *other) {
  return new QPropertyProxyBindingData(*other);
}

//  reads the data member quintptr QPropertyProxyBindingData::d_ptr
extern "C" Q_DECL_EXPORT
quintptr ritual_get_25QPropertyProxyBindingData5d_ptr(
    QPropertyProxyBindingData *self) {
  return self->d_ptr;
}

//  writes the data member quintptr QPropertyProxyBindingData::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_25QPropertyProxyBindingData5d_ptr(
    QPropertyProxyBindingData *self,
    quintptr value) {
  self->d_ptr = value;
}

//  reads the data member const QtPrivate::QPropertyBindingData *
//      QPropertyProxyBindingData::originalBindingData
extern "C" Q_DECL_EXPORT
const QtPrivate::QPropertyBindingData *ritual_get_25QPropertyProxyBindingData19originalBindingData(
    QPropertyProxyBindingData *self) {
  return self->originalBindingData;
}

//  writes the data member const QtPrivate::QPropertyBindingData *
//      QPropertyProxyBindingData::originalBindingData
extern "C" Q_DECL_EXPORT
void ritual_set_25QPropertyProxyBindingData19originalBindingData(
    QPropertyProxyBindingData *self,
    const QtPrivate::QPropertyBindingData *value) {
  self->originalBindingData = value;
}

//  reads the data member QUntypedPropertyData *
//      QPropertyProxyBindingData::propertyData
extern "C" Q_DECL_EXPORT
QUntypedPropertyData *ritual_get_25QPropertyProxyBindingData12propertyData(
    QPropertyProxyBindingData *self) {
  return self->propertyData;
}

//  writes the data member QUntypedPropertyData *
//      QPropertyProxyBindingData::propertyData
extern "C" Q_DECL_EXPORT
void ritual_set_25QPropertyProxyBindingData12propertyData(
    QPropertyProxyBindingData *self,
    QUntypedPropertyData *value) {
  self->propertyData = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPropertyProxyBindingData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyProxyBindingData() {
  return new QMetaType(QMetaType::fromType<QPropertyProxyBindingData>());
}
