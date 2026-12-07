//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystementry_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-27: code taken from Qt's source no longer stands under
//  defined(Q_OS_LINUX), which Qt does not write there; its rituals no longer
//  stand under defined(Q_OS_LINUX), as the code taken from Qt they call no
//  longer does; for Windows, Qt's helpers isUncRoot and fixIfRelativeUncPath
//  are taken under its own '#ifdef Q_OS_WIN'. Edited by hand on 2026-11-30:
//  for Windows, Qt's isRelative is taken too (resolveNativeFilePath calls it
//  there), and nativeFilePath and the getter of m_nativeFilePath, whose
//  NativePath is a QString there, give it in UTF-8, as the setter reads one.
//  Edited by hand on 2026-11-30, again: the two constructors, filePath,
//  isEmpty, nativeFilePath and resolveFilePath taken from Qt are no longer
//  'inline': the one definition the target file has of each, which the
//  Windows copies of QFileSystemEngine call (Qt's library of Windows exports
//  nothing of QFileSystemEntry); the inline copies of them in the ritual
//  files of QDirEntryInfo, QTemporaryFileEngine and QFSFileEnginePrivate are
//  taken out. Kept as it is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystementry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystementry_p.h>
#include <QtCore/qdir.h>
#include <QtCore/private/qdir_p.h>
#include <QtCore/qfile.h>
#include <QtCore/private/qfsfileengine_p.h>
#ifdef Q_OS_WIN
#include <QtCore/qstringbuilder.h>
#include <QtCore/private/qfilesystemengine_p.h>
#include <QtCore/qt_windows.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/io/qfilesystementry.cpp, line 21, as local:qfilesystementry.cpp:Uninitialized
constexpr int Uninitialized = -2;

//  from src/corelib/io/qfilesystementry.cpp, line 24, taken by hand
#ifdef Q_OS_WIN
static bool isUncRoot(const QString &server)
{
    QString localPath = QDir::toNativeSeparators(server);
    if (!localPath.startsWith("\\\\"_L1))
        return false;

    int idx = localPath.indexOf(u'\\', 2);
    if (idx == -1 || idx + 1 == localPath.length())
        return true;

    return QStringView{localPath}.right(localPath.length() - idx - 1).trimmed().isEmpty();
}

static inline QString fixIfRelativeUncPath(const QString &path)
{
    QString currentPath = QDir::currentPath();
    if (currentPath.startsWith("//"_L1))
        return currentPath % QChar(u'/') % path;
    return path;
}

//  from src/corelib/io/qfilesystementry.cpp, line 218, taken by hand
inline bool QFileSystemEntry::isRelative() const
{
    resolveFilePath();
    return (m_filePath.isEmpty()
            || (m_filePath.at(0).unicode() != '/'
                && !(m_filePath.length() >= 2 && m_filePath.at(1).unicode() == ':')));
}

//  from src/corelib/io/qfsfileengine_win.cpp, line 41, taken by hand
static inline bool isUncPath(const QString &path)
{
    // Starts with \\, but not \\.
    return (path.startsWith("\\\\"_L1)
            && path.size() > 2 && path.at(2) != u'.');
}

//  from src/corelib/io/qfilesystemengine_win.cpp, line 953, taken by hand,
//  with GetFullPathNameW for GetFullPathName, the wide one Qt's own
//  build has, as it defines UNICODE
inline QString QFileSystemEngine::nativeAbsoluteFilePath(const QString &path)
{
    Q_CHECK_FILE_NAME(path, QString());

    // can be //server or //server/share
    QString absPath;
    QVarLengthArray<wchar_t, MAX_PATH> buf(qMax(MAX_PATH, path.size() + 1));
    wchar_t *fileName = nullptr;
    DWORD retLen = GetFullPathNameW((wchar_t*)path.utf16(), buf.size(), buf.data(), &fileName);
    if (retLen > (DWORD)buf.size()) {
        buf.resize(retLen);
        retLen = GetFullPathNameW((wchar_t*)path.utf16(), buf.size(), buf.data(), &fileName);
    }
    if (retLen != 0)
        absPath = QString::fromWCharArray(buf.data(), retLen);

    // This is really ugly, but GetFullPathName strips off whitespace at the end.
    // If you for instance write ". " in the lineedit of QFileDialog,
    // (which is an invalid filename) this function will strip the space off and viola,
    // the file is later reported as existing. Therefore, we re-add the whitespace that
    // was at the end of path in order to keep the filename invalid.
    if (!path.isEmpty() && path.at(path.size() - 1) == u' ')
        absPath.append(u' ');
    return absPath;
}

