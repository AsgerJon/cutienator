//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufmessage.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-08 (Qt's public API alone): the constructor
//  names the type its private StaticMetaCallFn stands for, not that name.
#include <QtProtobuf/qprotobufmessage.h>
#include <QtCore/qmetatype.h>

//  QProtobufMapEntryBase::QProtobufMapEntryBase(QMetaType key, QMetaType
//      value, StaticMetaCallFn metaCall)
extern "C" Q_DECL_EXPORT
QProtobufMapEntryBase *ritual_ZN21QProtobufMapEntryBaseC1E9QMetaTypeS0_PFvP7QObjectN11QMetaObject4CallEiPPvE(
    const QMetaType *key,
    const QMetaType *value,
    void *metaCall) {
  return new QProtobufMapEntryBase(
      *key,
      *value,
      //  The type QProtobufMapEntryBase::StaticMetaCallFn stands for, which
      //  Qt declares private (by hand on 2026-12-08).
      reinterpret_cast<void (*)(QObject *, QMetaObject::Call, int, void **)>(
          metaCall));
}

//  QProtobufMapEntryBase::~QProtobufMapEntryBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QProtobufMapEntryBaseD1Ev(QProtobufMapEntryBase *self) {
  delete self;
}

//  the QMetaType of QProtobufMapEntryBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProtobufMapEntryBase() {
  return new QMetaType(QMetaType::fromType<QProtobufMapEntryBase>());
}

//  the meta-object moc wrote for QProtobufMapEntryBase, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QProtobufMapEntryBase() {
  return &QProtobufMapEntryBase::staticMetaObject;
}
