//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_connection_is_connected, written by hand on 2026-12-07 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qobjectdefs.h>

//  QMetaObject::Connection::Connection(void *data)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject10ConnectionC1EPv(
    void *data) {
  return new QMetaObject::Connection(data);
}

//  bool QMetaObject::Connection::isConnected_helper() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMetaObject10Connection18isConnected_helperEv(
    const QMetaObject::Connection *self) {
  return self->isConnected_helper();
}

//  QMetaObject::Connection::~Connection()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject10ConnectionD1Ev(QMetaObject::Connection *self) {
  delete self;
}

//  QMetaObject::Connection::Connection()
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject10ConnectionC1Ev() {
  return new QMetaObject::Connection();
}

//  QMetaObject::Connection::Connection(const Connection &other)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject10ConnectionC1ERKS0_(
    const QMetaObject::Connection *other) {
  return new QMetaObject::Connection(*other);
}

//  Connection &QMetaObject::Connection::operator=(const Connection &other)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject10ConnectionaSERKS0_(
    QMetaObject::Connection *self,
    const QMetaObject::Connection *other) {
  return &(self->operator=(*other));
}

#if !(defined(Q_QDOC))
//  RestrictedBool QMetaObject::Connection::operator void
//      *QMetaObject::Connection::*() const
extern "C" Q_DECL_EXPORT
QMetaObject::Connection::RestrictedBool ritual_ZNK11QMetaObject10ConnectioncvMS0_PvEv(
    const QMetaObject::Connection *self) {
  return self->operator QMetaObject::Connection::RestrictedBool();
}
#endif  // !(defined(Q_QDOC))

//  QMetaObject::Connection::Connection(Connection &&other)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject10ConnectionC1EOS0_(
    QMetaObject::Connection *other) {
  return new QMetaObject::Connection(std::move(*other));
}

//  Connection &QMetaObject::Connection::operator=(Connection &&other)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject10ConnectionaSEOS0_(
    QMetaObject::Connection *self,
    QMetaObject::Connection *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QMetaObject::Connection::swap(Connection &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject10Connection4swapERS0_(
    QMetaObject::Connection *self,
    QMetaObject::Connection *other) {
  self->swap(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member void * QMetaObject::Connection::d_ptr
extern "C" Q_DECL_EXPORT
void *ritual_get_11QMetaObject10Connection5d_ptr(
    QMetaObject::Connection *self) {
  return self->d_ptr;
}

//  writes the data member void * QMetaObject::Connection::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject10Connection5d_ptr(
    QMetaObject::Connection *self,
    void *value) {
  self->d_ptr = value;
}

//  QList<QMetaObject::Connection>::QList()
extern "C" Q_DECL_EXPORT
QList<QMetaObject::Connection> *ritual_list_make_QMetaObject__Connection() {
  return new QList<QMetaObject::Connection>();
}

//  void QList<QMetaObject::Connection>::append(const QMetaObject::Connection
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMetaObject__Connection(
    QList<QMetaObject::Connection> *self,
    const QMetaObject::Connection *element) {
  self->append(*element);
}

//  qsizetype QList<QMetaObject::Connection>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMetaObject__Connection(
    const QList<QMetaObject::Connection> *self) {
  return self->size();
}

//  const QMetaObject::Connection
//      &QList<QMetaObject::Connection>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_list_at_QMetaObject__Connection(
    const QList<QMetaObject::Connection> *self,
    long long index) {
  return new QMetaObject::Connection(self->at(index));
}

//  QList<QMetaObject::Connection>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMetaObject__Connection(
    QList<QMetaObject::Connection> *self) {
  delete self;
}

//  Written by hand on 2026-12-07, for QMetaObject.Connection.__bool__:
//  whether the connection is valid, as C++ says where a bool is taken.
//  Qt's 'operator RestrictedBool()' gives a pointer to the member d_ptr
//  for true and a null one for false; a pointer to a member is no address
//  but an offset, 0 for d_ptr and -1 for none on Linux and macOS, so the
//  ritual of the operator above hands Python 0 for true. Here C++ turns
//  that pointer into a bool, as it does wherever a bool is taken.
extern "C" Q_DECL_EXPORT
bool ritual_cute_connection_is_connected(
    const QMetaObject::Connection *self) {
  return static_cast<bool>(*self);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaObject::Connection, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaObject_Connection() {
  return new QMetaType(QMetaType::fromType<QMetaObject::Connection>());
}

//  the QMetaType of QList<QMetaObject::Connection>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMetaObject__Connection() {
  return new QMetaType(QMetaType::fromType<QList<QMetaObject::Connection>>());
}

//  the QMetaSequence of QList<QMetaObject::Connection>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMetaObject__Connection() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMetaObject::Connection>>());
}