//  from src/corelib/io/qfsfileengine_win.cpp, line 51, taken by hand
inline QString QFSFileEnginePrivate::longFileName(const QString &path)
{
    if (path.startsWith("\\\\.\\"_L1))
        return path;

    QString absPath = QFileSystemEngine::nativeAbsoluteFilePath(path);
    QString prefix = "\\\\?\\"_L1;
    if (isUncPath(absPath)) {
        prefix.append("UNC\\"_L1); // "\\\\?\\UNC\\"
        absPath.remove(0, 2);
    }
    return prefix + absPath;
}
#endif

//  from src/corelib/io/qfilesystementry.cpp, line 319, as _ZNK16QFileSystemEntry17findLastSeparatorEv
inline void QFileSystemEntry::findLastSeparator() const
{
    if (m_lastSeparator == Uninitialized) {
        resolveFilePath();
        m_lastSeparator = m_filePath.lastIndexOf(u'/');
    }
}

//  from src/corelib/io/qfilesystementry.cpp, line 327, as _ZNK16QFileSystemEntry22findFileNameSeparatorsEv
inline void QFileSystemEntry::findFileNameSeparators() const
{
    if (m_firstDotInFileName == Uninitialized) {
        resolveFilePath();
        int firstDotInFileName = -1;
        int lastDotInFileName = -1;
        int lastSeparator = m_lastSeparator;

        int stop;
        if (lastSeparator < 0) {
            lastSeparator = -1;
            stop = 0;
        } else {
            stop = lastSeparator;
        }

        Q_ASSERT(m_filePath.size() == int(m_filePath.size()));
        int i = int(m_filePath.size() - 1);
        for (; i >= stop; --i) {
            if (m_filePath.at(i).unicode() == '.') {
                firstDotInFileName = lastDotInFileName = i;
                break;
            } else if (m_filePath.at(i).unicode() == '/') {
                lastSeparator = i;
                break;
            }
        }

        if (lastSeparator != i) {
            for (--i; i >= stop; --i) {
                if (m_filePath.at(i).unicode() == '.')
                    firstDotInFileName = i;
                else if (m_filePath.at(i).unicode() == '/') {
                    lastSeparator = i;
                    break;
                }
            }
        }
        m_lastSeparator = lastSeparator;
        m_firstDotInFileName = firstDotInFileName == -1 ? -1 : firstDotInFileName - qMax(0, lastSeparator);
        if (lastDotInFileName == -1)
            m_lastDotInFileName = -1;
        else if (firstDotInFileName == lastDotInFileName)
            m_lastDotInFileName = 0;
        else
            m_lastDotInFileName = lastDotInFileName - firstDotInFileName;
    }
}

//  from src/corelib/io/qfilesystementry.cpp, line 46, as _ZN16QFileSystemEntryC1Ev
inline QFileSystemEntry::QFileSystemEntry()
    : m_lastSeparator(-1),
    m_firstDotInFileName(-1),
    m_lastDotInFileName(-1)
{
}

//  from src/corelib/io/qfilesystementry.cpp, line 100, as _ZNK16QFileSystemEntry8filePathEv
QString QFileSystemEntry::filePath() const
{
    resolveFilePath();
    return m_filePath;
}

