//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbusextratypes.h, Qt 6.12.0. Changes made here are lost.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbusextratypes.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QDBusSignature::QDBusSignature()
extern "C" Q_DECL_EXPORT
QDBusSignature *ritual_ZN14QDBusSignatureC1Ev() {
  return new QDBusSignature();
}

//  QDBusSignature::QDBusSignature(const char *signature)
extern "C" Q_DECL_EXPORT
QDBusSignature *ritual_ZN14QDBusSignatureC1EPKc(const char *signature) {
  return new QDBusSignature(signature);
}

//  QDBusSignature::QDBusSignature(QLatin1StringView signature)
extern "C" Q_DECL_EXPORT
QDBusSignature *ritual_ZN14QDBusSignatureC1E13QLatin1String(
    const QLatin1String *signature) {
  return new QDBusSignature(*signature);
}

//  QDBusSignature::QDBusSignature(const QString &signature)
extern "C" Q_DECL_EXPORT
QDBusSignature *ritual_ZN14QDBusSignatureC1ERK7QString(
    const QString *signature) {
  return new QDBusSignature(*signature);
}

//  QDBusSignature::QDBusSignature(QString &&sig)
extern "C" Q_DECL_EXPORT
QDBusSignature *ritual_ZN14QDBusSignatureC1EO7QString(QString *sig) {
  return new QDBusSignature(std::move(*sig));
}

//  void QDBusSignature::swap(QDBusSignature &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSignature4swapERS_(
    QDBusSignature *self,
    QDBusSignature *other) {
  self->swap(*other);
}

//  void QDBusSignature::setSignature(const QString &signature)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSignature12setSignatureERK7QString(
    QDBusSignature *self,
    const QString *signature) {
  self->setSignature(*signature);
}

//  QString QDBusSignature::signature() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QDBusSignature9signatureEv(const QDBusSignature *self) {
  return new QString(self->signature());
}

//  QDBusSignature::QDBusSignature(const QDBusSignature &other)
extern "C" Q_DECL_EXPORT
QDBusSignature *ritual_ZN14QDBusSignatureC1ERKS_(
    const QDBusSignature *other) {
  return new QDBusSignature(*other);
}

//  QDBusSignature::~QDBusSignature()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusSignatureD1Ev(QDBusSignature *self) {
  delete self;
}

//  the QMetaType of QDBusSignature, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusSignature() {
  return new QMetaType(QMetaType::fromType<QDBusSignature>());
}

#endif  // !defined(QT_NO_DBUS)
