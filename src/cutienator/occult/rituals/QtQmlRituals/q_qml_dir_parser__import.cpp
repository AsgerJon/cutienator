//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldirparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldirparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qtyperevision.h>

//  QQmlDirParser::Import::Import()
extern "C" Q_DECL_EXPORT
QQmlDirParser::Import *ritual_ZN13QQmlDirParser6ImportC1Ev() {
  return new QQmlDirParser::Import();
}

//  QQmlDirParser::Import::Import(QString module, QTypeRevision version,
//      Flags flags)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Import *ritual_ZN13QQmlDirParser6ImportC1E7QString13QTypeRevision6QFlagsINS0_4FlagEE(
    const QString *module,
    const QTypeRevision *version,
    int flags) {
  return new QQmlDirParser::Import(
      *module,
      *version,
      QFlags<QQmlDirParser::Import::Flag>::fromInt(flags));
}

//  bool operator==(const Import &lhs, const Import &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN13QQmlDirParser6ImportES2_(
    const QQmlDirParser::Import *lhs,
    const QQmlDirParser::Import *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const Import &lhs, const Import &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN13QQmlDirParser6ImportES2_(
    const QQmlDirParser::Import *lhs,
    const QQmlDirParser::Import *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QQmlDirParser::Import::~Import()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser6ImportD1Ev(QQmlDirParser::Import *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlDirParser::Import::Import(const QQmlDirParser::Import &other)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Import *ritual_ZN13QQmlDirParser6ImportC1ERKS0_(
    const QQmlDirParser::Import *other) {
  return new QQmlDirParser::Import(*other);
}

//  reads the data member QString QQmlDirParser::Import::module
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser6Import6module(
    QQmlDirParser::Import *self) {
  return new QString(self->module);
}

//  writes the data member QString QQmlDirParser::Import::module
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Import6module(
    QQmlDirParser::Import *self,
    const QString *value) {
  self->module = *value;
}

//  reads the data member QTypeRevision QQmlDirParser::Import::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_13QQmlDirParser6Import7version(
    QQmlDirParser::Import *self) {
  return &self->version;
}

//  writes the data member QTypeRevision QQmlDirParser::Import::version
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Import7version(
    QQmlDirParser::Import *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member Flags QQmlDirParser::Import::flags
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlDirParser6Import5flags(QQmlDirParser::Import *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Flags QQmlDirParser::Import::flags
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Import5flags(
    QQmlDirParser::Import *self,
    int value) {
  self->flags = QFlags<QQmlDirParser::Import::Flag>::fromInt(value);
}

//  QList<QQmlDirParser::Import>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_list_make_QQmlDirParser__Import() {
  return new QList<QQmlDirParser::Import>();
}

//  void QList<QQmlDirParser::Import>::append(const QQmlDirParser::Import
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlDirParser__Import(
    QList<QQmlDirParser::Import> *self,
    const QQmlDirParser::Import *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlDirParser::Import>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlDirParser__Import(
    const QList<QQmlDirParser::Import> *self) {
  return self->size();
}

//  const QQmlDirParser::Import &QList<QQmlDirParser::Import>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlDirParser::Import *ritual_list_at_QQmlDirParser__Import(
    const QList<QQmlDirParser::Import> *self,
    long long index) {
  return new QQmlDirParser::Import(self->at(index));
}

//  QList<QQmlDirParser::Import>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlDirParser__Import(
    QList<QQmlDirParser::Import> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlDirParser::Import, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDirParser_Import() {
  return new QMetaType(QMetaType::fromType<QQmlDirParser::Import>());
}

//  the QMetaType of QList<QQmlDirParser::Import>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlDirParser__Import() {
  return new QMetaType(QMetaType::fromType<QList<QQmlDirParser::Import>>());
}

//  the QMetaSequence of QList<QQmlDirParser::Import>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlDirParser__Import() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlDirParser::Import>>());
}
