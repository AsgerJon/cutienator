//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypemoduleversion_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-25: added by hand, instances of templates of the
//  class: 2. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypemoduleversion_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qtyperevision.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypemoduleversion_p.h>
#include <QtQml/private/qhashedstring_p.h>
#include <QtQml/private/qv4string_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmltypemoduleversion.cpp, line 9, as _ZN21QQmlTypeModuleVersionC1Ev
inline QQmlTypeModuleVersion::QQmlTypeModuleVersion()
    : m_module(nullptr), m_minor(0)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmltypemoduleversion.cpp, line 14, as _ZN21QQmlTypeModuleVersionC1EP14QQmlTypeModule13QTypeRevision
inline QQmlTypeModuleVersion::QQmlTypeModuleVersion(QQmlTypeModule *module, QTypeRevision version)
    : m_module(module), m_minor(version.minorVersion())
{
    Q_ASSERT(m_module);
}

//  from ../qtdeclarative/src/qml/qml/qqmltypemoduleversion.cpp, line 20, as _ZN21QQmlTypeModuleVersionC1ERKS_
inline QQmlTypeModuleVersion::QQmlTypeModuleVersion(const QQmlTypeModuleVersion &o)
    : m_module(o.m_module), m_minor(o.m_minor)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmltypemoduleversion.cpp, line 25, as _ZN21QQmlTypeModuleVersionaSERKS_
inline QQmlTypeModuleVersion &QQmlTypeModuleVersion::operator=(const QQmlTypeModuleVersion &o)
{
    m_module = o.m_module;
    m_minor = o.m_minor;
    return *this;
}
//  -----------------------------------------------------------------------

//  QQmlTypeModuleVersion::QQmlTypeModuleVersion()
extern "C" Q_DECL_EXPORT
QQmlTypeModuleVersion *ritual_ZN21QQmlTypeModuleVersionC1Ev() {
  return new QQmlTypeModuleVersion();
}

//  QQmlTypeModuleVersion::QQmlTypeModuleVersion(QQmlTypeModule *a0,
//      QTypeRevision a1)
extern "C" Q_DECL_EXPORT
QQmlTypeModuleVersion *ritual_ZN21QQmlTypeModuleVersionC1EP14QQmlTypeModule13QTypeRevision(
    QQmlTypeModule *a0,
    const QTypeRevision *a1) {
  return new QQmlTypeModuleVersion(a0, *a1);
}

//  QQmlTypeModuleVersion::QQmlTypeModuleVersion(const QQmlTypeModuleVersion
//      &a0)
extern "C" Q_DECL_EXPORT
QQmlTypeModuleVersion *ritual_ZN21QQmlTypeModuleVersionC1ERKS_(
    const QQmlTypeModuleVersion *a0) {
  return new QQmlTypeModuleVersion(*a0);
}

//  QQmlTypeModuleVersion &QQmlTypeModuleVersion::operator=(const
//      QQmlTypeModuleVersion &a0)
extern "C" Q_DECL_EXPORT
QQmlTypeModuleVersion *ritual_ZN21QQmlTypeModuleVersionaSERKS_(
    QQmlTypeModuleVersion *self,
    const QQmlTypeModuleVersion *a0) {
  return &(self->operator=(*a0));
}

//  QQmlTypeModuleVersion::~QQmlTypeModuleVersion()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlTypeModuleVersionD1Ev(QQmlTypeModuleVersion *self) {
  delete self;
}

//  QQmlType QQmlTypeModuleVersion::type<QHashedStringRef>(
//      QHashedStringRef name) const
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZNK21QQmlTypeModuleVersion4typeI16QHashedStringRefEE8QQmlTypeT_(
    const QQmlTypeModuleVersion *self,
    const QHashedStringRef *name) {
  return new QQmlType(self->type<QHashedStringRef>(*name));
}

//  QQmlType QQmlTypeModuleVersion::type<const QV4::String *>(
//      const QV4::String *name) const
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZNK21QQmlTypeModuleVersion4typeIPKN3QV46StringEEE8QQmlTypeT_(
    const QQmlTypeModuleVersion *self,
    const QV4::String *name) {
  return new QQmlType(self->type<const QV4::String *>(name));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QQmlTypeModule * QQmlTypeModuleVersion::m_module
extern "C" Q_DECL_EXPORT
QQmlTypeModule *ritual_get_21QQmlTypeModuleVersion8m_module(
    QQmlTypeModuleVersion *self) {
  return self->m_module;
}

//  writes the data member QQmlTypeModule * QQmlTypeModuleVersion::m_module
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlTypeModuleVersion8m_module(
    QQmlTypeModuleVersion *self,
    QQmlTypeModule *value) {
  self->m_module = value;
}

//  reads the data member quint8 QQmlTypeModuleVersion::m_minor
extern "C" Q_DECL_EXPORT
quint8 ritual_get_21QQmlTypeModuleVersion7m_minor(
    QQmlTypeModuleVersion *self) {
  return self->m_minor;
}

//  writes the data member quint8 QQmlTypeModuleVersion::m_minor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlTypeModuleVersion7m_minor(
    QQmlTypeModuleVersion *self,
    quint8 value) {
  self->m_minor = value;
}

//  QList<QQmlTypeModuleVersion>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlTypeModuleVersion> *ritual_list_make_QQmlTypeModuleVersion() {
  return new QList<QQmlTypeModuleVersion>();
}

//  void QList<QQmlTypeModuleVersion>::append(const QQmlTypeModuleVersion
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlTypeModuleVersion(
    QList<QQmlTypeModuleVersion> *self,
    const QQmlTypeModuleVersion *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlTypeModuleVersion>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlTypeModuleVersion(
    const QList<QQmlTypeModuleVersion> *self) {
  return self->size();
}

//  const QQmlTypeModuleVersion &QList<QQmlTypeModuleVersion>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlTypeModuleVersion *ritual_list_at_QQmlTypeModuleVersion(
    const QList<QQmlTypeModuleVersion> *self,
    long long index) {
  return new QQmlTypeModuleVersion(self->at(index));
}

//  QList<QQmlTypeModuleVersion>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlTypeModuleVersion(
    QList<QQmlTypeModuleVersion> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeModuleVersion, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeModuleVersion() {
  return new QMetaType(QMetaType::fromType<QQmlTypeModuleVersion>());
}

//  the QMetaType of QList<QQmlTypeModuleVersion>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlTypeModuleVersion() {
  return new QMetaType(QMetaType::fromType<QList<QQmlTypeModuleVersion>>());
}

//  the QMetaSequence of QList<QQmlTypeModuleVersion>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlTypeModuleVersion() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlTypeModuleVersion>>());
}
