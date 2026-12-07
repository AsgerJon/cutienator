//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshader.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QShaderVersion::QShaderVersion()
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_ZN14QShaderVersionC1Ev() {
  return new QShaderVersion();
}

//  QShaderVersion::QShaderVersion(int v, Flags f)
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_ZN14QShaderVersionC1Ei6QFlagsINS_4FlagEE(
    int v,
    int f) {
  return new QShaderVersion(v, QFlags<QShaderVersion::Flag>::fromInt(f));
}

//  int QShaderVersion::version() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QShaderVersion7versionEv(const QShaderVersion *self) {
  return self->version();
}

//  void QShaderVersion::setVersion(int v)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QShaderVersion10setVersionEi(QShaderVersion *self, int v) {
  self->setVersion(v);
}

//  Flags QShaderVersion::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QShaderVersion5flagsEv(const QShaderVersion *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QShaderVersion::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QShaderVersion8setFlagsE6QFlagsINS_4FlagEE(
    QShaderVersion *self,
    int f) {
  self->setFlags(QFlags<QShaderVersion::Flag>::fromInt(f));
}

//  QShaderVersion::~QShaderVersion()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QShaderVersionD1Ev(QShaderVersion *self) {
  delete self;
}

//  QList<QShaderVersion>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderVersion> *ritual_list_make_QShaderVersion() {
  return new QList<QShaderVersion>();
}

//  void QList<QShaderVersion>::append(const QShaderVersion &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderVersion(
    QList<QShaderVersion> *self,
    const QShaderVersion *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderVersion>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderVersion(
    const QList<QShaderVersion> *self) {
  return self->size();
}

//  const QShaderVersion &QList<QShaderVersion>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_list_at_QShaderVersion(
    const QList<QShaderVersion> *self,
    long long index) {
  return new QShaderVersion(self->at(index));
}

//  QList<QShaderVersion>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderVersion(QList<QShaderVersion> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QShaderVersion::QShaderVersion(const QShaderVersion &other)
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_ZN14QShaderVersionC1ERKS_(
    const QShaderVersion *other) {
  return new QShaderVersion(*other);
}

//  reads the data member int QShaderVersion::m_version
extern "C" Q_DECL_EXPORT
int ritual_get_14QShaderVersion9m_version(QShaderVersion *self) {
  return self->m_version;
}

//  writes the data member int QShaderVersion::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_14QShaderVersion9m_version(QShaderVersion *self, int value) {
  self->m_version = value;
}

//  reads the data member Flags QShaderVersion::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_14QShaderVersion7m_flags(QShaderVersion *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Flags QShaderVersion::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_14QShaderVersion7m_flags(QShaderVersion *self, int value) {
  self->m_flags = QFlags<QShaderVersion::Flag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderVersion, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderVersion() {
  return new QMetaType(QMetaType::fromType<QShaderVersion>());
}

//  the QMetaType of QList<QShaderVersion>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QShaderVersion() {
  return new QMetaType(QMetaType::fromType<QList<QShaderVersion>>());
}

//  the QMetaSequence of QList<QShaderVersion>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QShaderVersion() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QShaderVersion>>());
}