//  from src/corelib/io/qfilesystementry.cpp, line 137, as _ZNK16QFileSystemEntry8fileNameEv
inline QString QFileSystemEntry::fileName() const
{
    findLastSeparator();
#if defined(Q_OS_WIN)
    if (m_lastSeparator == -1 && m_filePath.length() >= 2 && m_filePath.at(1) == u':')
        return m_filePath.mid(2);
#endif
    return m_filePath.mid(m_lastSeparator + 1);
}

//  from src/corelib/io/qfilesystementry.cpp, line 147, as _ZNK16QFileSystemEntry4pathEv
inline QString QFileSystemEntry::path() const
{
    findLastSeparator();
    if (m_lastSeparator == -1) {
#if defined(Q_OS_WIN)
        if (m_filePath.length() >= 2 && m_filePath.at(1) == u':')
            return m_filePath.left(2);
#endif
        return QString(u'.');
    }
    if (m_lastSeparator == 0)
        return QString(u'/');
#if defined(Q_OS_WIN)
    if (m_lastSeparator == 2 && m_filePath.at(1) == u':')
        return m_filePath.left(m_lastSeparator + 1);
#endif
    return m_filePath.left(m_lastSeparator);
}

//  from src/corelib/io/qfilesystementry.cpp, line 106, as _ZNK16QFileSystemEntry14nativeFilePathEv
QFileSystemEntry::NativePath QFileSystemEntry::nativeFilePath() const
{
    resolveNativeFilePath();
    return m_nativeFilePath;
}

//  from src/corelib/io/qfilesystementry.cpp, line 166, as _ZNK16QFileSystemEntry8baseNameEv
inline QString QFileSystemEntry::baseName() const
{
    findFileNameSeparators();
    int length = -1;
    if (m_firstDotInFileName >= 0) {
        length = m_firstDotInFileName;
        if (m_lastSeparator != -1) // avoid off by one
            length--;
    }
#if defined(Q_OS_WIN)
    if (m_lastSeparator == -1 && m_filePath.length() >= 2 && m_filePath.at(1) == u':')
        return m_filePath.mid(2, length - 2);
#endif
    return m_filePath.mid(m_lastSeparator + 1, length);
}

//  from src/corelib/io/qfilesystementry.cpp, line 182, as _ZNK16QFileSystemEntry16completeBaseNameEv
inline QString QFileSystemEntry::completeBaseName() const
{
    findFileNameSeparators();
    int length = -1;
    if (m_firstDotInFileName >= 0) {
        length = m_firstDotInFileName + m_lastDotInFileName;
        if (m_lastSeparator != -1) // avoid off by one
            length--;
    }
#if defined(Q_OS_WIN)
    if (m_lastSeparator == -1 && m_filePath.length() >= 2 && m_filePath.at(1) == u':')
        return m_filePath.mid(2, length - 2);
#endif
    return m_filePath.mid(m_lastSeparator + 1, length);
}

//  from src/corelib/io/qfilesystementry.cpp, line 198, as _ZNK16QFileSystemEntry6suffixEv
inline QString QFileSystemEntry::suffix() const
{
    findFileNameSeparators();

    if (m_lastDotInFileName == -1)
        return QString();

    return m_filePath.mid(qMax((qint16)0, m_lastSeparator) + m_firstDotInFileName + m_lastDotInFileName + 1);
}

//  from src/corelib/io/qfilesystementry.cpp, line 208, as _ZNK16QFileSystemEntry14completeSuffixEv
inline QString QFileSystemEntry::completeSuffix() const
{
    findFileNameSeparators();
    if (m_firstDotInFileName == -1)
        return QString();

    return m_filePath.mid(qMax((qint16)0, m_lastSeparator) + m_firstDotInFileName + 1);
}

//  from src/corelib/io/qfilesystementry.cpp, line 306, as _ZNK16QFileSystemEntry6isRootEv
inline bool QFileSystemEntry::isRoot() const
{
    resolveFilePath();
    return isRootPath(m_filePath);
}

