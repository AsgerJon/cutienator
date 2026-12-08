//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmimeprovider_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimeprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QString>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimeprovider_p.h>
#include <QtCore/private/qmimetypeparser_p.h>
#include <QtCore/qstandardpaths.h>
#include <QtCore/private/qmimemagicrulematcher_p.h>
#include <QtCore/QXmlStreamReader>
#include <QtCore/QBuffer>
#include <QtCore/QDir>
#include <QtCore/QFile>
#include <QtCore/QByteArrayMatcher>
#include <QtCore/QDebug>
#include <QtCore/QDateTime>
#include <QtCore/QtEndian>
#if QT_CONFIG(mimetype_database)
#  ifdef MIME_DATABASE_IS_ZSTD
#    include <zstd.h>
#  endif
#  ifdef MIME_DATABASE_IS_GZIP
#    include <zconf.h>
#    include <zlib.h>
#  endif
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

//  from src/corelib/mimetypes/qmimeprovider.cpp, line 252, as _ZNK17QMimeProviderBase16overrideProviderEv
inline QMimeProviderBase *QMimeProviderBase::overrideProvider() const
{
    return m_overrideProvider;
}

//  from src/corelib/mimetypes/qmimeprovider.cpp, line 257, as _ZN17QMimeProviderBase19setOverrideProviderEPS_
inline void QMimeProviderBase::setOverrideProvider(QMimeProviderBase *provider)
{
    m_overrideProvider = provider;
}

//  from src/corelib/mimetypes/qmimeprovider.cpp, line 262, as _ZNK17QMimeProviderBase23isMimeTypeGlobsExcludedERK7QString
inline bool QMimeProviderBase::isMimeTypeGlobsExcluded(const QString &name) const
{
    if (m_overrideProvider) {
        if (m_overrideProvider->hasGlobDeleteAll(name))
            return true;
        return m_overrideProvider->isMimeTypeGlobsExcluded(name);
    }
    return false;
}
//  -----------------------------------------------------------------------

