//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qiodevicebase.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qiodevicebase.h>
#include <QtCore/qmetatype.h>

//  QIODeviceBase::~QIODeviceBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIODeviceBaseD1Ev(QIODeviceBase *self) {
  delete self;
}

//  QIODeviceBase::QIODeviceBase()
extern "C" Q_DECL_EXPORT
QIODeviceBase *ritual_ZN13QIODeviceBaseC1Ev() {
  return new QIODeviceBase();
}

//  QIODeviceBase::QIODeviceBase(const QIODeviceBase &other)
extern "C" Q_DECL_EXPORT
QIODeviceBase *ritual_ZN13QIODeviceBaseC1ERKS_(const QIODeviceBase *other) {
  return new QIODeviceBase(*other);
}

//  the QMetaType of QIODeviceBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIODeviceBase() {
  return new QMetaType(QMetaType::fromType<QIODeviceBase>());
}
