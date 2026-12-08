//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsscope_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qtyperevision.h>

//  QQmlJS::Export::Export()
extern "C" Q_DECL_EXPORT
QQmlJS::Export *ritual_ZN6QQmlJS6ExportC1Ev() {
  return new QQmlJS::Export();
}

//  QString QQmlJS::Export::package() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS6Export7packageEv(const QQmlJS::Export *self) {
  return new QString(self->package());
}

//  QString QQmlJS::Export::type() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS6Export4typeEv(const QQmlJS::Export *self) {
  return new QString(self->type());
}

//  QTypeRevision QQmlJS::Export::version() const
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZNK6QQmlJS6Export7versionEv(
    const QQmlJS::Export *self) {
  return new QTypeRevision(self->version());
}

//  QTypeRevision QQmlJS::Export::revision() const
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZNK6QQmlJS6Export8revisionEv(
    const QQmlJS::Export *self) {
  return new QTypeRevision(self->revision());
}

//  QQmlJS::Export::~Export()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS6ExportD1Ev(QQmlJS::Export *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlJS::Export::Export(const QQmlJS::Export &other)
extern "C" Q_DECL_EXPORT
QQmlJS::Export *ritual_ZN6QQmlJS6ExportC1ERKS0_(
    const QQmlJS::Export *other) {
  return new QQmlJS::Export(*other);
}

//  reads the data member QString QQmlJS::Export::m_package
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS6Export9m_package(QQmlJS::Export *self) {
  return new QString(self->m_package);
}

//  writes the data member QString QQmlJS::Export::m_package
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Export9m_package(
    QQmlJS::Export *self,
    const QString *value) {
  self->m_package = *value;
}

//  reads the data member QString QQmlJS::Export::m_type
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS6Export6m_type(QQmlJS::Export *self) {
  return new QString(self->m_type);
}

//  writes the data member QString QQmlJS::Export::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Export6m_type(
    QQmlJS::Export *self,
    const QString *value) {
  self->m_type = *value;
}

//  reads the data member QTypeRevision QQmlJS::Export::m_version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_6QQmlJS6Export9m_version(QQmlJS::Export *self) {
  return &self->m_version;
}

//  writes the data member QTypeRevision QQmlJS::Export::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Export9m_version(
    QQmlJS::Export *self,
    const QTypeRevision *value) {
  self->m_version = *value;
}

//  reads the data member QTypeRevision QQmlJS::Export::m_revision
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_6QQmlJS6Export10m_revision(QQmlJS::Export *self) {
  return &self->m_revision;
}

//  writes the data member QTypeRevision QQmlJS::Export::m_revision
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Export10m_revision(
    QQmlJS::Export *self,
    const QTypeRevision *value) {
  self->m_revision = *value;
}

//  QList<QQmlJS::Export>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJS::Export> *ritual_list_make_QQmlJS__Export() {
  return new QList<QQmlJS::Export>();
}

//  void QList<QQmlJS::Export>::append(const QQmlJS::Export &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJS__Export(
    QList<QQmlJS::Export> *self,
    const QQmlJS::Export *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJS::Export>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJS__Export(
    const QList<QQmlJS::Export> *self) {
  return self->size();
}

//  const QQmlJS::Export &QList<QQmlJS::Export>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJS::Export *ritual_list_at_QQmlJS__Export(
    const QList<QQmlJS::Export> *self,
    long long index) {
  return new QQmlJS::Export(self->at(index));
}

//  QList<QQmlJS::Export>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJS__Export(QList<QQmlJS::Export> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::Export, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_Export() {
  return new QMetaType(QMetaType::fromType<QQmlJS::Export>());
}

//  the QMetaType of QList<QQmlJS::Export>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJS__Export() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJS::Export>>());
}

//  the QMetaSequence of QList<QQmlJS::Export>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJS__Export() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJS::Export>>());
}