//  A QMimeProviderBase that Python can take functions over in. Every QMimeProviderBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(mimetype)
typedef bool (*CuteQMimeProviderBaseCall0)(const void *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef bool (*CuteQMimeProviderBaseCall1)(const void *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef bool (*CuteQMimeProviderBaseCall2)(const void *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeProviderBaseCall3)(const void *, const QString *, QMimeGlobMatchResult *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeProviderBaseCall4)(const void *, const QString *, QStringList *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef QString * (*CuteQMimeProviderBaseCall5)(const void *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeProviderBaseCall6)(const void *, const QString *, QStringList *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeProviderBaseCall7)(const void *, const QByteArray *, QMimeMagicResult *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeProviderBaseCall8)(const void *, QList<QMimeType> *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef bool (*CuteQMimeProviderBaseCall9)(const void *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef const QList<QString> * (*CuteQMimeProviderBaseCall10)(const void *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef QString * (*CuteQMimeProviderBaseCall11)(const void *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef QString * (*CuteQMimeProviderBaseCall12)(const void *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeProviderBaseCall13)(const void *, int *);
#endif  // QT_CONFIG(mimetype)
class CuteQMimeProviderBase : public QMimeProviderBase {
public:
  using QMimeProviderBase::QMimeProviderBase;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase7isValidEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZNK17QMimeProviderBase18isInternalDatabaseEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase13knowsMimeTypeERK7QString")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase18addFileNameMatchesERK7QStringR20QMimeGlobMatchResult")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase10addParentsERK7QStringR5QListIS0_E")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase12resolveAliasERK7QString")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase10addAliasesERK7QStringR5QListIS0_E")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase11findByMagicERK10QByteArrayR16QMimeMagicResult")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase15addAllMimeTypesER5QListI9QMimeTypeE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase16hasGlobDeleteAllERK7QString")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase12globPatternsERK7QString")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase4iconERK7QString")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase11genericIconERK7QString")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN17QMimeProviderBase12ensureLoadedEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
    return false;
  }

#if QT_CONFIG(mimetype)
  //  bool QMimeProviderBase::isValid()
  bool isValid() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall0 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  bool QMimeProviderBase::isInternalDatabase() const
  bool isInternalDatabase() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall1 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  bool QMimeProviderBase::knowsMimeType(const QString &name)
  bool knowsMimeType(const QString &name) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall2 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeProviderBase::addFileNameMatches(const QString &fileName,
  //      QMimeGlobMatchResult &result)
  void addFileNameMatches(
      const QString &fileName,
      QMimeGlobMatchResult &result) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall3 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall3>(taken[3]);
      cuteCall(this, &fileName, &result, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeProviderBase::addParents(const QString &mime, QStringList
  //      &result)
  void addParents(const QString &mime, QStringList &result) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall4 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall4>(taken[4]);
      cuteCall(this, &mime, &result, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  QString QMimeProviderBase::resolveAlias(const QString &name)
  QString resolveAlias(const QString &name) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall5 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall5>(taken[5]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeProviderBase::addAliases(const QString &name, QStringList
  //      &result)
  void addAliases(const QString &name, QStringList &result) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall6 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall6>(taken[6]);
      cuteCall(this, &name, &result, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeProviderBase::findByMagic(const QByteArray &data,
  //      QMimeMagicResult &result)
  void findByMagic(
      const QByteArray &data,
      QMimeMagicResult &result) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall7 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall7>(taken[7]);
      cuteCall(this, &data, &result, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeProviderBase::addAllMimeTypes(QList<QMimeType> &result)
  void addAllMimeTypes(QList<QMimeType> &result) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall8 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall8>(taken[8]);
      cuteCall(this, &result, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  bool QMimeProviderBase::hasGlobDeleteAll(const QString &name)
  bool hasGlobDeleteAll(const QString &name) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall9 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  QStringList QMimeProviderBase::globPatterns(const QString &name)
  QStringList globPatterns(const QString &name) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall10 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall10>(taken[10]);
      const QList<QString> * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  QString QMimeProviderBase::icon(const QString &name)
  QString icon(const QString &name) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall11 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall11>(taken[11]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  QString QMimeProviderBase::genericIcon(const QString &name)
  QString genericIcon(const QString &name) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall12 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall12>(taken[12]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeProviderBase::ensureLoaded()
  void ensureLoaded() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQMimeProviderBaseCall13 cuteCall = reinterpret_cast<CuteQMimeProviderBaseCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QMimeProviderBase::ensureLoaded();
  }
#endif  // QT_CONFIG(mimetype)
};

//  QMimeProviderBase::~QMimeProviderBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBaseD1Ev(QMimeProviderBase *self) {
  delete self;
}

//  bool QMimeProviderBase::isValid()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QMimeProviderBase7isValidEv(QMimeProviderBase *self) {
  return self->isValid();
}

//  bool QMimeProviderBase::isInternalDatabase() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QMimeProviderBase18isInternalDatabaseEv(
    const QMimeProviderBase *self) {
  return self->isInternalDatabase();
}

//  bool QMimeProviderBase::knowsMimeType(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QMimeProviderBase13knowsMimeTypeERK7QString(
    QMimeProviderBase *self,
    const QString *name) {
  return self->knowsMimeType(*name);
}

//  void QMimeProviderBase::addFileNameMatches(const QString &fileName,
//      QMimeGlobMatchResult &result)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBase18addFileNameMatchesERK7QStringR20QMimeGlobMatchResult(
    QMimeProviderBase *self,
    const QString *fileName,
    QMimeGlobMatchResult *result) {
  self->addFileNameMatches(*fileName, *result);
}

//  void QMimeProviderBase::addParents(const QString &mime, QStringList
//      &result)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBase10addParentsERK7QStringR5QListIS0_E(
    QMimeProviderBase *self,
    const QString *mime,
    QStringList *result) {
  self->addParents(*mime, *result);
}

//  QString QMimeProviderBase::resolveAlias(const QString &name)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QMimeProviderBase12resolveAliasERK7QString(
    QMimeProviderBase *self,
    const QString *name) {
  return new QString(self->resolveAlias(*name));
}

//  void QMimeProviderBase::addAliases(const QString &name, QStringList
//      &result)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBase10addAliasesERK7QStringR5QListIS0_E(
    QMimeProviderBase *self,
    const QString *name,
    QStringList *result) {
  self->addAliases(*name, *result);
}

//  void QMimeProviderBase::findByMagic(const QByteArray &data,
//      QMimeMagicResult &result)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBase11findByMagicERK10QByteArrayR16QMimeMagicResult(
    QMimeProviderBase *self,
    const QByteArray *data,
    QMimeMagicResult *result) {
  self->findByMagic(*data, *result);
}

//  void QMimeProviderBase::addAllMimeTypes(QList<QMimeType> &result)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBase15addAllMimeTypesER5QListI9QMimeTypeE(
    QMimeProviderBase *self,
    QList<QMimeType> *result) {
  self->addAllMimeTypes(*result);
}

//  QMimeTypePrivate::LocaleHash QMimeProviderBase::localeComments(const
//      QString &name)
extern "C" Q_DECL_EXPORT
QMimeTypePrivate::LocaleHash *ritual_ZN17QMimeProviderBase14localeCommentsERK7QString(
    QMimeProviderBase *self,
    const QString *name) {
  return new QMimeTypePrivate::LocaleHash(self->localeComments(*name));
}

//  bool QMimeProviderBase::hasGlobDeleteAll(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QMimeProviderBase16hasGlobDeleteAllERK7QString(
    QMimeProviderBase *self,
    const QString *name) {
  return self->hasGlobDeleteAll(*name);
}

//  QStringList QMimeProviderBase::globPatterns(const QString &name)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN17QMimeProviderBase12globPatternsERK7QString(
    QMimeProviderBase *self,
    const QString *name) {
  return new QList<QString>(self->globPatterns(*name));
}