//  from src/corelib/io/qfilesystementry.cpp, line 312, as _ZNK16QFileSystemEntry7isEmptyEv
bool QFileSystemEntry::isEmpty() const
{
    return m_filePath.isEmpty() && m_nativeFilePath.isEmpty();
}

//  from src/corelib/io/qfilesystementry.cpp, line 112, as _ZNK16QFileSystemEntry15resolveFilePathEv
void QFileSystemEntry::resolveFilePath() const
{
    if (m_filePath.isEmpty() && !m_nativeFilePath.isEmpty()) {
#ifdef Q_OS_WIN
        m_filePath = QDir::fromNativeSeparators(m_nativeFilePath);
#else
        m_filePath = QDir::fromNativeSeparators(QFile::decodeName(m_nativeFilePath));
#endif
    }
}

//  from src/corelib/io/qfilesystementry.cpp, line 123, as _ZNK16QFileSystemEntry21resolveNativeFilePathEv
inline void QFileSystemEntry::resolveNativeFilePath() const
{
    if (!m_filePath.isEmpty() && m_nativeFilePath.isEmpty()) {
#ifdef Q_OS_WIN
        QString filePath = m_filePath;
        if (isRelative())
            filePath = fixIfRelativeUncPath(m_filePath);
        m_nativeFilePath = QFSFileEnginePrivate::longFileName(QDir::toNativeSeparators(filePath));
#else
        m_nativeFilePath = QFile::encodeName(QDir::toNativeSeparators(m_filePath));
#endif
    }
}
//  -----------------------------------------------------------------------

//  QFileSystemEntry::QFileSystemEntry()
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_ZN16QFileSystemEntryC1Ev() {
  return new QFileSystemEntry();
}

//  QString QFileSystemEntry::filePath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFileSystemEntry8filePathEv(
    const QFileSystemEntry *self) {
  return new QString(self->filePath());
}

//  QString QFileSystemEntry::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFileSystemEntry8fileNameEv(
    const QFileSystemEntry *self) {
  return new QString(self->fileName());
}

//  QString QFileSystemEntry::path() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFileSystemEntry4pathEv(const QFileSystemEntry *self) {
  return new QString(self->path());
}

//  NativePath QFileSystemEntry::nativeFilePath() const
//  'NativePath' is a QByteArray on every system but Windows, where it
//  is a QString; the ritual gives a QByteArray, there the QString in
//  UTF-8, as the setter of 'm_nativeFilePath' reads one.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK16QFileSystemEntry14nativeFilePathEv(
    const QFileSystemEntry *self) {
#if defined(Q_OS_WIN)
  return new QByteArray(self->nativeFilePath().toUtf8());
#else
  return new QByteArray(self->nativeFilePath());
#endif  // defined(Q_OS_WIN)
}

//  QString QFileSystemEntry::baseName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFileSystemEntry8baseNameEv(
    const QFileSystemEntry *self) {
  return new QString(self->baseName());
}

//  QString QFileSystemEntry::completeBaseName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFileSystemEntry16completeBaseNameEv(
    const QFileSystemEntry *self) {
  return new QString(self->completeBaseName());
}

//  QString QFileSystemEntry::suffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFileSystemEntry6suffixEv(
    const QFileSystemEntry *self) {
  return new QString(self->suffix());
}

//  QString QFileSystemEntry::completeSuffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFileSystemEntry14completeSuffixEv(
    const QFileSystemEntry *self) {
  return new QString(self->completeSuffix());
}

//  bool QFileSystemEntry::isRoot() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QFileSystemEntry6isRootEv(const QFileSystemEntry *self) {
  return self->isRoot();
}

//  bool QFileSystemEntry::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QFileSystemEntry7isEmptyEv(const QFileSystemEntry *self) {
  return self->isEmpty();
}

//  void QFileSystemEntry::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFileSystemEntry5clearEv(QFileSystemEntry *self) {
  self->clear();
}

