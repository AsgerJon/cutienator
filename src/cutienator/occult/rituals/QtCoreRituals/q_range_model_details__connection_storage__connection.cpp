//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qrangemodel.h>

//  bool operator==(const Connection &lhs, const Connection &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QRangeModelDetailseqERKNS_17ConnectionStorage10ConnectionES3_(
    const QRangeModelDetails::ConnectionStorage::Connection *lhs,
    const QRangeModelDetails::ConnectionStorage::Connection *rhs) {
  return operator==(*lhs, *rhs);
}

//  QRangeModelDetails::ConnectionStorage::Connection::~Connection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRangeModelDetails17ConnectionStorage10ConnectionD1Ev(
    QRangeModelDetails::ConnectionStorage::Connection *self) {
  delete self;
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)

//  QRangeModelDetails::ConnectionStorage::Connection::Connection()
extern "C" Q_DECL_EXPORT
QRangeModelDetails::ConnectionStorage::Connection *ritual_ZN18QRangeModelDetails17ConnectionStorage10ConnectionC1Ev() {
  return new QRangeModelDetails::ConnectionStorage::Connection();
}

//  QRangeModelDetails::ConnectionStorage::Connection::Connection(const
//      QRangeModelDetails::ConnectionStorage::Connection &other)
extern "C" Q_DECL_EXPORT
QRangeModelDetails::ConnectionStorage::Connection *ritual_ZN18QRangeModelDetails17ConnectionStorage10ConnectionC1ERKS1_(
    const QRangeModelDetails::ConnectionStorage::Connection *other) {
  return new QRangeModelDetails::ConnectionStorage::Connection(*other);
}

//  reads the data member const QObject *
//      QRangeModelDetails::ConnectionStorage::Connection::sender
extern "C" Q_DECL_EXPORT
const QObject *ritual_get_18QRangeModelDetails17ConnectionStorage10Connection6sender(
    QRangeModelDetails::ConnectionStorage::Connection *self) {
  return self->sender;
}

//  writes the data member const QObject *
//      QRangeModelDetails::ConnectionStorage::Connection::sender
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails17ConnectionStorage10Connection6sender(
    QRangeModelDetails::ConnectionStorage::Connection *self,
    const QObject *value) {
  self->sender = value;
}

//  reads the data member int
//      QRangeModelDetails::ConnectionStorage::Connection::role
extern "C" Q_DECL_EXPORT
int ritual_get_18QRangeModelDetails17ConnectionStorage10Connection4role(
    QRangeModelDetails::ConnectionStorage::Connection *self) {
  return self->role;
}

//  writes the data member int
//      QRangeModelDetails::ConnectionStorage::Connection::role
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails17ConnectionStorage10Connection4role(
    QRangeModelDetails::ConnectionStorage::Connection *self,
    int value) {
  self->role = value;
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