//  QString QMimeProviderBase::icon(const QString &name)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QMimeProviderBase4iconERK7QString(
    QMimeProviderBase *self,
    const QString *name) {
  return new QString(self->icon(*name));
}

//  QString QMimeProviderBase::genericIcon(const QString &name)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QMimeProviderBase11genericIconERK7QString(
    QMimeProviderBase *self,
    const QString *name) {
  return new QString(self->genericIcon(*name));
}

//  void QMimeProviderBase::ensureLoaded()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBase12ensureLoadedEv(QMimeProviderBase *self) {
  self->ensureLoaded();
}

//  QString QMimeProviderBase::directory() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QMimeProviderBase9directoryEv(
    const QMimeProviderBase *self) {
  return new QString(self->directory());
}

//  QMimeProviderBase *QMimeProviderBase::overrideProvider() const
extern "C" Q_DECL_EXPORT
QMimeProviderBase *ritual_ZNK17QMimeProviderBase16overrideProviderEv(
    const QMimeProviderBase *self) {
  return self->overrideProvider();
}

//  void QMimeProviderBase::setOverrideProvider(QMimeProviderBase *provider)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QMimeProviderBase19setOverrideProviderEPS_(
    QMimeProviderBase *self,
    QMimeProviderBase *provider) {
  self->setOverrideProvider(provider);
}

//  bool QMimeProviderBase::isMimeTypeGlobsExcluded(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QMimeProviderBase23isMimeTypeGlobsExcludedERK7QString(
    const QMimeProviderBase *self,
    const QString *name) {
  return self->isMimeTypeGlobsExcluded(*name);
}

//  a Python function taken by a CuteQMimeProviderBase, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMimeProviderBase(
    QMimeProviderBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMimeProviderBase *>(self)->take(key, call);
}

//  void QMimeProviderBase::ensureLoaded()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QMimeProviderBase12ensureLoadedEv(
    QMimeProviderBase *self) {
  self->QMimeProviderBase::ensureLoaded();
}

//  a QMimeTypePrivate::LocaleHash a ritual of QMimeProviderBase gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMimeProviderBase__QMimeTypePrivate_LocaleHash(
    QMimeTypePrivate::LocaleHash *self) {
  delete self;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  reads the data member QMimeDatabasePrivate * QMimeProviderBase::m_db
extern "C" Q_DECL_EXPORT
QMimeDatabasePrivate *ritual_get_17QMimeProviderBase4m_db(
    QMimeProviderBase *self) {
  return self->m_db;
}

//  writes the data member QMimeDatabasePrivate * QMimeProviderBase::m_db
extern "C" Q_DECL_EXPORT
void ritual_set_17QMimeProviderBase4m_db(
    QMimeProviderBase *self,
    QMimeDatabasePrivate *value) {
  self->m_db = value;
}

//  reads the data member QString QMimeProviderBase::m_directory
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QMimeProviderBase11m_directory(
    QMimeProviderBase *self) {
  return new QString(self->m_directory);
}

//  writes the data member QString QMimeProviderBase::m_directory
extern "C" Q_DECL_EXPORT
void ritual_set_17QMimeProviderBase11m_directory(
    QMimeProviderBase *self,
    const QString *value) {
  self->m_directory = *value;
}

//  reads the data member QMimeProviderBase *
//      QMimeProviderBase::m_overrideProvider
extern "C" Q_DECL_EXPORT
QMimeProviderBase *ritual_get_17QMimeProviderBase18m_overrideProvider(
    QMimeProviderBase *self) {
  return self->m_overrideProvider;
}

//  writes the data member QMimeProviderBase *
//      QMimeProviderBase::m_overrideProvider
extern "C" Q_DECL_EXPORT
void ritual_set_17QMimeProviderBase18m_overrideProvider(
    QMimeProviderBase *self,
    QMimeProviderBase *value) {
  self->m_overrideProvider = value;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  the QMetaType of QMimeProviderBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMimeProviderBase() {
  return new QMetaType(QMetaType::fromType<QMimeProviderBase>());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)