//  bool QFileSystemEntry::isRootPath(const QString &path)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QFileSystemEntry10isRootPathERK7QString(
    const QString *path) {
  return QFileSystemEntry::isRootPath(*path);
}

//  void QFileSystemEntry::resolveFilePath() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QFileSystemEntry15resolveFilePathEv(
    const QFileSystemEntry *self) {
  self->resolveFilePath();
}

//  void QFileSystemEntry::resolveNativeFilePath() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QFileSystemEntry21resolveNativeFilePathEv(
    const QFileSystemEntry *self) {
  self->resolveNativeFilePath();
}

//  QFileSystemEntry::~QFileSystemEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFileSystemEntryD1Ev(QFileSystemEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/io/qfilesystementry.cpp, line 58, as _ZN16QFileSystemEntryC1ERK7QString
QFileSystemEntry::QFileSystemEntry(const QString &filePath)
    : m_filePath(QDir::fromNativeSeparators(filePath)),
    m_lastSeparator(Uninitialized),
    m_firstDotInFileName(Uninitialized),
    m_lastDotInFileName(0)
{
}

//  from src/corelib/io/qfilesystementry.cpp, line 71, as _ZN16QFileSystemEntryC1ERK7QStringNS_16FromInternalPathE
QFileSystemEntry::QFileSystemEntry(const QString &filePath, FromInternalPath /* dummy */)
    : m_filePath(filePath),
    m_lastSeparator(Uninitialized),
    m_firstDotInFileName(Uninitialized),
    m_lastDotInFileName(0)
{
}

//  from src/corelib/io/qfilesystementry.cpp, line 83, as _ZN16QFileSystemEntryC1ERK10QByteArrayNS_14FromNativePathE
inline QFileSystemEntry::QFileSystemEntry(const NativePath &nativeFilePath, FromNativePath /* dummy */)
    : m_nativeFilePath(nativeFilePath),
    m_lastSeparator(Uninitialized),
    m_firstDotInFileName(Uninitialized),
    m_lastDotInFileName(0)
{
}

//  from src/corelib/io/qfilesystementry.cpp, line 91, as _ZN16QFileSystemEntryC1ERK7QStringRK10QByteArray
inline QFileSystemEntry::QFileSystemEntry(const QString &filePath, const NativePath &nativeFilePath)
    : m_filePath(QDir::fromNativeSeparators(filePath)),
    m_nativeFilePath(nativeFilePath),
    m_lastSeparator(Uninitialized),
    m_firstDotInFileName(Uninitialized),
    m_lastDotInFileName(0)
{
}

//  -----------------------------------------------------------------------

//  QFileSystemEntry::QFileSystemEntry(const QFileSystemEntry &other)
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_ZN16QFileSystemEntryC1ERKS_(
    const QFileSystemEntry *other) {
  return new QFileSystemEntry(*other);
}

//  reads the data member QString QFileSystemEntry::m_filePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QFileSystemEntry10m_filePath(QFileSystemEntry *self) {
  return new QString(self->m_filePath);
}

//  writes the data member QString QFileSystemEntry::m_filePath
extern "C" Q_DECL_EXPORT
void ritual_set_16QFileSystemEntry10m_filePath(
    QFileSystemEntry *self,
    const QString *value) {
  self->m_filePath = *value;
}

//  reads the data member NativePath QFileSystemEntry::m_nativeFilePath
//  A QString on Windows, given in UTF-8, as the setter reads one.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QFileSystemEntry16m_nativeFilePath(
    QFileSystemEntry *self) {
  return new QByteArray([](const auto &member) -> QByteArray {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QByteArray>) {
      return member;
    } else if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QString>) {
      return member.toUtf8();
    } else {
      return member.toQByteArray();
    }
  }(self->m_nativeFilePath));
}

