//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qiodevicebase.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtCore/qiodevicebase.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>
#include <QtCore/qiodevice.h>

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

//  the QMetaType of QIODeviceBase::OpenMode,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIODeviceBase_OpenModeFlag() {
  return new QMetaType(QMetaType::fromType<QIODeviceBase::OpenMode>());
}

