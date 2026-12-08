//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qrangemodel.h>
#include <QtCore/qlist.h>
#include <QtCore/qset.h>
#include <iterator>
#include <QtCore/qmetatype.h>

//  QRangeModelDetails::ConnectionStorage::~ConnectionStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRangeModelDetails17ConnectionStorageD1Ev(
    QRangeModelDetails::ConnectionStorage *self) {
  delete self;
}

//  QRangeModelDetails::ConnectionStorage::ConnectionStorage()
extern "C" Q_DECL_EXPORT
QRangeModelDetails::ConnectionStorage *ritual_ZN18QRangeModelDetails17ConnectionStorageC1Ev() {
  return new QRangeModelDetails::ConnectionStorage();
}

//  QRangeModelDetails::ConnectionStorage::ConnectionStorage(const
//      QRangeModelDetails::ConnectionStorage &other)
extern "C" Q_DECL_EXPORT
QRangeModelDetails::ConnectionStorage *ritual_ZN18QRangeModelDetails17ConnectionStorageC1ERKS0_(
    const QRangeModelDetails::ConnectionStorage *other) {
  return new QRangeModelDetails::ConnectionStorage(*other);
}

//  reads the data member AutoConnectContext *
//      QRangeModelDetails::ConnectionStorage::context
extern "C" Q_DECL_EXPORT
QRangeModelDetails::AutoConnectContext *ritual_get_18QRangeModelDetails17ConnectionStorage7context(
    QRangeModelDetails::ConnectionStorage *self) {
  return self->context;
}

//  writes the data member AutoConnectContext *
//      QRangeModelDetails::ConnectionStorage::context
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails17ConnectionStorage7context(
    QRangeModelDetails::ConnectionStorage *self,
    QRangeModelDetails::AutoConnectContext *value) {
  self->context = value;
}

//  reads the data member QSet<Connection>
//      QRangeModelDetails::ConnectionStorage::connections
extern "C" Q_DECL_EXPORT
QSet<QRangeModelDetails::ConnectionStorage::Connection> *ritual_get_18QRangeModelDetails17ConnectionStorage11connections(
    QRangeModelDetails::ConnectionStorage *self) {
  return &self->connections;
}

//  writes the data member QSet<Connection>
//      QRangeModelDetails::ConnectionStorage::connections
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails17ConnectionStorage11connections(
    QRangeModelDetails::ConnectionStorage *self,
    const QSet<QRangeModelDetails::ConnectionStorage::Connection> *value) {
  self->connections = *value;
}

//  the QMetaType of QRangeModelDetails::ConnectionStorage, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRangeModelDetails_ConnectionStorage() {
  return new QMetaType(QMetaType::fromType<QRangeModelDetails::ConnectionStorage>());
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
