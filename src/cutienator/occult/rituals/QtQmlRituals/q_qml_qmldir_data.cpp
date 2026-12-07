//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldirdata_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldirdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#include <QtQml/private/qqmldatablob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldirdata_p.h>
#include <QtQml/private/qqmldatablob_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlprofiler_p.h>
#include <QtQml/private/qqmlsourcecoordinate_p.h>
#include <QtQml/private/qqmltypedata_p.h>
#include <QtQml/private/qqmltypeloader_p.h>
#include <QtQml/private/qqmltypeloaderthread_p.h>
#include <QtQml/qqmlengine.h>
#include <QtCore/qcryptographichash.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmldirdata.cpp, line 35, as _ZN14QQmlQmldirData12dataReceivedERKN12QQmlDataBlob14SourceCodeDataE
inline void QQmlQmldirData::dataReceived(const SourceCodeData &data)
{
    assertTypeLoaderThread();
    QString error;
    m_content = data.readAll(&error);
    if (!error.isEmpty()) {
        setError(error);
        return;
    }
}

//  from ../qtdeclarative/src/qml/qml/qqmldirdata.cpp, line 46, as _ZN14QQmlQmldirData24initializeFromCachedUnitEPKN11QQmlPrivate13CachedQmlUnitE
inline void QQmlQmldirData::initializeFromCachedUnit(const QQmlPrivate::CachedQmlUnit *)
{
    assertTypeLoaderThread();
    Q_UNIMPLEMENTED();
}

//  from ../qtdeclarative/src/qml/qml/qqmldirdata.cpp, line 14, as _ZNK14QQmlQmldirData7contentEv
inline const QString &QQmlQmldirData::content() const
{
    return m_content;
}

//  from ../qtdeclarative/src/qml/qml/qqmldirdata.cpp, line 19, as _ZNK14QQmlQmldirData14importLocationEPN14QQmlTypeLoader4BlobE
inline QV4::CompiledData::Location QQmlQmldirData::importLocation(QQmlTypeLoader::Blob *blob) const
{
    auto it = m_imports.constFind(blob);
    if (it == m_imports.constEnd())
        return QV4::CompiledData::Location();
    return it->import->location;
}

//  from ../qtdeclarative/src/qml/qml/qqmldatablob.cpp, line 607, as _ZNK12QQmlDataBlob14SourceCodeData7readAllEP7QString
inline QString QQmlDataBlob::SourceCodeData::readAll(QString *error) const
{
    error->clear();
    if (hasInlineSourceCode)
        return inlineSourceCode;

    QFile f(fileInfo.filePath());
    if (!f.open(QIODevice::ReadOnly)) {
        *error = f.errorString();
        return QString();
    }

    const qint64 fileSize = f.size();

    if (uchar *mappedData = f.map(0, fileSize)) {
        QString source = QString::fromUtf8(reinterpret_cast<const char *>(mappedData), fileSize);
        f.unmap(mappedData);
        return source;
    }

    QByteArray data(fileSize, Qt::Uninitialized);
    if (f.read(data.data(), data.size()) != data.size()) {
        *error = f.errorString();
        return QString();
    }
    return QString::fromUtf8(data);
}

//  from ../qtdeclarative/src/qml/qml/qqmldirdata.cpp, line 9, as _ZN14QQmlQmldirDataC1ERK4QUrlP14QQmlTypeLoader
inline QQmlQmldirData::QQmlQmldirData(const QUrl &url, QQmlTypeLoader *loader)
    : QQmlTypeLoader::Blob(url, QmldirFile, loader)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmldirdata.cpp, line 27, as _ZN14QQmlQmldirData11setPriorityEPN14QQmlTypeLoader4BlobERKSt10shared_ptrINS1_13PendingImportEEi
inline void QQmlQmldirData::setPriority(
        QQmlTypeLoader::Blob *blob, const QQmlTypeLoader::Blob::PendingImportPtr &import,
        int priority)
{
    assertTypeLoaderThread();
    m_imports.insert(blob, { import, priority });
}
//  -----------------------------------------------------------------------

//  const QString &QQmlQmldirData::content() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QQmlQmldirData7contentEv(const QQmlQmldirData *self) {
  return new QString(self->content());
}

//  QV4::CompiledData::Location QQmlQmldirData::importLocation(Blob *blob)
//      const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_ZNK14QQmlQmldirData14importLocationEPN14QQmlTypeLoader4BlobE(
    const QQmlQmldirData *self,
    QQmlTypeLoader::Blob *blob) {
  return new QV4::CompiledData::Location(self->importLocation(blob));
}

//  void QQmlQmldirData::dataReceived(const SourceCodeData &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlQmldirData12dataReceivedERKN12QQmlDataBlob14SourceCodeDataE(
    QQmlQmldirData *self,
    const QQmlDataBlob::SourceCodeData *a0) {
  self->dataReceived(*a0);
}

//  void QQmlQmldirData::initializeFromCachedUnit(const
//      QQmlPrivate::CachedQmlUnit *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlQmldirData24initializeFromCachedUnitEPKN11QQmlPrivate13CachedQmlUnitE(
    QQmlQmldirData *self,
    const QQmlPrivate::CachedQmlUnit *a0) {
  self->initializeFromCachedUnit(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QQmlQmldirData::m_content
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlQmldirData9m_content(QQmlQmldirData *self) {
  return new QString(self->m_content);
}

//  writes the data member QString QQmlQmldirData::m_content
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlQmldirData9m_content(
    QQmlQmldirData *self,
    const QString *value) {
  self->m_content = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQmlQmldirData::setPriority(Blob *a0, const PendingImportPtr &a1,
//      int a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlQmldirData11setPriorityEPN14QQmlTypeLoader4BlobERKSt10shared_ptrINS1_13PendingImportEEi(
    QQmlQmldirData *self,
    QQmlTypeLoader::Blob *a0,
    const QQmlTypeLoader::Blob::PendingImportPtr *a1,
    int a2) {
  self->setPriority(a0, *a1, a2);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlQmldirData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlQmldirData() {
  return new QMetaType(QMetaType::fromType<QQmlQmldirData>());
}
