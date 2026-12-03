//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpsearchindexwriter_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused. Kept as it is when the generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/6.12.0/QtHelp/private/qhelpsearchindexwriter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A fulltextsearch::QHelpSearchIndexWriter that Python can take functions over in. Every fulltextsearch::QHelpSearchIndexWriter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*Cutefulltextsearch_QHelpSearchIndexWriterCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cutefulltextsearch_QHelpSearchIndexWriterCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cutefulltextsearch_QHelpSearchIndexWriterCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cutefulltextsearch_QHelpSearchIndexWriterCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cutefulltextsearch_QHelpSearchIndexWriterCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cutefulltextsearch_QHelpSearchIndexWriterCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cutefulltextsearch_QHelpSearchIndexWriterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cutefulltextsearch_QHelpSearchIndexWriterCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cutefulltextsearch_QHelpSearchIndexWriter : public fulltextsearch::QHelpSearchIndexWriter {
public:
  using fulltextsearch::QHelpSearchIndexWriter::QHelpSearchIndexWriter;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QThread3runEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void fulltextsearch::QHelpSearchIndexWriter::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall0 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    fulltextsearch::QHelpSearchIndexWriter::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QThread::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall1 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QThread::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall2 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall3 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall4 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall5 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall6 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      Cutefulltextsearch_QHelpSearchIndexWriterCall7 call = reinterpret_cast<Cutefulltextsearch_QHelpSearchIndexWriterCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : fulltextsearch::QHelpSearchIndexWriter::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return fulltextsearch::QHelpSearchIndexWriter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *fulltextsearch::QHelpSearchIndexWriter::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14fulltextsearch22QHelpSearchIndexWriter10metaObjectEv(
    const fulltextsearch::QHelpSearchIndexWriter *self) {
  return self->metaObject();
}

//  void *fulltextsearch::QHelpSearchIndexWriter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14fulltextsearch22QHelpSearchIndexWriter11qt_metacastEPKc(
    fulltextsearch::QHelpSearchIndexWriter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  a Python function taken by a Cutefulltextsearch_QHelpSearchIndexWriter,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_fulltextsearch_QHelpSearchIndexWriter(
    fulltextsearch::QHelpSearchIndexWriter *self,
    const char *key,
    void *call) {
  return static_cast<Cutefulltextsearch_QHelpSearchIndexWriter *>(self)->take(key, call);
}

//  the method list moc wrote for fulltextsearch::QHelpSearchIndexWriter, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_fulltextsearch_QHelpSearchIndexWriter() {
  return &fulltextsearch::QHelpSearchIndexWriter::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpsearchindexwriter_p.h>
#include <QtHelp/qhelp_global.h>
#include <QtHelp/private/qhelpdbreader_p.h>
#include <QtHelp/qhelpenginecore.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdir.h>
#include <QtCore/qstringconverter.h>
#include <QtCore/qtextstream.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
//  Edited by hand on 2026-11-30: the list of switches the line below
//  asks, which no header pulled in before it names.
#include <QtTools/qttools-config.h>
#if QT_CONFIG(fullqthelp)
#  include <QtGui/qtextdocument.h>
#endif
#include <QtSql/qsqldatabase.h>
#include <QtSql/qsqldriver.h>
#include <QtSql/qsqlerror.h>
#include <QtSql/qsqlquery.h>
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

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 32, as local:qhelpsearchindexwriter.cpp:FTS_DB_NAME
namespace fulltextsearch {
using namespace Qt::StringLiterals;
const char FTS_DB_NAME[] = "fts";
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 34, as local:qhelpsearchindexwriter.cpp:Writer
namespace fulltextsearch {
using namespace Qt::StringLiterals;
class Writer
{
public:
    Writer(const QString &path);
    ~Writer();

    bool tryInit(bool reindex);
    void flush();

    void removeNamespace(const QString &namespaceName);
    bool hasNamespace(const QString &namespaceName);
    void insertDoc(const QString &namespaceName,
                   const QString &attributes,
                   const QString &url,
                   const QString &title,
                   const QString &contents);
    void startTransaction();
    void endTransaction();

private:
    void init(bool reindex);
    bool hasDB();
    void clearLegacyIndex();

