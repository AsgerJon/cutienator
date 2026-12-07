//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)

//  QSet<QRangeModelDetails::ConnectionStorage::Connection>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QRangeModelDetails::ConnectionStorage::Connection> *ritual_qset_make_QRangeModelDetails__ConnectionStorage__Connection() {
  return new QSet<QRangeModelDetails::ConnectionStorage::Connection>();
}

//  void
//      QSet<QRangeModelDetails::ConnectionStorage::Connection>::insert(const
//      QRangeModelDetails::ConnectionStorage::Connection &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QRangeModelDetails__ConnectionStorage__Connection(
    QSet<QRangeModelDetails::ConnectionStorage::Connection> *self,
    const QRangeModelDetails::ConnectionStorage::Connection *element) {
  self->insert(*element);
}

//  qsizetype QSet<QRangeModelDetails::ConnectionStorage::Connection>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QRangeModelDetails__ConnectionStorage__Connection(
    const QSet<QRangeModelDetails::ConnectionStorage::Connection> *self) {
  return self->size();
}

//  const QRangeModelDetails::ConnectionStorage::Connection &QSet<QRangeModel
//      Details::ConnectionStorage::Connection>::const_iterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QRangeModelDetails::ConnectionStorage::Connection *ritual_qset_at_QRangeModelDetails__ConnectionStorage__Connection(
    const QSet<QRangeModelDetails::ConnectionStorage::Connection> *self,
    long long index) {
  return new QRangeModelDetails::ConnectionStorage::Connection(*std::next(self->cbegin(), index));
}

//  QSet<QRangeModelDetails::ConnectionStorage::Connection>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QRangeModelDetails__ConnectionStorage__Connection(
    QSet<QRangeModelDetails::ConnectionStorage::Connection> *self) {
  delete self;
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)

//  the QMetaType of QRangeModelDetails::ConnectionStorage::Connection, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRangeModelDetails_ConnectionStorage_Connection() {
  return new QMetaType(QMetaType::fromType<QRangeModelDetails::ConnectionStorage::Connection>());
}

//  the QMetaType of QSet<QRangeModelDetails::ConnectionStorage::Connection>,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QRangeModelDetails__ConnectionStorage__Connection() {
  return new QMetaType(QMetaType::fromType<QSet<QRangeModelDetails::ConnectionStorage::Connection>>());
}

//  the QMetaSequence of
//      QSet<QRangeModelDetails::ConnectionStorage::Connection>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QRangeModelDetails__ConnectionStorage__Connection() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QRangeModelDetails::ConnectionStorage::Connection>>());
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
