//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/quuid.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/quuid.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qmetatype.h>

//  QByteArrayView QUuid::Id128Bytes::operator QByteArrayView() const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK5QUuid10Id128Bytescv14QByteArrayViewEv(
    const QUuid::Id128Bytes *self) {
  return new QByteArrayView(self->operator QByteArrayView());
}

//  QUuid::Id128Bytes::Id128Bytes()
extern "C" Q_DECL_EXPORT
QUuid::Id128Bytes *ritual_ZN5QUuid10Id128BytesC1Ev() {
  return new QUuid::Id128Bytes();
}

//  QUuid::Id128Bytes::Id128Bytes(const QUuid::Id128Bytes &other)
extern "C" Q_DECL_EXPORT
QUuid::Id128Bytes *ritual_ZN5QUuid10Id128BytesC1ERKS0_(
    const QUuid::Id128Bytes *other) {
  return new QUuid::Id128Bytes(*other);
}

//  QUuid::Id128Bytes::~Id128Bytes()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QUuid10Id128BytesD1Ev(QUuid::Id128Bytes *self) {
  delete self;
}

//  the QMetaType of QUuid::Id128Bytes, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUuid_Id128Bytes() {
  return new QMetaType(QMetaType::fromType<QUuid::Id128Bytes>());
}