    const QString m_dbDir;
    QString m_uniqueId;

    bool m_needOptimize = false;
    QSqlDatabase m_db;
    QVariantList m_namespaces;
    QVariantList m_attributes;
    QVariantList m_urls;
    QVariantList m_titles;
    QVariantList m_contents;
};
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 70, as local:qhelpsearchindexwriter.cpp:Writer::Writer
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline Writer::Writer(const QString &path)
    : m_dbDir(path)
{
    clearLegacyIndex();
    QDir().mkpath(m_dbDir);
    m_uniqueId = QHelpGlobal::uniquifyConnectionName("QHelpWriter"_L1, this);
    m_db = QSqlDatabase::addDatabase("QSQLITE"_L1, m_uniqueId);
    const QString dbPath = m_dbDir + u'/' + QLatin1StringView(FTS_DB_NAME);
    m_db.setDatabaseName(dbPath);
    if (!m_db.open()) {
        const QString &error = QHelpSearchIndexWriter::tr(
                                       "Cannot open database \"%1\" using connection \"%2\": %3")
                                       .arg(dbPath, m_uniqueId, m_db.lastError().text());
        qWarning("%s", qUtf8Printable(error));
        m_db = {};
        QSqlDatabase::removeDatabase(m_uniqueId);
        m_uniqueId.clear();
    } else {
        startTransaction();
    }
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 92, as local:qhelpsearchindexwriter.cpp:Writer::tryInit
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline bool Writer::tryInit(bool reindex)
{
    if (!m_db.isValid())
        return true;

    QSqlQuery query(m_db);
    // HACK: we try to perform any modifying command just to check if
    // we don't get SQLITE_BUSY code (SQLITE_BUSY is defined to 5 in sqlite driver)
    if (!query.exec("CREATE TABLE foo ();"_L1) && query.lastError().nativeErrorCode() == "5"_L1) // db is locked
        return false;

    // HACK: clear what we have created
    query.exec("DROP TABLE foo;"_L1);

    init(reindex);
    return true;
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 110, as local:qhelpsearchindexwriter.cpp:Writer::hasDB
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline bool Writer::hasDB()
{
    if (!m_db.isValid())
        return false;

    QSqlQuery query(m_db);
    query.prepare("SELECT id FROM info LIMIT 1"_L1);
    query.exec();
    return query.next();
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 121, as local:qhelpsearchindexwriter.cpp:Writer::clearLegacyIndex
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void Writer::clearLegacyIndex()
{
    // Clear old legacy clucene index.
    // More important in case of Creator, since
    // the index folder is common for all Creator versions
    QDir dir(m_dbDir);
    if (!dir.exists())
        return;

    const QStringList &list = dir.entryList(QDir::Files | QDir::Hidden);
    if (!list.contains(QLatin1StringView(FTS_DB_NAME))) {
        for (const QString &item : list)
            dir.remove(item);
    }
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 137, as local:qhelpsearchindexwriter.cpp:Writer::init
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void Writer::init(bool reindex)
{
    if (!m_db.isValid())
        return;

    QSqlQuery query(m_db);

    if (reindex && hasDB()) {
        m_needOptimize = true;

        query.exec("DROP TABLE titles;"_L1);
        query.exec("DROP TABLE contents;"_L1);
        query.exec("DROP TABLE info;"_L1);
    }

    query.exec("CREATE TABLE info (id INTEGER PRIMARY KEY, namespace, attributes, url, title, data);"_L1);

    query.exec("CREATE VIRTUAL TABLE titles USING fts5("
               "namespace UNINDEXED, attributes UNINDEXED, "
               "url UNINDEXED, title, "
               "tokenize = 'porter unicode61', content = 'info', content_rowid='id');"_L1);
    query.exec("CREATE TRIGGER titles_insert AFTER INSERT ON info BEGIN "
               "INSERT INTO titles(rowid, namespace, attributes, url, title) "
               "VALUES(new.id, new.namespace, new.attributes, new.url, new.title); "
               "END;"_L1);
    query.exec("CREATE TRIGGER titles_delete AFTER DELETE ON info BEGIN "
               "INSERT INTO titles(titles, rowid, namespace, attributes, url, title) "
               "VALUES('delete', old.id, old.namespace, old.attributes, old.url, old.title); "
               "END;"_L1);
    query.exec("CREATE TRIGGER titles_update AFTER UPDATE ON info BEGIN "
               "INSERT INTO titles(titles, rowid, namespace, attributes, url, title) "
               "VALUES('delete', old.id, old.namespace, old.attributes, old.url, old.title); "
               "INSERT INTO titles(rowid, namespace, attributes, url, title) "
               "VALUES(new.id, new.namespace, new.attributes, new.url, new.title); "
               "END;"_L1);

    query.exec("CREATE VIRTUAL TABLE contents USING fts5("
               "namespace UNINDEXED, attributes UNINDEXED, "
               "url UNINDEXED, title, data, "
               "tokenize = 'porter unicode61', content = 'info', content_rowid='id');"_L1);
    query.exec("CREATE TRIGGER contents_insert AFTER INSERT ON info BEGIN "
               "INSERT INTO contents(rowid, namespace, attributes, url, title, data) "
               "VALUES(new.id, new.namespace, new.attributes, new.url, new.title, new.data); "
               "END;"_L1);
    query.exec("CREATE TRIGGER contents_delete AFTER DELETE ON info BEGIN "
               "INSERT INTO contents(contents, rowid, namespace, attributes, url, title, data) "
               "VALUES('delete', old.id, old.namespace, old.attributes, old.url, old.title, old.data); "
               "END;"_L1);
    query.exec("CREATE TRIGGER contents_update AFTER UPDATE ON info BEGIN "
               "INSERT INTO contents(contents, rowid, namespace, attributes, url, title, data) "
               "VALUES('delete', old.id, old.namespace, old.attributes, old.url, old.title, old.data); "
               "INSERT INTO contents(rowid, namespace, attributes, url, title, data) "
               "VALUES(new.id, new.namespace, new.attributes, new.url, new.title, new.data); "
               "END;"_L1);
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 193, as local:qhelpsearchindexwriter.cpp:Writer::~Writer
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline Writer::~Writer()
{
    if (m_db.isValid())
        m_db.close();
    m_db = {};
    if (!m_uniqueId.isEmpty())
        QSqlDatabase::removeDatabase(m_uniqueId);
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 202, as local:qhelpsearchindexwriter.cpp:Writer::flush
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void Writer::flush()
{
    if (!m_db.isValid())
        return;

    QSqlQuery query(m_db);
    query.prepare("INSERT INTO info (namespace, attributes, url, title, data) VALUES (?, ?, ?, ?, ?)"_L1);
    query.addBindValue(m_namespaces);
    query.addBindValue(m_attributes);
    query.addBindValue(m_urls);
    query.addBindValue(m_titles);
    query.addBindValue(m_contents);
    query.execBatch();

    m_namespaces.clear();
    m_attributes.clear();
    m_urls.clear();
    m_titles.clear();
    m_contents.clear();
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 223, as local:qhelpsearchindexwriter.cpp:Writer::removeNamespace
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void Writer::removeNamespace(const QString &namespaceName)
{
    if (!m_db.isValid() || !hasNamespace(namespaceName)) // no data to delete
        return;

    m_needOptimize = true;
    QSqlQuery query(m_db);
    query.prepare("DELETE FROM info WHERE namespace = ?"_L1);
    query.addBindValue(namespaceName);
    query.exec();
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 235, as local:qhelpsearchindexwriter.cpp:Writer::hasNamespace
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline bool Writer::hasNamespace(const QString &namespaceName)
{
    if (!m_db.isValid())
        return false;

    QSqlQuery query(m_db);
    query.prepare("SELECT id FROM info WHERE namespace = ? LIMIT 1"_L1);
    query.addBindValue(namespaceName);
    query.exec();
    return query.next();
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 247, as local:qhelpsearchindexwriter.cpp:Writer::insertDoc
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void Writer::insertDoc(const QString &namespaceName,
                       const QString &attributes,
                       const QString &url,
                       const QString &title,
                       const QString &contents)
{
    m_namespaces.append(namespaceName);
    m_attributes.append(attributes);
    m_urls.append(url);
    m_titles.append(title);
    m_contents.append(contents);
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 260, as local:qhelpsearchindexwriter.cpp:Writer::startTransaction
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void Writer::startTransaction()
{
    if (!m_db.isValid())
        return;

    m_needOptimize = false;
    if (m_db.driver()->hasFeature(QSqlDriver::Transactions))
        m_db.transaction();
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 270, as local:qhelpsearchindexwriter.cpp:Writer::endTransaction
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void Writer::endTransaction()
{
    if (!m_db.isValid())
        return;

    QSqlQuery query(m_db);

    if (m_needOptimize) {
        query.exec("INSERT INTO titles(titles) VALUES('rebuild')"_L1);
        query.exec("INSERT INTO contents(contents) VALUES('rebuild')"_L1);
    }

    if (m_db.driver()->hasFeature(QSqlDriver::Transactions))
        m_db.commit();

    if (m_needOptimize)
        query.exec("VACUUM"_L1);
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 319, as local:qhelpsearchindexwriter.cpp:IndexedNamespacesKey
namespace fulltextsearch {
using namespace Qt::StringLiterals;
static const char IndexedNamespacesKey[] = "FTS5IndexedNamespaces";
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 321, as local:qhelpsearchindexwriter.cpp:readIndexMap
namespace fulltextsearch {
using namespace Qt::StringLiterals;
static QMap<QString, QDateTime> readIndexMap(const QHelpEngineCore &engine)
{
    QMap<QString, QDateTime> indexMap;
    QDataStream dataStream(
            engine.customValue(QLatin1StringView(IndexedNamespacesKey)).toByteArray());
    dataStream >> indexMap;
    return indexMap;
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 330, as local:qhelpsearchindexwriter.cpp:writeIndexMap
namespace fulltextsearch {
using namespace Qt::StringLiterals;
static bool writeIndexMap(QHelpEngineCore *engine, const QMap<QString, QDateTime> &indexMap)
{
    QByteArray data;
    QDataStream dataStream(&data, QIODevice::ReadWrite);
    dataStream << indexMap;
    return engine->setCustomValue(QLatin1StringView(IndexedNamespacesKey), data);
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 338, as local:qhelpsearchindexwriter.cpp:clearIndexMap
namespace fulltextsearch {
using namespace Qt::StringLiterals;
static bool clearIndexMap(QHelpEngineCore *engine)
{
    return engine->removeCustomValue(QLatin1StringView(IndexedNamespacesKey));
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 297, as _ZN14fulltextsearch22QHelpSearchIndexWriter14cancelIndexingEv
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void QHelpSearchIndexWriter::cancelIndexing()
{
    QMutexLocker lock(&m_mutex);
    m_cancel = true;
}
}  // namespace fulltextsearch

//  from ../qttools/src/assistant/help/qhelpsearchindexwriter.cpp, line 303, as _ZN14fulltextsearch22QHelpSearchIndexWriter11updateIndexERK7QStringS3_b
namespace fulltextsearch {
using namespace Qt::StringLiterals;
inline void QHelpSearchIndexWriter::updateIndex(const QString &collectionFile,
                                         const QString &indexFilesFolder, bool reindex)
{
    wait();
    QMutexLocker lock(&m_mutex);

    m_cancel = false;
    m_reindex = reindex;
    m_collectionFile = collectionFile;
    m_indexFilesFolder = indexFilesFolder;

    lock.unlock();

    start(QThread::LowestPriority);
}
}  // namespace fulltextsearch

//  -----------------------------------------------------------------------

//  void fulltextsearch::QHelpSearchIndexWriter::cancelIndexing()
extern "C" Q_DECL_EXPORT
void ritual_ZN14fulltextsearch22QHelpSearchIndexWriter14cancelIndexingEv(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  self->cancelIndexing();
}

//  void fulltextsearch::QHelpSearchIndexWriter::updateIndex(const QString
//      &collectionFile, const QString &indexFilesFolder, bool reindex)
extern "C" Q_DECL_EXPORT
void ritual_ZN14fulltextsearch22QHelpSearchIndexWriter11updateIndexERK7QStringS3_b(
    fulltextsearch::QHelpSearchIndexWriter *self,
    const QString *collectionFile,
    const QString *indexFilesFolder,
    bool reindex) {
  self->updateIndex(*collectionFile, *indexFilesFolder, reindex);
}

//  void fulltextsearch::QHelpSearchIndexWriter::indexingStarted()
extern "C" Q_DECL_EXPORT
void ritual_ZN14fulltextsearch22QHelpSearchIndexWriter15indexingStartedEv(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "fulltextsearch::QHelpSearchIndexWriter")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "indexingStarted()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "indexingStarted()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void fulltextsearch::QHelpSearchIndexWriter::indexingFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN14fulltextsearch22QHelpSearchIndexWriter16indexingFinishedEv(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "fulltextsearch::QHelpSearchIndexWriter")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "indexingFinished()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "indexingFinished()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void fulltextsearch::QHelpSearchIndexWriter::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN14fulltextsearch22QHelpSearchIndexWriter3runEv(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  self->run();
}

//  reads the data member bool
//      fulltextsearch::QHelpSearchIndexWriter::m_cancel
extern "C" Q_DECL_EXPORT
bool ritual_get_14fulltextsearch22QHelpSearchIndexWriter8m_cancel(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  return self->m_cancel;
}

//  writes the data member bool
//      fulltextsearch::QHelpSearchIndexWriter::m_cancel
extern "C" Q_DECL_EXPORT
void ritual_set_14fulltextsearch22QHelpSearchIndexWriter8m_cancel(
    fulltextsearch::QHelpSearchIndexWriter *self,
    bool value) {
  self->m_cancel = value;
}

//  reads the data member bool
//      fulltextsearch::QHelpSearchIndexWriter::m_reindex
extern "C" Q_DECL_EXPORT
bool ritual_get_14fulltextsearch22QHelpSearchIndexWriter9m_reindex(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  return self->m_reindex;
}

//  writes the data member bool
//      fulltextsearch::QHelpSearchIndexWriter::m_reindex
extern "C" Q_DECL_EXPORT
void ritual_set_14fulltextsearch22QHelpSearchIndexWriter9m_reindex(
    fulltextsearch::QHelpSearchIndexWriter *self,
    bool value) {
  self->m_reindex = value;
}

//  reads the data member QString
//      fulltextsearch::QHelpSearchIndexWriter::m_collectionFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_14fulltextsearch22QHelpSearchIndexWriter16m_collectionFile(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  return new QString(self->m_collectionFile);
}

//  writes the data member QString
//      fulltextsearch::QHelpSearchIndexWriter::m_collectionFile
extern "C" Q_DECL_EXPORT
void ritual_set_14fulltextsearch22QHelpSearchIndexWriter16m_collectionFile(
    fulltextsearch::QHelpSearchIndexWriter *self,
    const QString *value) {
  self->m_collectionFile = *value;
}

//  reads the data member QString
//      fulltextsearch::QHelpSearchIndexWriter::m_indexFilesFolder
extern "C" Q_DECL_EXPORT
QString *ritual_get_14fulltextsearch22QHelpSearchIndexWriter18m_indexFilesFolder(
    fulltextsearch::QHelpSearchIndexWriter *self) {
  return new QString(self->m_indexFilesFolder);
}

//  writes the data member QString
//      fulltextsearch::QHelpSearchIndexWriter::m_indexFilesFolder
extern "C" Q_DECL_EXPORT
void ritual_set_14fulltextsearch22QHelpSearchIndexWriter18m_indexFilesFolder(
    fulltextsearch::QHelpSearchIndexWriter *self,
    const QString *value) {
  self->m_indexFilesFolder = *value;
}
