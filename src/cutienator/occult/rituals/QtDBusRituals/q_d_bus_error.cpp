//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbuserror.h, Qt 6.12.0. Changes made here are lost.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbuserror.h>
#include <QtDBus/qdbusmessage.h>
#include <QtCore/qstring.h>

//  QDBusError::QDBusError()
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErrorC1Ev() {
  return new QDBusError();
}

#if !defined(QT_BOOTSTRAPPED)
//  QDBusError::QDBusError(const DBusError *error)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErrorC1EPK9DBusError(const DBusError *error) {
  return new QDBusError(error);
}
#endif  // !defined(QT_BOOTSTRAPPED)

#if !defined(QT_BOOTSTRAPPED)
//  QDBusError::QDBusError(const QDBusMessage &msg)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErrorC1ERK12QDBusMessage(
    const QDBusMessage *msg) {
  return new QDBusError(*msg);
}
#endif  // !defined(QT_BOOTSTRAPPED)

//  QDBusError::QDBusError(ErrorType error, const QString &message)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErrorC1ENS_9ErrorTypeERK7QString(
    QDBusError::ErrorType error,
    const QString *message) {
  return new QDBusError(error, *message);
}

//  QDBusError::QDBusError(const QDBusError &other)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErrorC1ERKS_(const QDBusError *other) {
  return new QDBusError(*other);
}

//  QDBusError::QDBusError(QDBusError &&other)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErrorC1EOS_(QDBusError *other) {
  return new QDBusError(std::move(*other));
}

//  QDBusError &QDBusError::operator=(QDBusError &&other)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErroraSEOS_(
    QDBusError *self,
    QDBusError *other) {
  return &(self->operator=(std::move(*other)));
}

//  QDBusError &QDBusError::operator=(const QDBusError &other)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErroraSERKS_(
    QDBusError *self,
    const QDBusError *other) {
  return &(self->operator=(*other));
}

#if !defined(QT_BOOTSTRAPPED)
//  QDBusError &QDBusError::operator=(const QDBusMessage &msg)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZN10QDBusErroraSERK12QDBusMessage(
    QDBusError *self,
    const QDBusMessage *msg) {
  return &(self->operator=(*msg));
}
#endif  // !defined(QT_BOOTSTRAPPED)

//  void QDBusError::swap(QDBusError &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QDBusError4swapERS_(QDBusError *self, QDBusError *other) {
  self->swap(*other);
}

//  ErrorType QDBusError::type() const
extern "C" Q_DECL_EXPORT
QDBusError::ErrorType ritual_ZNK10QDBusError4typeEv(const QDBusError *self) {
  return self->type();
}

//  QString QDBusError::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QDBusError4nameEv(const QDBusError *self) {
  return new QString(self->name());
}

//  QString QDBusError::message() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QDBusError7messageEv(const QDBusError *self) {
  return new QString(self->message());
}

//  bool QDBusError::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QDBusError7isValidEv(const QDBusError *self) {
  return self->isValid();
}

//  QString QDBusError::errorString(ErrorType error)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QDBusError11errorStringENS_9ErrorTypeE(
    QDBusError::ErrorType error) {
  return new QString(QDBusError::errorString(error));
}

//  QDBusError::~QDBusError()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QDBusErrorD1Ev(QDBusError *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  reads the data member ErrorType QDBusError::code
extern "C" Q_DECL_EXPORT
QDBusError::ErrorType ritual_get_10QDBusError4code(QDBusError *self) {
  return self->code;
}

//  writes the data member ErrorType QDBusError::code
extern "C" Q_DECL_EXPORT
void ritual_set_10QDBusError4code(
    QDBusError *self,
    QDBusError::ErrorType value) {
  self->code = value;
}

//  reads the data member QString QDBusError::msg
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QDBusError3msg(QDBusError *self) {
  return new QString(self->msg);
}

//  writes the data member QString QDBusError::msg
extern "C" Q_DECL_EXPORT
void ritual_set_10QDBusError3msg(QDBusError *self, const QString *value) {
  self->msg = *value;
}

//  reads the data member QString QDBusError::nm
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QDBusError2nm(QDBusError *self) {
  return new QString(self->nm);
}

//  writes the data member QString QDBusError::nm
extern "C" Q_DECL_EXPORT
void ritual_set_10QDBusError2nm(QDBusError *self, const QString *value) {
  self->nm = *value;
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  reads the data member void * QDBusError::unused
extern "C" Q_DECL_EXPORT
void *ritual_get_10QDBusError6unused(QDBusError *self) {
  return self->unused;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  writes the data member void * QDBusError::unused
extern "C" Q_DECL_EXPORT
void ritual_set_10QDBusError6unused(QDBusError *self, void *value) {
  self->unused = value;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusError, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusError() {
  return new QMetaType(QMetaType::fromType<QDBusError>());
}

//  the meta-object moc wrote for QDBusError, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDBusError() {
  return &QDBusError::staticMetaObject;
}

#endif  // !defined(QT_NO_DBUS)