//  writes the data member NativePath QFileSystemEntry::m_nativeFilePath
extern "C" Q_DECL_EXPORT
void ritual_set_16QFileSystemEntry16m_nativeFilePath(
    QFileSystemEntry *self,
    const QByteArray *value) {
  self->m_nativeFilePath = decltype(self->m_nativeFilePath)(*value);
}

//  reads the data member qint16 QFileSystemEntry::m_lastSeparator
extern "C" Q_DECL_EXPORT
qint16 ritual_get_16QFileSystemEntry15m_lastSeparator(
    QFileSystemEntry *self) {
  return self->m_lastSeparator;
}

//  writes the data member qint16 QFileSystemEntry::m_lastSeparator
extern "C" Q_DECL_EXPORT
void ritual_set_16QFileSystemEntry15m_lastSeparator(
    QFileSystemEntry *self,
    qint16 value) {
  self->m_lastSeparator = value;
}

//  reads the data member qint16 QFileSystemEntry::m_firstDotInFileName
extern "C" Q_DECL_EXPORT
qint16 ritual_get_16QFileSystemEntry20m_firstDotInFileName(
    QFileSystemEntry *self) {
  return self->m_firstDotInFileName;
}

//  writes the data member qint16 QFileSystemEntry::m_firstDotInFileName
extern "C" Q_DECL_EXPORT
void ritual_set_16QFileSystemEntry20m_firstDotInFileName(
    QFileSystemEntry *self,
    qint16 value) {
  self->m_firstDotInFileName = value;
}

//  reads the data member qint16 QFileSystemEntry::m_lastDotInFileName
extern "C" Q_DECL_EXPORT
qint16 ritual_get_16QFileSystemEntry19m_lastDotInFileName(
    QFileSystemEntry *self) {
  return self->m_lastDotInFileName;
}

//  writes the data member qint16 QFileSystemEntry::m_lastDotInFileName
extern "C" Q_DECL_EXPORT
void ritual_set_16QFileSystemEntry19m_lastDotInFileName(
    QFileSystemEntry *self,
    qint16 value) {
  self->m_lastDotInFileName = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  QFileSystemEntry::QFileSystemEntry(const QString &filePath)
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_ZN16QFileSystemEntryC1ERK7QString(
    const QString *filePath) {
  return new QFileSystemEntry(*filePath);
}

//  QFileSystemEntry::QFileSystemEntry(const QString &filePath,
//      FromInternalPath dummy)
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_ZN16QFileSystemEntryC1ERK7QStringNS_16FromInternalPathE(
    const QString *filePath,
    const QFileSystemEntry::FromInternalPath *dummy) {
  return new QFileSystemEntry(*filePath, *dummy);
}

//  QFileSystemEntry::QFileSystemEntry(const NativePath &nativeFilePath,
//      FromNativePath dummy)
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_ZN16QFileSystemEntryC1ERK10QByteArrayNS_14FromNativePathE(
    const QByteArray *nativeFilePath,
    const QFileSystemEntry::FromNativePath *dummy) {
  return new QFileSystemEntry(*nativeFilePath, *dummy);
}

//  QFileSystemEntry::QFileSystemEntry(const QString &filePath, const
//      NativePath &nativeFilePath)
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_ZN16QFileSystemEntryC1ERK7QStringRK10QByteArray(
    const QString *filePath,
    const QByteArray *nativeFilePath) {
  return new QFileSystemEntry(*filePath, *nativeFilePath);
}

#if defined(Q_OS_LINUX)
//  void QFileSystemEntry::findLastSeparator() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QFileSystemEntry17findLastSeparatorEv(
    const QFileSystemEntry *self) {
  self->findLastSeparator();
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  void QFileSystemEntry::findFileNameSeparators() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QFileSystemEntry22findFileNameSeparatorsEv(
    const QFileSystemEntry *self) {
  self->findFileNameSeparators();
}
#endif  // defined(Q_OS_LINUX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFileSystemEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileSystemEntry() {
  return new QMetaType(QMetaType::fromType<QFileSystemEntry>());
}
