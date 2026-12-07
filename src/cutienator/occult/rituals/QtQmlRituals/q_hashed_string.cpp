//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qhashedstring_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qhashedstring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QHashedString::QHashedString()
extern "C" Q_DECL_EXPORT
QHashedString *ritual_ZN13QHashedStringC1Ev() {
  return new QHashedString();
}

//  QHashedString::QHashedString(const QString &string)
extern "C" Q_DECL_EXPORT
QHashedString *ritual_ZN13QHashedStringC1ERK7QString(const QString *string) {
  return new QHashedString(*string);
}

//  QHashedString::QHashedString(const QString &string, quint32 a1)
extern "C" Q_DECL_EXPORT
QHashedString *ritual_ZN13QHashedStringC1ERK7QStringj(
    const QString *string,
    quint32 a1) {
  return new QHashedString(*string, a1);
}

//  QHashedString::QHashedString(const QHashedString &string)
extern "C" Q_DECL_EXPORT
QHashedString *ritual_ZN13QHashedStringC1ERKS_(const QHashedString *string) {
  return new QHashedString(*string);
}

//  QHashedString &QHashedString::operator=(const QHashedString &string)
extern "C" Q_DECL_EXPORT
QHashedString *ritual_ZN13QHashedStringaSERKS_(
    QHashedString *self,
    const QHashedString *string) {
  return &(self->operator=(*string));
}

//  bool QHashedString::operator==(const QHashedString &string) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QHashedStringeqERKS_(
    const QHashedString *self,
    const QHashedString *string) {
  return self->operator==(*string);
}

//  bool QHashedString::operator==(const QHashedStringRef &string) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QHashedStringeqERK16QHashedStringRef(
    const QHashedString *self,
    const QHashedStringRef *string) {
  return self->operator==(*string);
}

//  quint32 QHashedString::hash() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK13QHashedString4hashEv(const QHashedString *self) {
  return self->hash();
}

//  quint32 QHashedString::existingHash() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK13QHashedString12existingHashEv(
    const QHashedString *self) {
  return self->existingHash();
}

//  bool QHashedString::compare(const QChar *lhs, const char *rhs, int
//      length)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QHashedString7compareEPK5QCharPKci(
    const QChar *lhs,
    const char *rhs,
    int length) {
  return QHashedString::compare(lhs, rhs, length);
}

//  bool QHashedString::compare(const char *lhs, const char *rhs, int length)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QHashedString7compareEPKcS1_i(
    const char *lhs,
    const char *rhs,
    int length) {
  return QHashedString::compare(lhs, rhs, length);
}

//  quint32 QHashedString::stringHash(const QChar *data, int length)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN13QHashedString10stringHashEPK5QChari(
    const QChar *data,
    int length) {
  return QHashedString::stringHash(data, length);
}

//  quint32 QHashedString::stringHash(const char *data, int length)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN13QHashedString10stringHashEPKci(
    const char *data,
    int length) {
  return QHashedString::stringHash(data, length);
}

//  void QHashedString::computeHash() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QHashedString11computeHashEv(const QHashedString *self) {
  self->computeHash();
}

//  QHashedString::~QHashedString()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QHashedStringD1Ev(QHashedString *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member quint32 QHashedString::m_hash
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13QHashedString6m_hash(QHashedString *self) {
  return self->m_hash;
}

//  writes the data member quint32 QHashedString::m_hash
extern "C" Q_DECL_EXPORT
void ritual_set_13QHashedString6m_hash(QHashedString *self, quint32 value) {
  self->m_hash = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHashedString, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHashedString() {
  return new QMetaType(QMetaType::fromType<QHashedString>());
}
