//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtipccommon.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)
#include <QtCore/qtipccommon.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  Type QNativeIpcKey::legacyDefaultTypeForOs()
extern "C" Q_DECL_EXPORT
QNativeIpcKey::Type ritual_ZN13QNativeIpcKey22legacyDefaultTypeForOsEv() {
  return QNativeIpcKey::legacyDefaultTypeForOs();
}

//  QNativeIpcKey::QNativeIpcKey()
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKeyC1Ev() {
  return new QNativeIpcKey();
}

//  QNativeIpcKey::QNativeIpcKey(Type type)
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKeyC1ENS_4TypeE(
    QNativeIpcKey::Type type) {
  return new QNativeIpcKey(type);
}

//  QNativeIpcKey::QNativeIpcKey(const QString &k, Type type)
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKeyC1ERK7QStringNS_4TypeE(
    const QString *k,
    QNativeIpcKey::Type type) {
  return new QNativeIpcKey(*k, type);
}

//  QNativeIpcKey::QNativeIpcKey(const QNativeIpcKey &other)
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKeyC1ERKS_(const QNativeIpcKey *other) {
  return new QNativeIpcKey(*other);
}

//  QNativeIpcKey::QNativeIpcKey(QNativeIpcKey &&other)
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKeyC1EOS_(QNativeIpcKey *other) {
  return new QNativeIpcKey(std::move(*other));
}

//  QNativeIpcKey::~QNativeIpcKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QNativeIpcKeyD1Ev(QNativeIpcKey *self) {
  delete self;
}

//  QNativeIpcKey &QNativeIpcKey::operator=(const QNativeIpcKey &other)
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKeyaSERKS_(
    QNativeIpcKey *self,
    const QNativeIpcKey *other) {
  return &(self->operator=(*other));
}

//  QNativeIpcKey &QNativeIpcKey::operator=(QNativeIpcKey &&other)
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKeyaSEOS_(
    QNativeIpcKey *self,
    QNativeIpcKey *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QNativeIpcKey::swap(QNativeIpcKey &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QNativeIpcKey4swapERS_(
    QNativeIpcKey *self,
    QNativeIpcKey *other) {
  self->swap(*other);
}

//  bool QNativeIpcKey::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QNativeIpcKey7isEmptyEv(const QNativeIpcKey *self) {
  return self->isEmpty();
}

//  bool QNativeIpcKey::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QNativeIpcKey7isValidEv(const QNativeIpcKey *self) {
  return self->isValid();
}

//  Type QNativeIpcKey::type() const
extern "C" Q_DECL_EXPORT
QNativeIpcKey::Type ritual_ZNK13QNativeIpcKey4typeEv(
    const QNativeIpcKey *self) {
  return self->type();
}

//  void QNativeIpcKey::setType(Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QNativeIpcKey7setTypeENS_4TypeE(
    QNativeIpcKey *self,
    QNativeIpcKey::Type type) {
  self->setType(type);
}

//  QString QNativeIpcKey::nativeKey() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QNativeIpcKey9nativeKeyEv(const QNativeIpcKey *self) {
  return new QString(self->nativeKey());
}

//  void QNativeIpcKey::setNativeKey(const QString &newKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QNativeIpcKey12setNativeKeyERK7QString(
    QNativeIpcKey *self,
    const QString *newKey) {
  self->setNativeKey(*newKey);
}

//  QString QNativeIpcKey::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QNativeIpcKey8toStringEv(const QNativeIpcKey *self) {
  return new QString(self->toString());
}

//  QNativeIpcKey QNativeIpcKey::fromString(const QString &string)
extern "C" Q_DECL_EXPORT
QNativeIpcKey *ritual_ZN13QNativeIpcKey10fromStringERK7QString(
    const QString *string) {
  return new QNativeIpcKey(QNativeIpcKey::fromString(*string));
}

//  bool operator==(const QNativeIpcKey &lhs, const QNativeIpcKey &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK13QNativeIpcKeyS1_(
    const QNativeIpcKey *lhs,
    const QNativeIpcKey *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QNativeIpcKey &lhs, const QNativeIpcKey &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK13QNativeIpcKeyS1_(
    const QNativeIpcKey *lhs,
    const QNativeIpcKey *rhs) {
  return operator!=(*lhs, *rhs);
}

//  the QMetaType of QNativeIpcKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeIpcKey() {
  return new QMetaType(QMetaType::fromType<QNativeIpcKey>());
}

//  the meta-object moc wrote for QNativeIpcKey, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNativeIpcKey() {
  return &QNativeIpcKey::staticMetaObject;
}

#endif  // QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)
