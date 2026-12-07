//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbytearraymatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbytearraymatcher.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qbytearrayview.h>

//  QByteArrayMatcher::QByteArrayMatcher()
extern "C" Q_DECL_EXPORT
QByteArrayMatcher *ritual_ZN17QByteArrayMatcherC1Ev() {
  return new QByteArrayMatcher();
}

//  QByteArrayMatcher::QByteArrayMatcher(const QByteArray &pattern)
extern "C" Q_DECL_EXPORT
QByteArrayMatcher *ritual_ZN17QByteArrayMatcherC1ERK10QByteArray(
    const QByteArray *pattern) {
  return new QByteArrayMatcher(*pattern);
}

//  QByteArrayMatcher::QByteArrayMatcher(QByteArrayView pattern)
extern "C" Q_DECL_EXPORT
QByteArrayMatcher *ritual_ZN17QByteArrayMatcherC1E14QByteArrayView(
    const QByteArrayView *pattern) {
  return new QByteArrayMatcher(*pattern);
}

//  QByteArrayMatcher::QByteArrayMatcher(const char *pattern, qsizetype
//      length)
extern "C" Q_DECL_EXPORT
QByteArrayMatcher *ritual_ZN17QByteArrayMatcherC1EPKcx(
    const char *pattern,
    qsizetype length) {
  return new QByteArrayMatcher(pattern, length);
}

//  QByteArrayMatcher::QByteArrayMatcher(const QByteArrayMatcher &other)
extern "C" Q_DECL_EXPORT
QByteArrayMatcher *ritual_ZN17QByteArrayMatcherC1ERKS_(
    const QByteArrayMatcher *other) {
  return new QByteArrayMatcher(*other);
}

//  QByteArrayMatcher::~QByteArrayMatcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QByteArrayMatcherD1Ev(QByteArrayMatcher *self) {
  delete self;
}

//  QByteArrayMatcher &QByteArrayMatcher::operator=(const QByteArrayMatcher
//      &other)
extern "C" Q_DECL_EXPORT
QByteArrayMatcher *ritual_ZN17QByteArrayMatcheraSERKS_(
    QByteArrayMatcher *self,
    const QByteArrayMatcher *other) {
  return &(self->operator=(*other));
}

//  void QByteArrayMatcher::setPattern(const QByteArray &pattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QByteArrayMatcher10setPatternERK10QByteArray(
    QByteArrayMatcher *self,
    const QByteArray *pattern) {
  self->setPattern(*pattern);
}

//  qsizetype QByteArrayMatcher::indexIn(const char *str, qsizetype len,
//      qsizetype from) const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QByteArrayMatcher7indexInEPKcxx(
    const QByteArrayMatcher *self,
    const char *str,
    qsizetype len,
    qsizetype from) {
  return self->indexIn(str, len, from);
}

//  qsizetype QByteArrayMatcher::indexIn(QByteArrayView data, qsizetype from)
//      const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QByteArrayMatcher7indexInE14QByteArrayViewx(
    const QByteArrayMatcher *self,
    const QByteArrayView *data,
    qsizetype from) {
  return self->indexIn(*data, from);
}

//  QByteArray QByteArrayMatcher::pattern() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QByteArrayMatcher7patternEv(
    const QByteArrayMatcher *self) {
  return new QByteArray(self->pattern());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArrayMatcherPrivate * QByteArrayMatcher::d
extern "C" Q_DECL_EXPORT
QByteArrayMatcherPrivate *ritual_get_17QByteArrayMatcher1d(
    QByteArrayMatcher *self) {
  return self->d;
}

//  writes the data member QByteArrayMatcherPrivate * QByteArrayMatcher::d
extern "C" Q_DECL_EXPORT
void ritual_set_17QByteArrayMatcher1d(
    QByteArrayMatcher *self,
    QByteArrayMatcherPrivate *value) {
  self->d = value;
}

//  reads the data member QByteArray QByteArrayMatcher::q_pattern
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QByteArrayMatcher9q_pattern(
    QByteArrayMatcher *self) {
  return &self->q_pattern;
}

//  writes the data member QByteArray QByteArrayMatcher::q_pattern
extern "C" Q_DECL_EXPORT
void ritual_set_17QByteArrayMatcher9q_pattern(
    QByteArrayMatcher *self,
    const QByteArray *value) {
  self->q_pattern = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QByteArrayMatcher, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QByteArrayMatcher() {
  return new QMetaType(QMetaType::fromType<QByteArrayMatcher>());
}
